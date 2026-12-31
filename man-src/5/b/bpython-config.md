---
title: "bpython-config(5)"
name: "bpython-config"
section: "5"
letter: "b"
url: "/docs/linux/man/5-bpython-config/"
description: "bpython-config – user configuration file for bpython"
---

<p>bpython-config – user configuration file for bpython</p> <h2>SYNOPSIS</h2>
<pre><code>$XDG_CONFIG_HOME/bpython/config</code></pre><h2>DESCRIPTION</h2>
<p>The configuration file contains various options controlling the behaviour of <b>bpython</b>.</p> <h2>GENERAL</h2>
<p>This refers to the <b>[general]</b> section in your <i>$XDG_CONFIG_HOME/bpython/config</i> file.</p> <h3>arg_spec</h3>
<p>Display the arg spec (list of arguments) for callables, when possible (default: True).</p> <h3>auto_display_list</h3>
<p>Display the autocomplete list as you type (default: True). When this is off, you can hit tab to see the suggestions.</p> <h3>autocomplete_mode</h3>
<p>There are four modes for autocomplete: <b>none</b>, <b>simple</b>, <b>substring</b>, and <b>fuzzy</b>. Simple matches methods with a common prefix, substring matches methods with a common subsequence, and fuzzy matches methods with common characters (default: simple). None disables autocompletion.</p>
<p>Added in version 0.12.</p>
 <h3>brackets_completion</h3>
<p>Whether opening character of the pairs <b>()</b>, <b>[]</b>, <b>&quot;&quot;</b>, and <b>''</b> should be auto-closed (default: False).</p>
<p>Added in version 0.23.</p>
 <h3>color_scheme</h3>
<p>See Themes for more information.</p>
<p>Color schemes should be put in <b>$XDG_CONFIG_HOME/bpython/</b>. For example, to use the theme <b>$XDG_CONFIG_HOME/bpython/foo.theme</b> set <b>color_scheme = foo</b></p>
<p>Leave blank or set to &quot;default&quot; to use the default (builtin) theme.</p> <h3>complete_magic_methods</h3>
<p>Whether magic methods should be auto completed (default: True).</p> <h3>dedent_after</h3>
<p>Number of blank lines required before next line will be dedented (default: 1). If set to 0, automatic dedenting never occurs.</p> <h3>editor</h3>
<p>Editor for externally editing the current line, session, or config file.</p>
<p>Added in version 0.13.</p>
 <h3>flush_output</h3>
<p>Whether to flush all output to stdout on exit (default: True).</p>
<p>Only relevant to bpython-curses and bpython-urwid.</p> <h3>highlight_show_source</h3>
<p>Whether the source code of an object should be syntax highlighted (default: True).</p> <h3>hist_duplicates</h3>
<p>Whether to store duplicate entries in the history (default: True).</p> <h3>hist_file</h3>
<p>History file (default: <b>~/.pythonhist</b>).</p> <h3>hist_length</h3>
<p>Number of lines to store in history (set to 0 to disable) (default: 100).</p> <h3>paste_time</h3>
<p>The time between keypresses before pastemode is deactivated in bpython-curses (default: 0.02).</p> <h3>pastebin_confirm</h3>
<p>Whether pasting to a pastebin needs to be confirmed before sending the data (default: True).</p> <h3>pastebin_expiry</h3>
<p>Time duration after which a paste should expire. Valid values are <b>1day</b>, <b>1week</b> and <b>1month</b> (default: <b>1week</b>).</p>
<p>Added in version 0.14.</p>
 <h3>pastebin_helper</h3>
<p>The name of a helper executable that should perform pastebin upload on bpython's behalf. If set, this overrides <i>pastebin_url</i>. The helper is expected to return the full URL to the pastebin as the first word of its output. The data is supplied to the helper via STDIN.</p>
<p>An example helper program is <b>pastebinit</b>, available for most systems. The following helper program can be used to create gists &lt;http://gist.github.com&gt;:</p> 
<pre>#!/usr/bin/env python
import sys
import requests
import json
def do_gist_json(s):
    &quot;&quot;&quot; Use json to post to github. &quot;&quot;&quot;
    gist_public = False
    gist_url = &quot;https://api.github.com/gists&quot;
    data = {
        &quot;description&quot;: &quot;Gist from bpython&quot;,
        &quot;public&quot;: gist_public,
        &quot;files&quot;: {
            &quot;sample&quot;: {
                &quot;content&quot;: s
            },
        },
    }
    headers = {
        &quot;Content-Type&quot;: &quot;application/json&quot;,
        &quot;X-Github-Username&quot;: &quot;YOUR_USERNAME&quot;,
        &quot;Authorization&quot;: &quot;token YOUR_TOKEN&quot;,
    }
    try:
        res = requests.post(gist_url, data=json.dumps(payload), headers=headers)
        res.raise_for_status()
        json_res = json.loads(res.read())
        return json_res[&quot;html_url&quot;]
    except requests.exceptions.HTTPError as err:
        return err
if __name__ == &quot;__main__&quot;:
  s = sys.stdin.read()
  print(do_gist_json(s))
</pre>
<p>Added in version 0.12.</p>
 <h3>pastebin_url</h3>
<p>The pastebin url to post to (without a trailing slash). This pastebin has to be a pastebin which provides a similar interface to <b>bpaste.net</b>'s JSON interface (default: &lt;https://bpaste.net&gt;).</p> <h3>save_append_py</h3>
<p>Whether to append <b>.py</b> to the filename while saving the input to a file.</p>
<p>Added in version 0.13.</p>
 <h3>single_undo_time</h3>
<p>Time duration an undo must be predicted to take before prompting to undo multiple lines at once. Use -1 to never prompt, or 0 to always prompt. (default: 1.0)</p>
<p>Added in version 0.14.</p>
 <h3>syntax</h3>
<p>Syntax highlighting as you type (default: True).</p> <h3>tab_length</h3>
<p>Soft tab size (default 4, see PEP-8).</p> <h3>unicode_box</h3>
<p>Whether to use Unicode characters to draw boxes (default: True).</p>
<p>Added in version 0.14.</p>
 <h3>import_completion_skiplist</h3>
<p>A <i>:</i>-seperated list of patterns to skip when processing modules for import completion.</p>
<p>Added in version 0.21.</p>
 <h2>KEYBOARD</h2>
<p>This section refers to the <b>[keyboard]</b> section in your <b>$XDG_CONFIG_HOME/bpython/config</b>.</p>
<p>You can set various keyboard shortcuts to be used by bpython. However, we have yet to map all keys to their respective control codes. If you configure a key combination which is not yet supported by bpython it will raise an exception telling you the key does not exist in bpython.keys.</p>
<p>Valid keys are:</p> <ul> <li>Control + any alphanumeric character (C-a through C-z, also a few others).</li> <li>Any function key ranging from F1 to F12.</li>
</ul><h3>backspace</h3>
<p>Default: C-h</p>
<p>Delete character in front of the cursor.</p>
<p>Added in version 0.14.</p>
 <h3>beginning_of_line</h3>
<p>Default: C-a</p>
<p>Move to the beginning of the line.</p>
<p>Added in version 0.14.</p>
 <h3>clear_line</h3>
<p>Default: C-u</p>
<p>Clears to the beginning of the line.</p> <h3>clear_screen</h3>
<p>Default: C-l</p>
<p>Clears the screen to the top.</p> <h3>clear_word</h3>
<p>Default: C-w</p>
<p>Clear the word the cursor is currently on.</p> <h3>copy_clipboard</h3>
<p>Default: F10</p>
<p>Copy the entire session to clipboard.</p>
<p>Added in version 0.14.</p>
 <h3>cut_to_buffer</h3>
<p>Default: C-k</p>
<p>Cuts the current line to the buffer.</p> <h3>delete</h3>
<p>Default: C-d</p>
<p>Delete character under the cursor.</p> <h3>down_one_line</h3>
<p>Default: C-n</p>
<p>Move the cursor down, by one line.</p> <h3>edit_config</h3>
<p>Default: F3</p>
<p>Edit bpython configuration in external editor.</p>
<p>Added in version 0.14.</p>
 <h3>edit_current_block</h3>
<p>Default: C-x</p>
<p>Edit current block in external editor.</p>
<p>Added in version 0.14.</p>
 <h3>end_of_line</h3>
<p>Default: C-e</p>
<p>Move to the of the line.</p>
<p>Added in version 0.14.</p>
 <h3>exit</h3>
<p>Default: C-d</p>
<p>Exits bpython (use on empty line)</p> <h3>external_editor</h3>
<p>Default: F7</p>
<p>Edit the entire session in an external editor.</p>
<p>Added in version 0.13.</p>
 <h3>help</h3>
<p>Default: F1</p>
<p>Brings up sincerely cheerful description of bpython features and current key bindings.</p>
<p>Added in version 0.14.</p>
 <h3>incremental_search</h3>
<p>Default: M-s</p>
<p>Perform incremental search on all stored lines in the history.</p>
<p>Added in version 0.15.</p>
 <h3>last_output</h3>
<p>Default: F9</p>
<p>Shows the last output in the systems $PAGER. Only works in bpython-curses.</p> <h3>left</h3>
<p>Default: C-b</p>
<p>Move a character to the left.</p>
<p>Added in version 0.14.</p>
 <h3>pastebin</h3>
<p>Default: F8</p> <h3>reimport</h3>
<p>Default: F6</p>
<p>Reruns entire session, reloading all modules by clearing the sys.modules cache.</p>
<p>Added in version 0.14.</p>
 <h3>reverse_incremental_search</h3>
<p>Default: M-r</p>
<p>Perform reverse incremental search on all stored lines in the history.</p>
<p>Added in version 0.15.</p>
 <h3>right</h3>
<p>Default: C-f</p>
<p>Move a character to the right.</p>
<p>Added in version 0.14.</p>
 <h3>save</h3>
<p>Default: C-s</p>
<p>Saves the current session to a file (prompts for filename)</p> <h3>search</h3>
<p>Default: C-o</p>
<p>Search up for any lines containing what is on the current line.</p> <h3>show_source</h3>
<p>Default: F2</p>
<p>Shows the source of the currently being completed (python) function.</p> <h3>toggle_file_watch</h3>
<p>Default: F5</p>
<p>Toggles file watching behaviour; re-runs entire bpython session whenever an imported module is modified.</p>
<p>Added in version 0.14.</p>
 <h3>transpose_chars</h3>
<p>Default: C-t</p>
<p>Transpose current character with the one left of it.</p>
<p>Added in version 0.14.</p>
 <h3>undo</h3>
<p>Default: C-r</p>
<p>Rewinds the last action.</p> <h3>up_one_line</h3>
<p>Default: C-p</p>
<p>Move the cursor up, by one line.</p> <h3>yank_from_buffer</h3>
<p>Default: C-y</p>
<p>Pastes the current line from the buffer (the one you previously cut)</p> <h2>CLI</h2>
<p>This refers to the <b>[cli]</b> section in your config file.</p> <h3>suggestion_width</h3>
<p>Default: 0.8</p>
<p>The width of the suggestion window in percent of the terminal width.</p>
<p>Added in version 0.9.8.</p>
 <h3>trim_prompts</h3>
<p>Default: False</p>
<p>Trims lines starting with '&gt;&gt;&gt; ' when set to True.</p> <h2>CURTSIES</h2>
<p>This refers to the <b>[curtsies]</b> section in your config file.</p>
<p>Added in version 0.13.</p>
 <h3>list_above</h3>
<p>Default: False</p>
<p>When there is space above the current line, whether the suggestions list will be displayed there instead of below the current line.</p> <h3>right_arrow_completion</h3>
<p>Default: True</p>
<p>Full line suggestion and completion (like fish shell and many web browsers).</p>
<p>Full line completions are displayed under the cursor in gray. When the cursor is at the end of a line, pressing right arrow or ctrl-f will complete the full line. This option also turns on substring history search, highlighting the matching section in previous result.</p> <h2>SAMPLE CONFIG</h2> 
<pre># This is a standard Python config file.
# Valid values can be True, False, integer numbers, and strings.
# Lines starting with # are treated as comments.
#
# By default bpython will look for $XDG_CONFIG_HOME/bpython/config
# ($XDG_CONFIG_HOME defaults to ~/.config) or you can specify a file with the
# --config option on the command line.
#
# See http://docs.bpython-interpreter.org/configuration.html for all
# configurable options.
# General section tag
[general]
# Display the autocomplete list as you type (default: True).
# When this is off, you can hit tab to see the suggestions.
# auto_display_list = True
# Syntax highlighting as you type (default: True).
# syntax = True
# Display the arg spec (list of arguments) for callables,
# when possible (default: True).
# arg_spec = True
# History file (default: ~/.pythonhist):
# hist_file = ~/.pythonhist
# Number of lines to store in history (set to 0 to disable) (default: 100):
# hist_length = 100
# Soft tab size (default: 4, see pep-8):
# tab_length = 4
# Color schemes should be put in $XDG_CONFIG_HOME/bpython/ e.g. to use the theme
# $XDG_CONFIG_HOME/bpython/foo.theme set color_scheme = foo. Leave blank or set
# to &quot;default&quot; to use the default theme
# color_scheme = default
# External editor to use for editing the current line, block, or full history
# Examples: vi (vim)
#          code --wait (VS Code) - in VS Code use the command palette to:
#                Shell Command: Install 'code' command in PATH
#          atom -nw (Atom)
# Default is to try $EDITOR and $VISUAL, then vi - but if you uncomment
# the line below that will take precedence
# editor = vi
# Whether to append .py to the filename while saving session to a file.
# (default: False)
# save_append_py = False
# The name of a helper executable that should perform pastebin upload on
# bpython's behalf. If unset, bpython uploads pastes to bpaste.net. (default: )
#pastebin_helper = gist.py
# How long an undo must be expected to take before prompting for how
# many lines should be undone. Set to -1 to never prompt, or 0 to
# always prompt.
# single_undo_time = 1.0
# Enable autoreload feature by default (default: False).
# default_autoreload = False
# Enable autocompletion of brackets and quotes (default: False)
# brackets_completion = False
[keyboard]
# All key bindings are shown commented out with their default binding
# pastebin = F8
# last_output = F9
# reimport = F6
# help = F1
# toggle_file_watch = F5
# save = C-s
# undo = C-r
# redo = C-g
# up_one_line = C-p
# down_one_line = C-n
# cut_to_buffer = C-k
# search = C-o
# yank_from_buffer = C-y
# backspace = C-h
# clear_word = C-w
# clear_line = C-u
# clear_screen = C-l
# show_source = F2
# exit = C-d
# external_editor = F7
# edit_config = F3
# reverse_incremental_search = M-r
# incremental_search = M-s
[curtsies]
# Allow the the completion and docstring box above the current line
# (default: False)
# list_above = False
# Enables two fish (the shell) style features:
# Previous line key will search for the current line (like reverse incremental
# search) and right arrow will complete the current line with the first match
# from history. (default: True)
# right_arrow_completion = True
</pre>
<h2>AUTHOR</h2>
<p><b>bpython</b> was written by Robert Anthony Farrell &lt;&lt;robertanthonyfarrel@gmail.com&gt;&gt; and his bunch of loyal followers.</p>
<p>This manual page was written by Jørgen Pedersen Tjernø &lt;&lt;jorgen@devsoft.no&gt;&gt;, for the Debian project (but may be used by others).</p> <h2>Copyright</h2>
<p>2008-2022 Bob Farrell, Andreas Stuehrk, Sebastian Ramacher, Thomas Ballinger, et al.</p>
