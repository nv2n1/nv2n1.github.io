---
title: "kitten-diff(1)"
name: "kitten-diff"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten-diff/"
description: "kitten-diff – Pretty, side-by-side diffing of files and images"
---

<p>kitten-diff - Pretty, side-by-side diffing of files and images</p>
<p><i>A fast side-by-side diff tool with syntax highlighting and images</i></p> <h2>Major features</h2> <ul> <li>Displays diffs side-by-side in the kitty terminal</li> <li>Does syntax highlighting of the displayed diffs, asynchronously, for maximum speed</li> <li>Displays images as well as text diffs, even over SSH</li> <li>Does recursive directory diffing</li>
</ul><p>Screenshot, showing a sample diff (images not supported)</p><h2>Installation</h2>
<p>Simply install kitty.</p> <h2>Usage</h2>
<p>In the kitty terminal, run:</p> 
<pre>kitten diff file1 file2
</pre>
<p>to see the diff between <b>file1</b> and <b>file2</b>.</p>
<p>Create an alias in your shell's startup file to shorten the command, for example:</p> 
<pre>alias d=&quot;kitten diff&quot;
</pre>
<p>Now all you need to do to diff two files is:</p> 
<pre>d file1 file2
</pre>
<p>You can also pass directories instead of files to see the recursive diff of the directory contents.</p> <h2>Keyboard controls</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Action</td> <td>Shortcut</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Quit</td> <td><b>Q</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Scroll line up</td> <td><b>K</b>, <b>Up</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Scroll line down</td> <td><b>J</b>, <b>Down</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Scroll page up</td> <td><b>PgUp</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Scroll page down</td> <td><b>PgDn</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Scroll to top</td> <td><b>Home</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Scroll to bottom</td> <td><b>End</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Scroll to next page</td> <td><b>Space</b>, <b>PgDn</b>, <b>Ctrl</b>+<b>F</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Scroll to previous page</td> <td><b>PgUp</b>, <b>Ctrl</b>+<b>B</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Scroll down half page</td> <td><b>Ctrl</b>+<b>D</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Scroll up half page</td> <td><b>Ctrl</b>+<b>U</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Scroll to next change</td> <td><b>N</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Scroll to previous change</td> <td><b>P</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Increase lines of context</td> <td><b>+</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Decrease lines of context</td> <td><b>-</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">All lines of context</td> <td><b>A</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Restore default context</td> <td><b>=</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Search forwards</td> <td><b>/</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Search backwards</td> <td><b>?</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Clear search or exit</td> <td><b>Esc</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Scroll to next match</td> <td><b>&gt;</b>, <b>.</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Scroll to previous match</td> <td><b>&lt;</b>, <b>,</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Copy selection to clipboard</td> <td><b>y</b></td> </tr> <tr> <td style="border-right-style: solid;">Copy selection or exit</td> <td><b>Ctrl</b>+<b>C</b></td> </tr>
</table> <h2>Integrating with git</h2>
<p>Add the following to <b>~/.gitconfig</b>:</p> 
<pre>[diff]
    tool = kitty
    guitool = kitty.gui
[difftool]
    prompt = false
    trustExitCode = true
[difftool &quot;kitty&quot;]
    cmd = kitten diff $LOCAL $REMOTE
[difftool &quot;kitty.gui&quot;]
    cmd = kitten diff $LOCAL $REMOTE
</pre>
<p>Now to use kitty-diff to view git diffs, you can simply do:</p> 
<pre>git difftool --no-symlinks --dir-diff
</pre>
<p>Once again, creating an alias for this command is useful.</p> <h2>Why does this work only in kitty?</h2>
<p>The diff kitten makes use of various features that are kitty only, such as the kitty graphics protocol, the extended keyboard protocol, etc. It also leverages terminal program infrastructure I created for all of kitty's other kittens to reduce the amount of code needed (the entire implementation is under 3000 lines of code).</p>
<p>And fundamentally, it's kitty only because I wrote it for myself, and I am highly unlikely to use any other terminals :)</p> <h2>Configuration</h2>
<p>You can configure the colors used, keyboard shortcuts, the diff implementation, the default lines of context, etc. by creating a <b>diff.conf</b> file in your kitty config folder. See below for the supported configuration directives.</p> <h2>Diffing</h2> <dl> 
<dt><b>syntax_aliases</b></dt> 

</dl>
<pre>syntax_aliases pyj:py pyi:py recipe:py
</pre>
<p>File extension aliases for syntax highlight. For example, to syntax highlight <b>file.xyz</b> as <b>file.abc</b> use a setting of <b>xyz:abc</b>. Multiple aliases must be separated by spaces.</p> <dl> 
<dt><b>num_context_lines</b></dt> 

</dl>
<pre>num_context_lines 3
</pre>
<p>The number of lines of context to show around each change.</p> <dl> 
<dt><b>diff_cmd</b></dt> 

</dl>
<pre>diff_cmd auto
</pre>
<p>The diff command to use. Must contain the placeholder <b>_CONTEXT_</b> which will be replaced by the number of lines of context. A few special values are allowed: <b>auto</b> will automatically pick an available diff implementation. <b>builtin</b> will use the anchored diff algorithm from the Go standard library. <b>git</b> will use the git command to do the diffing. <b>diff</b> will use the diff command to do the diffing.</p> <dl> 
<dt><b>replace_tab_by</b></dt> 

</dl>
<pre>replace_tab_by \x20\x20\x20\x20
</pre>
<p>The string to replace tabs with. Default is to use four spaces.</p> <dl> 
<dt><b>ignore_name</b></dt> 

</dl><p>A glob pattern that is matched against only the filename of files and directories. Matching files and directories are ignored when scanning the filesystem to look for files to diff. Can be specified multiple times to use multiple patterns. For example:</p> 
<pre>ignore_name .git
ignore_name *~
ignore_name *.pyc
</pre>
<dl> 
<dt><b>mark_moved_lines</b></dt> 

</dl>
<pre>mark_moved_lines yes
</pre>
<p>Highlight lines that are moved, that is removed from the left and added to the right differently, using the <b>moved_bg</b> color.</p> <dl> 
<dt><b>word_diff_mode</b></dt> 

</dl>
<pre>word_diff_mode words
</pre>
<p>The algorithm to use for highlighting which parts of changed lines differ. When set to <b>words</b>, changed words in each changed line are highlighted. When set to <b>central</b>, the central changed region of each changed line is highlighted at the byte level. The <b>words</b> mode is generally more useful as it shows exactly which words changed. Note that the <b>words</b> mode only applies when a changed chunk has equal numbers of added and removed lines.</p> <dl> 
<dt><b>word_regex</b></dt> 

</dl>
<pre>word_regex [^\s\p{P}]+
</pre>
<p>The regular expression used to define a word when <b>word_diff_mode</b> is <b>words</b>. The default value matches any run of non-whitespace and non-punctuation characters. The expression must be a valid Go regular expression. If an invalid expression is provided, diff will fail with an error.</p> <dl> 
<dt><b>sticky_header</b></dt> 

</dl>
<pre>sticky_header yes
</pre>
<p>When scrolled past the header of a file, keep the file's name and separator pinned to the top of the screen.</p> <h2>Colors</h2> <dl> 
<dt><b>color_scheme</b></dt> 

</dl>
<pre>color_scheme auto
</pre>
<p>Whether to use the light or dark colors. The default of <b>auto</b> means to follow the parent terminal color scheme. Note that the actual colors used for dark schemes are set by the <b>dark_*</b> settings below and the non-prefixed settings are used for light colors.</p> <dl> 
<dt><b>pygments_style</b></dt> 

</dl>
<pre>pygments_style default
</pre>
<p>The pygments color scheme to use for syntax highlighting. See pygments builtin styles &lt;https://pygments.org/styles/&gt; for a list of schemes. Note that this <b>does not</b> change the colors used for diffing, only the colors used for syntax highlighting. To change the general colors use the settings below. This sets the colors used for light color schemes, use <b>dark_pygments_style</b> to change the colors for dark color schemes.</p> <dl> 
<dt><b>dark_pygments_style</b></dt> 

</dl>
<pre>dark_pygments_style github-dark
</pre>
<p>The pygments color scheme to use for syntax highlighting with dark colors. See pygments builtin styles &lt;https://pygments.org/styles/&gt; for a list of schemes. Note that this <b>does not</b> change the colors used for diffing, only the colors used for syntax highlighting. To change the general colors use the settings below. This sets the colors used for dark color schemes, use <b>pygments_style</b> to change the colors for light color schemes.</p> <dl> 
<dt><b>foreground, dark_foreground, background, dark_background</b></dt> 

</dl>
<pre>foreground      black
dark_foreground #f8f8f2
background      white
dark_background #212830
</pre>
<p>Basic colors</p> <dl> 
<dt><b>title_fg, dark_title_fg, title_bg, dark_title_bg</b></dt> 

</dl>
<pre>title_fg      black
dark_title_fg white
title_bg      white
dark_title_bg #212830
</pre>
<p>Title colors</p> <dl> 
<dt><b>margin_bg, dark_margin_bg, margin_fg, dark_margin_fg</b></dt> 

</dl>
<pre>margin_bg      #fafbfc
dark_margin_bg #212830
margin_fg      #aaaaaa
dark_margin_fg #aaaaaa
</pre>
<p>Margin colors</p> <dl> 
<dt><b>removed_bg, dark_removed_bg, highlight_removed_bg, dark_highlight_removed_bg, removed_margin_bg, dark_removed_margin_bg</b></dt> 

</dl>
<pre>removed_bg                #ffeef0
dark_removed_bg           #352c33
highlight_removed_bg      #fdb8c0
dark_highlight_removed_bg #5c3539
removed_margin_bg         #ffdce0
dark_removed_margin_bg    #5c3539
</pre>
<p>Removed text backgrounds</p> <dl> 
<dt><b>added_bg, dark_added_bg, highlight_added_bg, dark_highlight_added_bg, added_margin_bg, dark_added_margin_bg</b></dt> 

</dl>
<pre>added_bg                #e6ffed
dark_added_bg           #263834
highlight_added_bg      #acf2bd
dark_highlight_added_bg #31503d
added_margin_bg         #cdffd8
dark_added_margin_bg    #31503d
</pre>
<p>Added text backgrounds</p> <dl> 
<dt><b>moved_bg, dark_moved_bg, moved_margin_bg, dark_moved_margin_bg</b></dt> 

</dl>
<pre>moved_bg             #fffde7
dark_moved_bg        #003333
moved_margin_bg      #fff3b0
dark_moved_margin_bg #00495b
</pre>
<p>Moved text backgrounds (same text that was removed in one place and added in another)</p> <dl> 
<dt><b>filler_bg, dark_filler_bg</b></dt> 

</dl>
<pre>filler_bg      #fafbfc
dark_filler_bg #262c36
</pre>
<p>Filler (empty) line background</p> <dl> 
<dt><b>margin_filler_bg, dark_margin_filler_bg</b></dt> 

</dl>
<pre>margin_filler_bg      none
dark_margin_filler_bg none
</pre>
<p>Filler (empty) line background in margins, defaults to the filler background</p> <dl> 
<dt><b>hunk_margin_bg, dark_hunk_margin_bg, hunk_bg, dark_hunk_bg</b></dt> 

</dl>
<pre>hunk_margin_bg      #dbedff
dark_hunk_margin_bg #0c2d6b
hunk_bg             #f1f8ff
dark_hunk_bg        #253142
</pre>
<p>Hunk header colors</p> <dl> 
<dt><b>search_bg, dark_search_bg, search_fg, dark_search_fg, select_bg, dark_select_bg, select_fg, dark_select_fg</b></dt> 

</dl>
<pre>search_bg      #444
dark_search_bg #2c599c
search_fg      white
dark_search_fg white
select_bg      #b4d5fe
dark_select_bg #2c599c
select_fg      black
dark_select_fg white
</pre>
<p>Highlighting</p> <h2>Keyboard shortcuts</h2> <dl> 
<dt><b>Quit</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii q quit
map esc quit
</pre>
<dl> 
<dt><b>Scroll down</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii j scroll_by 1
map down scroll_by 1
</pre>
<dl> 
<dt><b>Scroll up</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii k scroll_by -1
map up scroll_by -1
</pre>
<dl> 
<dt><b>Scroll to top</b></dt> 

</dl>
<pre>map home scroll_to start
</pre>
<dl> 
<dt><b>Scroll to bottom</b></dt> 

</dl>
<pre>map end scroll_to end
</pre>
<dl> 
<dt><b>Scroll to next page</b></dt> 

</dl>
<pre>map page_down scroll_to next-page
map space scroll_to next-page
map --allow-fallback=shifted,ascii ctrl+f scroll_to next-page
</pre>
<dl> 
<dt><b>Scroll to previous page</b></dt> 

</dl>
<pre>map page_up scroll_to prev-page
map --allow-fallback=shifted,ascii ctrl+b scroll_to prev-page
</pre>
<dl> 
<dt><b>Scroll down half page</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+d scroll_to next-half-page
</pre>
<dl> 
<dt><b>Scroll up half page</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+u scroll_to prev-half-page
</pre>
<dl> 
<dt><b>Scroll to next change</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii n scroll_to next-change
</pre>
<dl> 
<dt><b>Scroll to previous change</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii p scroll_to prev-change
</pre>
<dl> 
<dt><b>Scroll to next file</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii shift+j scroll_to next-file
</pre>
<dl> 
<dt><b>Scroll to previous file</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii shift+k scroll_to prev-file
</pre>
<dl> 
<dt><b>Show all context</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii a change_context all
</pre>
<dl> 
<dt><b>Show default context</b></dt> 

</dl>
<pre>map = change_context default
</pre>
<dl> 
<dt><b>Increase context</b></dt> 

</dl>
<pre>map + change_context 5
</pre>
<dl> 
<dt><b>Decrease context</b></dt> 

</dl>
<pre>map - change_context -5
</pre>
<dl> 
<dt><b>Search forward</b></dt> 

</dl>
<pre>map / start_search regex forward
</pre>
<dl> 
<dt><b>Search backward</b></dt> 

</dl>
<pre>map ? start_search regex backward
</pre>
<dl> 
<dt><b>Scroll to next search match</b></dt> 

</dl>
<pre>map . scroll_to next-match
map &gt; scroll_to next-match
</pre>
<dl> 
<dt><b>Scroll to previous search match</b></dt> 

</dl>
<pre>map , scroll_to prev-match
map &lt; scroll_to prev-match
</pre>
<dl> 
<dt><b>Search forward (no regex)</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii f start_search substring forward
</pre>
<dl> 
<dt><b>Search backward (no regex)</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii b start_search substring backward
</pre>
<dl> 
<dt><b>Copy selection to clipboard</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii y copy_to_clipboard
</pre>
<dl> 
<dt><b>Copy selection to clipboard or exit if no selection is present</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+c copy_to_clipboard_or_exit
</pre>
<h2>Source code for diff</h2>
<p>The source code for this kitten is available on GitHub &lt;https://github.com/kovidgoyal/kitty/tree/master/kittens/diff&gt;.</p> <h2>Command line interface</h2> 
<pre>kitten diff [options] file_or_directory_left file_or_directory_right
</pre>
<p>Show a side-by-side diff of the specified files/directories. You can also use ssh:hostname:remote-file-path to diff remote files.</p> <h3>Options</h3> <dl> 
<dt><b>--context &lt;CONTEXT&gt;</b></dt> 
<dd>Number of lines of context to show between changes. Negative values use the number set in <b>diff.conf</b>. Default: <b>-1</b></dd>
</dl><dl> 
<dt><b>--config &lt;CONFIG&gt;</b></dt> 
<dd>Specify a path to the configuration file(s) to use. All configuration files are merged onto the builtin <b>diff.conf</b>, overriding the builtin values. This option can be specified multiple times to read multiple configuration files in sequence, which are merged. Use the special value <b>NONE</b> to not load any config file. <p>If this option is not specified, config files are searched for in the order: <b>$XDG_CONFIG_HOME/kitty/diff.conf</b>, <b>~/.config/kitty/diff.conf</b>, <b>$XDG_CONFIG_DIRS/kitty/diff.conf</b>. The first one that exists is used as the config file.</p> <p>If the environment variable <b>KITTY_CONFIG_DIRECTORY</b> is specified, that directory is always used and the above searching does not happen.</p> <p>If <b>/etc/xdg/kitty/diff.conf</b> exists, it is merged before (i.e. with lower priority) than any user config files. It can be used to specify system-wide defaults for all users. You can use either <b>-</b> or <b>/dev/stdin</b> to read the config from STDIN.</p> </dd>
</dl><dl> 
<dt><b>--override &lt;OVERRIDE&gt;, -o &lt;OVERRIDE&gt;</b></dt> 
<dd>Override individual configuration options, can be specified multiple times. Syntax: name=value. For example: -o background=gray</dd>
</dl><h2>Sample diff.conf</h2>
<p>You can download a sample <b>diff.conf</b> file with all default settings and comments describing each setting by clicking: <b>sample diff.conf</b>.</p> <h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>2026, Kovid Goyal</p>
