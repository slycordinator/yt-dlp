from pathlib import Path

from .common import PostProcessor
from ..compat import shutil
from ..utils import (
    PostProcessingError,
    make_parent_dirs,
)


class MoveFilesAfterDownloadPP(PostProcessor):

    def __init__(self, downloader=None, downloaded=True):
        PostProcessor.__init__(self, downloader)
        self._downloaded = downloaded

    @classmethod
    def pp_key(cls):
        return 'MoveFiles'

    def run(self, information):
        path = Path(information['filepath'])
        dl_path, dl_name = path.parent, path.name
        finaldir = information.get('__finaldir', dl_path)
        finaldir = Path(finaldir)
        finalpath = finaldir / dl_name
        if self._downloaded:
            information['__files_to_move'][information['filepath']] = finalpath

        make_newfilename = lambda old: finaldir / Path(old).name
        for oldfile, newfile in information['__files_to_move'].items():
            oldfile = Path(oldfile)
            if not newfile:
                newfile = make_newfilename(oldfile)
            else:
                newfile = Path(newfile)
            if oldfile.resolve() == newfile.resolve():
                continue
            if not oldfile.exists():
                self.report_warning(f'File "{oldfile}" cannot be found')
                continue
            if newfile.exists():
                if self.get_param('overwrites', True):
                    self.report_warning(f'Replacing existing file "{newfile}"')
                    newfile.unlink()
                else:
                    self.report_warning(
                        f'Cannot move file "{oldfile}" out of temporary directory since "{newfile}" already exists. ')
                    continue
            try:
                make_parent_dirs(newfile)
            except OSError as e:
                raise PostProcessingError(f'Unable to create directory: {e}') from e
            self.to_screen(f'Moving file "{oldfile}" to "{newfile}"')
            shutil.move(oldfile, newfile)  # os.rename cannot move between volumes

        information['filepath'] = finalpath
        return [], information
