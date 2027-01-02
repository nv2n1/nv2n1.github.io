---
title: "kitten-choose-files(1)"
name: "kitten-choose-files"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten-choose-files/"
description: "kitten-choose-files – Choose files, fast"
---

<p>kitten-choose-files - Choose files, fast</p> <h2>Overview</h2>
<p>Added in version 0.45.0.</p>

<p>The choose-files kitten is designed to allow you to select files, very fast, with just a few key strokes. It operates like fzf &lt;https://github.com/junegunn/fzf/&gt; and similar fuzzy finders, except that it is specialised for finding files. As such it supports features such as filtering by file type, file type icons, content previews and so on, out of the box. It can be used as a drop in (but much more efficient and keyboard friendly) replacement for the File open and save dialog boxes common to GUI programs. On Linux, with the help of the desktop-ui kitten, you can even convince most GUI programs on your computer to use this kitten instead of regular file dialogs.</p>
<p>Simply run it as:</p> 
<pre>kitten choose-files
</pre>
<p>to select a single file from the tree rooted at the current working directory.</p>
<p>Type a few letters from the filename and once it becomes the top selection, press <b>Enter</b>. You can change the current directory by selecting a directory and pressing the <b>Tab</b> key. <b>Shift</b>+<b>Tab</b> goes up one directory level.</p>
<p>If you want to choose a file and insert it into your shell prompt at the current cursor position, press <b>ctrl+shift+p&gt;c</b> for files or <b>ctrl+shift+p&gt;d</b> for directories. Similarly, to have a file chosen in a command line, use, for example:</p> 
<pre>some-command $(kitten choose-file)
</pre>
<p>Note that the above may not work in a complicated pipeline as it performs terminal I/O and needs exclusive access to the tty device while choosing a file.</p>
<p><b>Note:</b></p> <p>For content previews, this kitten uses some external programs. In particular ffmpeg &lt;https://www.ffmpeg.org/&gt; is needed for video previews and calibre &lt;https://calibre-ebook.com&gt; is needed for ebook metadata and cover preiews.</p><h2>Creating shortcuts to favorite/frequently used directories</h2>
<p>You can create keyboard shortcuts to quickly switch to any directory in <b>choose-files.conf</b>. For example:</p> 
<pre>map ctrl+t cd /tmp
map alt+p  cd ~/my/project
</pre>
<h2>Selecting multiple files</h2>
<p>When you wish to select multiple files, start the kitten with <b>--mode</b><b>=files</b>. Then instead of pressing <b>Enter</b>, press <b>Shift</b>+<b>Enter</b> instead and the file will be added to the list of selections. You can also hold the <b>Ctrl</b> key and click on files to add them to the selections. Similarly, you can hold the <b>Alt</b> key and click to select ranges of files (similar to using <b>Shift</b>+<b>click</b> in a GUI app). Press <b>Enter</b> on the last selected file to finish. The list of selected files is displayed at the bottom of the kitten and you can click on them to deselect a file. Similarly, pressing <b>Shift</b>+<b>Enter</b> will un-select a previously selected file.</p> <h2>Hidden and ignored files</h2>
<p>By default, the kitten does not process hidden files and directories (whose names start with a period). This can be <b>changed in the configuration</b> and also at runtime via the clickable link to the right of the search input.</p>
<p>Similarly, the kitten respects both <b>.gitignore</b> and <b>.ignore</b> files, by default. This can also be changed both <b>in configuration</b> or at runtime. Note that <b>.gitignore</b> files are only respected if there is also a <b>.git</b> directory present. The kitten also supports the global <b>.gitignore</b> file, though it applies only inside git working trees. You can specify <b>global ignore</b> <b>patterns</b>, that apply everywhere in <b>choose-files.conf</b>.</p> <h2>Selecting non-existent files (save file names)</h2>
<p>This kitten can also be used to select non-existent files, that is a new file for a Save file type of dialog using <b>--mode</b><b>=save-file</b>. Once you have changed to the directory you want the file to be in (using the <b>Tab</b> key), press <b>Ctrl</b>+<b>Enter</b> and you will be able to type in the file name. If you wish to modify an existing file name use <b>Alt</b>+<b>Enter</b> to modify the filename of the current top match instead.</p> <h2>Selecting directories</h2>
<p>This kitten can also be used to select directories, for an Open directory type of dialog using <b>--mode</b><b>=dir</b>. Once you have changed to the directory you want, press <b>Ctrl</b>+<b>Enter</b> to accept it. Or if you are in a parent directory you can select a descendant directory by pressing <b>Enter</b>, the same as you would for selecting a file to open.</p> <h2>Selecting files or directories</h2>
<p>To select any existing path, whether it is a file or a directory, use <b>--mode</b><b>=all</b>. Press <b>Enter</b> to select the highlighted path. You can still use <b>Tab</b> to change into a highlighted directory and <b>Ctrl</b>+<b>Enter</b> to select the current directory itself.</p> <h2>Editing the search text</h2>
<p>The search/filter text box uses the same line editing engine as the shell prompt kitten, supporting the usual Emacs-style editing shortcuts such as <b>Ctrl</b>+<b>A</b>/<b>Ctrl</b>+<b>E</b> to move to the start/end of the text, <b>Ctrl</b>+<b>Left</b>/<b>Ctrl</b>+<b>Right</b> to move by a word, <b>Ctrl</b>+<b>K</b>/<b>Ctrl</b>+<b>U</b> to delete to the end/start of the line, <b>Ctrl</b>+<b>W</b>/<b>Alt</b>+<b>D</b> to delete the previous/next word and so on.</p>
<p>However, by default, the arrow keys as well as <b>Home</b>, <b>End</b>, <b>Ctrl</b>+<b>Home</b> and <b>Ctrl</b>+<b>End</b> are bound to actions that navigate the list of matched results, rather than moving the cursor within the search text, since that is the more frequently needed behavior when quickly filtering a list of files. If you prefer these keys to edit the search text instead, as in a regular text input, you can rebind them to one of the following actions in <b>choose-files.conf</b>, which forward the key press to the search text editor:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Action</td> <td>Editing operation it performs</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>edit_cursor_left</b></td> <td>Move the cursor one character to the left</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>edit_cursor_right</b></td> <td>Move the cursor one character to the right</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>edit_start_of_line</b></td> <td>Move the cursor to the start of the search text</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>edit_end_of_line</b></td> <td>Move the cursor to the end of the search text</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>edit_start_of_document</b></td> <td>Same as <b>edit_start_of_line</b>, provided for symmetry with the shell prompt's line editor</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>edit_end_of_document</b></td> <td>Same as <b>edit_end_of_line</b>, provided for symmetry with the shell prompt's line editor</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>edit_forward_word</b></td> <td>Move the cursor forward by one word</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>edit_backward_word</b></td> <td>Move the cursor backward by one word</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>edit_backspace</b></td> <td>Delete the character before the cursor</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>edit_delete</b></td> <td>Delete the character after the cursor</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>edit_kill_to_start_of_line</b></td> <td>Delete everything from the start of the line to the cursor</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>edit_kill_to_end_of_line</b></td> <td>Delete everything from the cursor to the end of the line</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>edit_kill_word_left</b></td> <td>Delete the word before the cursor</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>edit_kill_word_right</b></td> <td>Delete the word after the cursor</td> </tr> <tr> <td style="border-right-style: solid;"><b>edit_yank</b></td> <td>Insert the most recently deleted text</td> </tr>
</table>
<p>For example, to make the arrow keys, <b>Home</b> and <b>End</b> edit the search text instead of navigating the results list:</p> 
<pre>map left    edit_cursor_left
map right   edit_cursor_right
map home    edit_start_of_line
map end     edit_end_of_line
map ctrl+home edit_start_of_document
map ctrl+end  edit_end_of_document
</pre>
<p>Note that <b>Up</b>, <b>Down</b> and other keys not listed above continue to be usable for navigating the results list even after applying the above overrides. Also note that any key not bound to an action at all is automatically forwarded to the search text editor, which is why keys such as <b>Backspace</b>, <b>Delete</b>, <b>Ctrl</b>+<b>K</b>, <b>Ctrl</b>+<b>W</b> etc. already edit the search text, without needing any of the above actions.</p> <h2>Configuration</h2>
<p>You can configure various aspects of the kitten's operation by creating a <b>choose-files.conf</b> in your kitty config folder. See below for the supported configuration directives.</p> <h2>Filesystem scanning</h2> <dl> 
<dt><b>show_hidden</b></dt> 

</dl>
<pre>show_hidden last
</pre>
<p>Whether to show hidden files. The default value of <b>last</b> means remember the last used value. This setting can be toggled within the program.</p> <dl> 
<dt><b>sort_by_last_modified</b></dt> 

</dl>
<pre>sort_by_last_modified last
</pre>
<p>Whether to sort the list of entries by last modified, instead of name. Note that sorting only applies before any query is entered. Once a query is entered entries are sorted by their matching score. The default value of <b>last</b> means remember the last used value. This setting can be toggled within the program.</p> <dl> 
<dt><b>respect_ignores</b></dt> 

</dl>
<pre>respect_ignores last
</pre>
<p>Whether to respect .gitignore and .ignore files and the <b>ignore</b> setting. The default value of <b>last</b> means remember the last used value. This setting can be toggled within the program.</p> <dl> 
<dt><b>ignore</b></dt> 

</dl><p>An ignore pattern to ignore matched files. Uses the same sytax as <b>.gitignore</b> files (see <b>man gitignore</b>). Anchored patterns match with respect to whatever directory is currently being displayed. Can be specified multiple times to use multiple patterns. Note that every pattern has to be checked against every file, so use sparingly.</p> <h2>Appearance</h2> <dl> 
<dt><b>show_preview</b></dt> 

</dl>
<pre>show_preview last
</pre>
<p>Whether to show a preview of the current file/directory. The default value of <b>last</b> means remember the last used value. This setting can be toggled within the program.</p> <dl> 
<dt><b>pygments_style</b></dt> 

</dl>
<pre>pygments_style default
</pre>
<p>The pygments color scheme to use for syntax highlighting of file previews. See pygments builtin styles &lt;https://pygments.org/styles/&gt; for a list of schemes. This sets the colors used for light color schemes, use <b>dark_pygments_style</b> to change the colors for dark color schemes.</p> <dl> 
<dt><b>dark_pygments_style</b></dt> 

</dl>
<pre>dark_pygments_style github-dark
</pre>
<p>The pygments color scheme to use for syntax highlighting with dark colors. See pygments builtin styles &lt;https://pygments.org/styles/&gt; for a list of schemes. This sets the colors used for dark color schemes, use <b>pygments_style</b> to change the colors for light color schemes.</p> <dl> 
<dt><b>cache_size</b></dt> 

</dl>
<pre>cache_size 0.5
</pre>
<p>The maximum size of the disk cache, in gigabytes, used for previews. Zero or negative values mean no limit.</p> <dl> 
<dt><b>syntax_aliases</b></dt> 

</dl>
<pre>syntax_aliases pyj:py pyi:py recipe:py
</pre>
<p>File extension aliases for syntax highlight. For example, to syntax highlight <b>file.xyz</b> as <b>file.abc</b> use a setting of <b>xyz:abc</b>. Multiple aliases must be separated by spaces.</p> <dl> 
<dt><b>video_preview</b></dt> 

</dl>
<pre>video_preview width=480 fps=10 duration=5
</pre>
<p>Control how videos are sampled for previwing. The width controls the size of the generated thumbnail from the video. Duration controls how long the generated thumbnail plays for, in seconds. Note that when changing these you should also use the <b>--clear-cache</b> flag otherwise it will not affect already cached previews.</p> <dl> 
<dt><b>previewer</b></dt> 

</dl><p>Specify an arbitrary program based preview generator. The syntax is:</p> 
<pre>pattern program arguments...
</pre>
<p>Here, pattern can be used to match file names or mimetypes. For example: <b>name:*.doc</b> matches files with the extension <b>.doc</b>. Similarly, <b>mime:image/*</b> matches all image files. <b>program</b> can be any executable program in PATH. It will be run with the supplied arguments. The last argument will be the path to the file for which a preview must be generated.</p>
<p>Can be specified multiple times to setup different previewers for different types of files. Note that previewers specified using this option take precedence over the builtin previewers.</p>
<p>The command must output preview data to STDOUT, as a JSON object:</p> 
<pre>{
    &quot;lines&quot;: [&quot;line1&quot;, &quot;line2&quot;, &quot;...&quot;],
    &quot;image&quot;: &quot;absolute path to generated image preview&quot;,
    &quot;title_extra&quot;: &quot;some text to show on the first line&quot;,
}
</pre>
<p>The lines can contain SGR formatting escape codes and will be displayed as is at the top of the preview panel. The image is optional and must be in one of the JPEG, PNG, GIF, WEBP, APNG formats.</p> <h2>Keyboard shortcuts</h2> <dl> 
<dt><b>Quit</b></dt> 

</dl>
<pre>map esc quit
map ctrl+c quit
</pre>
<dl> 
<dt><b>Accept current result</b></dt> 

</dl>
<pre>map enter accept
</pre>
<dl> 
<dt><b>Select current result</b></dt> 

</dl>
<pre>map shift+enter select
</pre>
<p>When selecting multiple files, this will add the current file to the list of selected files. You can also toggle the selected status of a file by holding down the <b>Ctrl</b> key and clicking on it. Similarly, the <b>Alt</b> key can be held to click and extend the range of selected files.</p> <dl> 
<dt><b>Type file name</b></dt> 

</dl>
<pre>map ctrl+enter typename
</pre>
<p>Type a file name/path rather than filtering the list of existing files. Useful when specifying a file or directory name for saving that does not yet exist. When choosing existing directories, will accept the directory whoose contents are being currently displayed as the choice. Does not work when selecting files to open rather than to save.</p> <dl> 
<dt><b>Modify file name</b></dt> 

</dl>
<pre>map alt+enter modifyname
</pre>
<p>Modify the name of an existing file and select it for saving. Useful when specifying a file or directory name for saving that does not yet exist, but is based on an existing file name. Does not work when selecting files to open rather than to save.</p> <dl> 
<dt><b>Next result</b></dt> 

</dl>
<pre>map down next 1
</pre>
<dl> 
<dt><b>Previous result</b></dt> 

</dl>
<pre>map up next -1
</pre>
<dl> 
<dt><b>Left result</b></dt> 

</dl>
<pre>map left next left
</pre>
<dl> 
<dt><b>Right result</b></dt> 

</dl>
<pre>map right next right
</pre>
<dl> 
<dt><b>First result on screen</b></dt> 

</dl>
<pre>map home next first_on_screen
map ctrl+home next first
</pre>
<dl> 
<dt><b>Last result on screen</b></dt> 

</dl>
<pre>map end next last_on_screen
map ctrl+end next last
</pre>
<dl> 
<dt><b>Change to currently selected dir</b></dt> 

</dl>
<pre>map tab cd .
</pre>
<dl> 
<dt><b>Change to parent directory</b></dt> 

</dl>
<pre>map shift+tab cd ..
</pre>
<dl> 
<dt><b>Change to root directory</b></dt> 

</dl>
<pre>map ctrl+/ cd /
</pre>
<dl> 
<dt><b>Change to home directory</b></dt> 

</dl>
<pre>map ctrl+~ cd ~
map ctrl+` cd ~
map ctrl+shift+` cd ~
</pre>
<dl> 
<dt><b>Change to temp directory</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+t cd /tmp
</pre>
<dl> 
<dt><b>Next filter</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+f 1
</pre>
<dl> 
<dt><b>Previous filter</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii alt+f -1
</pre>
<dl> 
<dt><b>Toggle showing dotfiles</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii alt+h toggle dotfiles
</pre>
<dl> 
<dt><b>Toggle showing ignored files</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii alt+i toggle ignorefiles
</pre>
<dl> 
<dt><b>Toggle sorting by dates</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii alt+d toggle sort_by_dates
</pre>
<dl> 
<dt><b>Toggle showing preview</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii alt+p toggle preview
</pre>
<h2>Source code for choose_files</h2>
<p>The source code for this kitten is available on GitHub &lt;https://github.com/kovidgoyal/kitty/tree/master/kittens/choose_files&gt;.</p> <h2>Command line interface</h2> 
<pre>kitten choose_files [options] [directory to start choosing files in]
</pre>
<p>Select one or more files, quickly, using fuzzy finding, by typing just a few characters from the file name. Browse matching files, using the arrow keys to navigate matches and press <b>Enter</b> to select. The <b>Tab</b> key can be used to change to a sub-folder. See the online docs for full details.</p> <h3>Options</h3> <dl> 
<dt><b>--mode &lt;MODE&gt;</b></dt> 
<dd>The type of object(s) to select Default: <b>file</b> Choices: <b>all</b>, <b>dir</b>, <b>dirs</b>, <b>file</b>, <b>files</b>, <b>save-dir</b>, <b>save-file</b>, <b>save-files</b></dd>
</dl><dl> 
<dt><b>--file-filter &lt;FILE_FILTER&gt;</b></dt> 
<dd>A list of filters to restrict the displayed files. Can be either mimetypes, or glob style patterns. Can be specified multiple times. The syntax is <b>type:expression:Descriptive Name</b>. For example: <b>mime:image/png:Images</b> and <b>mime:image/gif:Images</b> and <b>glob:*.[tT][xX][Tt]:Text files</b>. Note that glob patterns are case-sensitive. The mimetype specification is treated as a glob expressions as well, so you can, for example, use <b>mime:text/*</b> to match all text files. The first filter in the list will be applied by default. Use a filter such as <b>glob:*:All</b> to match all files. Note that filtering only appies to files, not directories.</dd>
</dl><dl> 
<dt><b>--suggested-save-file-name &lt;SUGGESTED_SAVE_FILE_NAME&gt;</b></dt> 
<dd>A suggested name when picking a save file.</dd>
</dl><dl> 
<dt><b>--suggested-save-file-path &lt;SUGGESTED_SAVE_FILE_PATH&gt;</b></dt> 
<dd>Path to an existing file to use as the save file.</dd>
</dl><dl> 
<dt><b>--title &lt;TITLE&gt;</b></dt> 
<dd>Window title to use for this chooser</dd>
</dl><dl> 
<dt><b>--display-title [=no]</b></dt> 
<dd>Show the window title at the top, useful when this kitten is used in an OS window without a title bar.</dd>
</dl><dl> 
<dt><b>--override &lt;OVERRIDE&gt;, -o &lt;OVERRIDE&gt;</b></dt> 
<dd>Override individual configuration options, can be specified multiple times. Syntax: name=value.</dd>
</dl><dl> 
<dt><b>--config &lt;CONFIG&gt;</b></dt> 
<dd>Specify a path to the configuration file(s) to use. All configuration files are merged onto the builtin <b>choose-files.conf</b>, overriding the builtin values. This option can be specified multiple times to read multiple configuration files in sequence, which are merged. Use the special value <b>NONE</b> to not load any config file. <p>If this option is not specified, config files are searched for in the order: <b>$XDG_CONFIG_HOME/kitty/choose-files.conf</b>, <b>~/.config/kitty/choose-files.conf</b>, <b>$XDG_CONFIG_DIRS/kitty/choose-files.conf</b>. The first one that exists is used as the config file.</p> <p>If the environment variable <b>KITTY_CONFIG_DIRECTORY</b> is specified, that directory is always used and the above searching does not happen.</p> <p>If <b>/etc/xdg/kitty/choose-files.conf</b> exists, it is merged before (i.e. with lower priority) than any user config files. It can be used to specify system-wide defaults for all users. You can use either <b>-</b> or <b>/dev/stdin</b> to read the config from STDIN.</p> </dd>
</dl><dl> 
<dt><b>--write-output-to &lt;WRITE_OUTPUT_TO&gt;</b></dt> 
<dd>Path to a file to which the output is written in addition to STDOUT.</dd>
</dl><dl> 
<dt><b>--output-format &lt;OUTPUT_FORMAT&gt;</b></dt> 
<dd>The format in which to write the output. The <b>text</b> format is absolute paths separated by newlines, with a trailing newline. The <b>shell</b> format is quoted absolute paths separated by spaces, quoting is done only if needed. The <b>shell-relative</b> format is the same as <b>shell</b> except that it returns paths relative to the starting directory. Note that when invoked from a mapping, this option is ignored, and either text or shell format is used automatically based on whether the cursor is at a shell prompt or not. Default: <b>text</b> Choices: <b>json</b>, <b>shell</b>, <b>shell-relative</b>, <b>text</b></dd>
</dl><dl> 
<dt><b>--write-pid-to &lt;WRITE_PID_TO&gt;</b></dt> 
<dd>Path to a file to which to write the process ID (PID) of this process to.</dd>
</dl><dl> 
<dt><b>--clear-cache [=no]</b></dt> 
<dd>Clear the caches used by this kitten.</dd>
</dl><h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>2026, Kovid Goyal</p>
