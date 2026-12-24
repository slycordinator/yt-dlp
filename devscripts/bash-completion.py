#!/usr/bin/env python3

# Allow direct execution
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


import yt_dlp

BASH_COMPLETION_FILE = Path('completions/bash/yt-dlp')
BASH_COMPLETION_TEMPLATE = Path('devscripts/bash-completion.in')


def build_completion(opt_parser):
    opts_flag = []
    for group in opt_parser.option_groups:
        for option in group.option_list:
            # for every long flag
            opts_flag.append(option.get_opt_string())
    with BASH_COMPLETION_TEMPLATE.open() as f:
        template = f.read()
    with BASH_COMPLETION_FILE.open('w') as f:
        # just using the special char
        filled_template = template.replace('{{flags}}', ' '.join(opts_flag))
        f.write(filled_template)


parser = yt_dlp.parseOpts(ignore_config_files=True)[0]
build_completion(parser)