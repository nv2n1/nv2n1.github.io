---
title: "zathura-sandbox(1)"
name: "zathura-sandbox"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zathura-sandbox/"
description: "zathura – a document viewer"
---

<p>zathura – a document viewer</p> <h2>SYNOPSIS</h2>
<pre><code>zathura [-c PATH] [-d PATH] [-p PATH] [-w PASSWORD] [-P NUMBER] [--fork] [-l LEVEL] [-s] [-x CMD] [--synctex-forward INPUT] [--synctex-pid PID] [-find STRING] &lt;files&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>zathura</b> is a highly customizable and functional document viewer. It provides a minimalistic and space saving interface as well as an easy usage that mainly focuses on keyboard interaction.</p>
<p><b>zathura</b> displays the given files. If a single hyphen-minus (-) is given as file name, the content will be read from the standard input. If no files are given, an empty <b>zathura</b> instance launches.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-c<b>,</b><b></b></b><i><b>--config-dir</b><b>=</b></i><b><b>path</b></b></dt> 
<dd>Path to the config directory</dd> 
<dt><b>-d<b>,</b><b></b></b><i><b>--data-dir</b><b>=</b></i><b><b>path</b></b></dt> 
<dd>Path to the data directory</dd> 
<dt><b>-p<b>,</b><b></b></b><i><b>--plugins-dir</b><b>=</b></i><b><b>path</b></b></dt> 
<dd>Path to the directory containing plugins</dd> 
<dt><b>-w<b>,</b><b></b></b><i><b>--password</b><b>=</b></i><b><b>password</b></b></dt> 
<dd>The documents password. If multiple documents are opened at once, the password will be used for the first one and zathura will ask for the passwords of the remaining files if needed.</dd> 
<dt><b>-P<b>,</b><b></b></b><i><b>--page</b><b>=</b></i><b><b>number</b></b></dt> 
<dd>Opens the document at the given page number. Pages are numbered starting with 1, and negative numbers indicate page numbers starting from the end of the document, -1 being the last page.</dd> 
<dt><b>-f<b>,</b><b></b></b><i><b>--find</b><b>=</b></i><b><b>string</b></b></dt> 
<dd>Opens the document and searches for the given string.</dd> 
<dt><b>-l<b>,</b><b></b></b><i><b>--log-level</b><b>=</b></i><b><b>level</b></b></dt> 
<dd>Set log level (debug, info, warning, error)</dd> 
<dt><b>-x<b>,</b><b></b></b><i><b>--synctex-editor-command</b><b>=</b></i><b><b>command</b></b></dt> 
<dd>Set the SyncTeX editor command. Overrides the synctex-editor-command setting.</dd> 
<dt><b>--synctex-forward<b>=</b></b><i><b>input</b></i></dt> 
<dd>Jump to the given position. The switch expects the same format as specified for synctex's view -i. If no instance is running for the specified document, a new instance will be launched (only if --synctex-pid is not specified).</dd> 
<dt><b>--synctex-pid<b>=</b></b><i><b>pid</b></i></dt> 
<dd>Instead of looking for an instance having the correct file opened, try only the instance with the given PID. Note that if the given PID does not have the correct file open or does not exist, no new instance will be spanned.</dd> 
<dt><b>--mode<b>=</b></b><i><b>mode</b></i></dt> 
<dd>Start in a non-default mode</dd> 
<dt><b>--fork</b></dt> 
<dd>Fork into background</dd> 
<dt><b>--version</b></dt> 
<dd>Display version string and exit</dd> 
<dt><b>--help</b></dt> 
<dd>Display help and exit</dd>
</dl><h2>MOUSE AND KEY BINDINGS</h2>
<p>General</p> <dl> 
<dt><b>J, PgDn</b></dt> 
<dd>Go to the next page</dd> 
<dt><b>K, PgUp</b></dt> 
<dd>Go to the previous page</dd> 
<dt><b>h, k, j, l</b></dt> 
<dd>Scroll to the left, down, up or right direction</dd> 
<dt><b>Left, Down, Up, Right</b></dt> 
<dd>Scroll to the left, down, up or right direction</dd> 
<dt><b>^t, ^d, ^u, ^y</b></dt> 
<dd>Scroll a half page left, down, up or right</dd> 
<dt><b>t, ^f, ^b, space, &lt;S-space&gt;, y</b></dt> 
<dd>Scroll a full page left, down, up or right</dd> 
<dt><b>gg, G, nG</b></dt> 
<dd>Goto to the first, the last or to the nth page</dd> 
<dt><b>P</b></dt> 
<dd>Snaps to the current page</dd> 
<dt><b>H, L</b></dt> 
<dd>Goto top or bottom of the current page</dd> 
<dt><b>^o, ^i</b></dt> 
<dd>Move backward and forward through the jump list</dd> 
<dt><b>^j, ^k</b></dt> 
<dd>Bisect forward and backward between the last two jump points</dd> 
<dt><b>^c, Escape</b></dt> 
<dd>Abort</dd> 
<dt><b>a, s</b></dt> 
<dd>Adjust window in best-fit or width mode</dd> 
<dt><b>/, ?</b></dt> 
<dd>Search for text</dd> 
<dt><b>n, N</b></dt> 
<dd>Search for the next or previous result</dd> 
<dt><b>o, O</b></dt> 
<dd>Open document</dd> 
<dt><b>f</b></dt> 
<dd>Follow links</dd> 
<dt><b>F</b></dt> 
<dd>Display link target</dd> 
<dt><b>c</b></dt> 
<dd>Copy link target into the clipboard</dd> 
<dt><b>:</b></dt> 
<dd>Enter command</dd> 
<dt><b>r</b></dt> 
<dd>Rotate by 90 degrees</dd> 
<dt><b>^r</b></dt> 
<dd>Recolor (grayscale and invert colors)</dd> 
<dt><b>R</b></dt> 
<dd>Reload document</dd> 
<dt><b>Tab</b></dt> 
<dd>Show index and switch to <b>Index mode</b></dd> 
<dt><b>d</b></dt> 
<dd>Toggle dual page view</dd> 
<dt><b>D</b></dt> 
<dd>Cycle opening column in dual page view</dd> 
<dt><b>F5</b></dt> 
<dd>Switch to presentation mode</dd> 
<dt><b>F11</b></dt> 
<dd>Switch to fullscreen mode</dd> 
<dt><b>^m</b></dt> 
<dd>Toggle inputbar</dd> 
<dt><b>^n</b></dt> 
<dd>Toggle statusbar</dd> 
<dt><b>Escape</b></dt> 
<dd>Hide notification bar</dd> 
<dt><b>+, -, =</b></dt> 
<dd>Zoom in, out or to the original size</dd> 
<dt><b>zI, zO, z0</b></dt> 
<dd>Zoom in, out or to the original size</dd> 
<dt><b>n=</b></dt> 
<dd>Zoom to size n</dd> 
<dt><b>mX</b></dt> 
<dd>Set a quickmark to a letter or number X (may conflict with default action of X, e.g. 'O' or 'P')</dd> 
<dt><b>'X</b></dt> 
<dd>Goto quickmark saved at letter or number X</dd> 
<dt><b>q</b></dt> 
<dd>Quit</dd> 
<dt><b>w</b></dt> 
<dd>Toggle single-page mode</dd>
</dl>
<p>Fullscreen mode</p> <dl> 
<dt><b>J, K</b></dt> 
<dd>Go to the next or previous page</dd> 
<dt><b>space, &lt;S-space&gt;, &lt;BackSpace&gt;</b></dt> 
<dd>Scroll a full page down or up</dd> 
<dt><b>gg, G, nG</b></dt> 
<dd>Goto to the first, the last or to the nth page</dd> 
<dt><b>^c, Escape</b></dt> 
<dd>Abort</dd> 
<dt><b>F11</b></dt> 
<dd>Switch to normal mode</dd> 
<dt><b>+, -, =</b></dt> 
<dd>Zoom in, out or to the original size</dd> 
<dt><b>zI, zO, z0</b></dt> 
<dd>Zoom in, out or to the original size</dd> 
<dt><b>n=</b></dt> 
<dd>Zoom to size n</dd> 
<dt><b>q</b></dt> 
<dd>Quit</dd>
</dl>
<p>Presentation mode</p> <dl> 
<dt><b>space, &lt;S-space&gt;, &lt;BackSpace&gt;</b></dt> 
<dd>Scroll a full page down or up</dd> 
<dt><b>^c, Escape</b></dt> 
<dd>Abort</dd> 
<dt><b>F5</b></dt> 
<dd>Switch to normal mode</dd> 
<dt><b>q</b></dt> 
<dd>Quit</dd>
</dl>
<p>Index mode</p> <dl> 
<dt><b>k, j</b></dt> 
<dd>Move to upper or lower entry</dd> 
<dt><b>Up, Down</b></dt> 
<dd>Move to upper or lower entry</dd> 
<dt><b>^u, ^d</b></dt> 
<dd>Scroll and move up or down by half a screen</dd> 
<dt><b>l, Right, zo</b></dt> 
<dd>Expand entry</dd> 
<dt><b>zO</b></dt> 
<dd>Expand entry recursively</dd> 
<dt><b>L, zR</b></dt> 
<dd>Expand all entries</dd> 
<dt><b>h, Left, zc</b></dt> 
<dd>Collapse entry</dd> 
<dt><b>zC</b></dt> 
<dd>Collapse entry recursively</dd> 
<dt><b>H, zM</b></dt> 
<dd>Collapse all entries</dd> 
<dt><b>space, Return, ^j</b></dt> 
<dd>Select and open entry</dd> 
<dt><b>gg, G</b></dt> 
<dd>Goto to the first or last entry</dd> 
<dt><b>Tab, Escape, ^[, ^c</b></dt> 
<dd>Hide index and switch to normal mode</dd>
</dl>
<p>Mouse bindings</p> <dl> 
<dt><b>Scroll</b></dt> 
<dd>Scroll up or down</dd> 
<dt><b>^Scroll</b></dt> 
<dd>Zoom in or out</dd> 
<dt><b>Drag Button2 (middle button drag)</b></dt> 
<dd>Pan the document</dd> 
<dt><b>Button1 (left click)</b></dt> 
<dd>Follow link</dd> 
<dt><b>Drag Button1</b></dt> 
<dd>Select text</dd> 
<dt><b>Drag S-Button1</b></dt> 
<dd>Highlight region</dd> 
<dt><b>Button3 (right click)</b></dt> 
<dd>Open popup menu to copy/save image (activates for images recognized by <b>export</b> command)</dd>
</dl>
<h2>COMMANDS</h2> <dl> 
<dt><b>bmark</b></dt> 
<dd>Save a bookmark.</dd> 
<dt><b>bdelete</b></dt> 
<dd>Delete a bookmark.</dd> 
<dt><b>blist</b></dt> 
<dd>List bookmarks.</dd> 
<dt><b>bjump</b></dt> 
<dd>Jump to given bookmark.</dd> 
<dt><b>jumplist</b></dt> 
<dd>Show recent jumps in jumplist (by default last 5). Optional argument specifies number of entries to show. Negative value &quot;-N&quot; shows all except the first &quot;N&quot; entries.</dd> 
<dt><b>mark</b></dt> 
<dd>Set a quickmark.</dd> 
<dt><b>delmarks</b></dt> 
<dd>Delete a quickmark. Abbreviation: <b>delm</b>.</dd> 
<dt><b>close</b></dt> 
<dd>Close document.</dd> 
<dt><b>quit</b></dt> 
<dd>Quit zathura. Abbreviation: <b>q</b>.</dd> 
<dt><b>exec</b></dt> 
<dd>Execute an external command. <b>$FILE</b> expands to the current document path, <b>$PAGE</b> to the current page number, and <b>$DBUS</b> to the bus name of the D-Bus interface. Alias: <b>!</b> (space is still needed after).</dd> 
<dt><b>info</b></dt> 
<dd>Show document information.</dd> 
<dt><b>open</b></dt> 
<dd>Open a document. Abbreviation: <b>o</b>.</dd> 
<dt><b>offset</b></dt> 
<dd>Set page offset.</dd> 
<dt><b>print</b></dt> 
<dd>Print document.</dd> 
<dt><b>write(!)</b></dt> 
<dd>Save document (and force overwriting). Alias: <b>save(!)</b>.</dd> 
<dt><b>export</b></dt> 
<dd>Export attachments. First argument specifies the attachment identifier (use completion with <b>Tab</b>), second argument gives the target filename (relative to current working directory).</dd> 
<dt><b>dump</b></dt> 
<dd>Write values, descriptions, etc. of all current settings to a file.</dd> 
<dt><b>source</b></dt> 
<dd>Source a configuration file. It is possible to change the config directory by passing an argument.</dd> 
<dt><b>hlsearch</b></dt> 
<dd>Highlight current search results.</dd> 
<dt><b>nohlsearch</b></dt> 
<dd>Remove highlights of current search results. Abbreviation: <b>nohl</b>.</dd> 
<dt><b>version</b></dt> 
<dd>Show version information.</dd>
</dl><h2>CONFIGURATION</h2>
<p>The default appearance and behaviour of zathura can be overwritten by modifying the <i>zathurarc</i> file (default path: ~/.config/zathura/zathurarc). For a detailed description please consult <a href="/docs/linux/man/5-zathurarc/">zathurarc</a>(5).</p> <h2>SYNCTEX SUPPORT</h2>
<p>Both SyncTeX forward and backwards synchronization are supported by zathura, To enable SyncTeX forward synchronization, please look at the <i>--synctex-forward</i> and <i>--synctex-editor</i> options. zathura will also emit a signal via the D-Bus interface. To support synctex backwards synchronization, zathura provides a D-Bus interface that can be called by the editor. For convince zathura also knows how to parse the output of the <i>synctex view</i> command. It is enough to pass the arguments to <i>synctex view</i>'s <i>-i</i> option to zathura via <i>--synctex-forward</i> and zathura will pass the information to the correct instance.</p>
<p>For gvim forward and backwards synchronization support can be set up as follows: First add the following to the vim configuration:</p> 
<pre>function! Synctex()
  execute &quot;silent !zathura --synctex-forward &quot; . line('.') . &quot;:&quot; . col('.') . &quot;:&quot; . bufname('%') . &quot; &quot; . g:syncpdf
  redraw!
endfunction
map &lt;C-enter&gt; :call Synctex()&lt;cr&gt;
</pre>
<p>Then launch <i>zathura</i> with</p> 
<pre>zathura -x &quot;gvim --servername vim -c \&quot;let g:syncpdf='$1'\&quot; --remote +%{line} %{input}&quot; $file
</pre>
<p>Some editors support zathura as viewer out of the box:</p> <ul> <li>LaTeXTools for SublimeText (&lt;https://latextools.readthedocs.io/en/latest/available-viewers/#zathura&gt;)</li> <li>LaTeX for Atom (&lt;https://atom.io/packages/latex&gt;)</li>
</ul><h2>ENVIRONMENT VARIABLES</h2> <dl> 
<dt><b>ZATHURA_PLUGINS_PATH</b></dt> 
<dd>Path to the directory containing plugins. This directory is only considered if no other directory was specified using --plugins-dir.</dd>
</dl><h2>SANDBOX</h2>
<p>The <b>zathura-sandbox</b> binary runs zathura with a seccomp and/or landlock based sandbox enabled. Some features are disabled when using sandbox mode:</p> <ul> <li>saving/writing files</li> <li>use of input methods like ibus</li> <li>printing</li> <li>bookmarks and history</li> <li>D-Bus integration</li> <li>SyncTeX support</li>
</ul><p>The sandbox mode is still experimental with some libc implementations. The current supported and tested libc implementations is glibc.</p> <h2>KNOWN BUGS</h2>
<p>If GDK_NATIVE_WINDOWS is enabled you will experience problems with large documents. In this case zathura might crash or pages cannot be rendered properly. Disabling GDK_NATIVE_WINDOWS fixes this issue. The same issue may appear, if overlay-scrollbar is enabled in GTK_MODULES.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-zathurarc/">zathurarc</a>(5)</i></p> <h2>Author</h2>
<p>pwmt.org</p> <h2>Copyright</h2>
<p>2009-2026, pwmt.org</p>
