---
title: "iselect(1)"
name: "iselect"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iselect/"
description: "iSelect – Interactive Selection Tool"
---

<p><code>iSelect</code> – Interactive Selection Tool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>iselect</code></td> <td>[<code>-d</code> <var>beg</var><code>,</code><var>end</var>] [<code>-cfae</code>] [<code>-p</code> <var>linenum</var>] [<code>-k</code> <var>key</var>[<code>:</code><var>okey</var>]] [<code>-m</code>] [<code>-n</code> <var>name</var>] [<code>-t</code> <var>title</var>] [<code>-SKP</code>] [<code>-Q</code> <var>fallback</var>] <var>line</var>…</td> </tr>
</table><table> <tr> <td><code>iselect</code></td> <td>[<code>-d</code> <var>beg</var><code>,</code><var>end</var>] [<code>-cfae</code>] [<code>-p</code> <var>linenum</var>] [<code>-k</code> <var>key</var>[<code>:</code><var>okey</var>]] [<code>-m</code>] [<code>-n</code> <var>name</var>] [<code>-t</code> <var>title</var>] [<code>-SKP</code>] [<code>-Q</code> <var>fallback</var>] <code>&lt;</code> lines</td> </tr>
</table><table> <tr> <td><code>iselect</code></td> <td><code>-V</code>|<code>-h</code></td> </tr>
</table><h2>DESCRIPTION</h2> <h3>Intent</h3>
<p><code>iSelect</code> is an interactive line selection tool, operating via a full-screen Curses-based terminal session. It can be used either as a user interface frontend controlled by the shell, Perl, or another type of script backend as its wrapper, or in batch as a pipe filter (usually between <code>grep</code> and the final executing command). In other words: <code>iSelect</code> was designed to be used for any type of interactive line-based selection.</p> <h3>Input Data</h3>
<p>If no arguments are given, lines are read from the standard input stream. Otherwise, <var>line</var>s are used directly.</p>
<p>Each selectable line is fully bold; parts of other lines may be set in bold by wrapping them in ‘<code>&lt;b&gt;...&lt;/b&gt;</code>’.</p> <h3>Selections</h3>
<p>By default, a single line may be chosen; with <code>-m</code> multiple lines can be selected. By default, only lines containing the tag ‘<code>&lt;s&gt;</code>’ (or with different delimiters set with <code>-d</code>) may be selected. <code>-a</code> allows selecting all lines, but the tag is always removed. Selected lines are written to the standard output stream</p>
<p>The tag has a variant that looks like ‘<code>&lt;s:result text&gt;</code>’, which, instead of writing the line itself, writes <var>result text</var>. Every format specifier in the form ‘<code>%[prompt string]s</code>’ or ‘<code>%[prompt string]S</code>’ in the output is replaced by a line entered in an interactive prompt. The <b>s</b> variant allows empty responses; <b>S</b> doesn't.</p> <h2>OPTIONS</h2> <h3>Input Options</h3>
<dl> 
<dt><code>-d</code> <var>beg</var><code>,</code><var>end</var>, <code>--delimiter</code>=<var>beg</var><code>,</code><var>end</var></dt> 
<dd>Sets the delimiters for the selection tags. The default is <b>&lt;</b> and <b>&gt;</b> — the selection tags have to read ‘<code>&lt;s&gt;</code>’ and ‘<code>&lt;s:result text&gt;</code>’.</dd> 
<dt><code>-c</code>, <code>--strip-comments</code></dt> 
<dd>Discard input lines starting with ‘<code>#</code>’.</dd> 
<dt><code>-f</code>, <code>--force-browse</code></dt> 
<dd>Open the full-screen browser even if input contains less than &lt;<i>2</i> lines. This may happen anyway if a ‘<code>%[prompt]s</code>’ needs to be substituted.</dd> 
<dt><code>-a</code>, <code>--all-select</code></dt> 
<dd>Force all lines to be selectable. ‘<code>&lt;s&gt;</code>’ tags are still removed.</dd> 
<dt><code>-e</code>, <code>--exit-no-select</code></dt> 
<dd>Exit immediately if no lines are selectable.</dd>
</dl> <h3>Display Options</h3>
<dl> 
<dt><code>-p</code>, <code>--position</code>=<var>linenum</var></dt> 
<dd>Sets the cursor position to <b>1</b>-based <var>linenum</var>ber.</dd> 
<dt><code>-k</code>, <code>--key</code>=<var>key</var><code>:</code><var>okey</var></dt> 
<dd>Maps <var>key</var> to <var>okey</var>. Both may be either a printable character or one of <b>SPACE</b>, <b>RETURN</b>, <b>KEY_UP</b> (↑), <b>KEY_DOWN</b> (↓), <b>KEY_LEFT</b> (←), <b>KEY_RIGHT</b> (→), <b>KEY_PPAGE</b> (PgUp), <b>KEY_NPAGE</b> (PgDn). This can be given any number of times, and is applied in order.</dd> 
<dt><code>-k</code>, <code>--key</code>=<var>key</var></dt> 
<dd>Same as <code>-k</code> <var>key</var><code>:</code><code>RETURN</code>. For example, <code>-k</code> <var>f</var> allows using ‘<code>f</code>’ to confirm the selection.</dd> 
<dt><code>-m</code>, <code>--multi-line</code></dt> 
<dd>Allow selecting more than one line with Space.</dd> 
<dt><code>-n</code>, <code>--name</code>=<var>name</var></dt> 
<dd>Changes the string displayed flush left at the bottom of the browser window from &quot;iSelect&quot;.</dd> 
<dt><code>-t</code>, <code>--title</code>=<var>title</var></dt> 
<dd>Sets the <var>file ...</var>, displayed centered at the bottom of the browser window.</dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><code>-S</code>, <code>--strip-result</code></dt> 
<dd>Strip all leading and trailing whitespace from the result string.</dd> 
<dt><code>-K</code>, <code>--key-result</code></dt> 
<dd>Prefix each result with the key used to confirm the selection. This is usually &quot;<b>RETURN</b>&quot; or &quot;<b>KEY_RIGHT</b>&quot;, but in the presence of <code>-k</code>, this is the (unmapped) <var>key</var>; thus, with <code>-k</code> <var>f</var>, selecting line <code>Foo Bar</code> by pressing ‘<code>f</code>’ yields ‘<code>f:Foo Bar</code>’. A Space is rendered as a literal space, not as &quot;<b>SPACE</b>&quot;.</dd> 
<dt><code>-P</code>, <code>--position-result</code></dt> 
<dd>Prefix each result with its <b>1</b>-based line number in the buffer.</dd> 
<dt><code>-Q</code>, <code>--quit-result</code><code>=</code><var>fallback</var></dt> 
<dd>Write <var>fallback</var> to the standard output stream when quitting.</dd>
</dl> <h3>Giving Feedback</h3>
<dl> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Write the version and licence information to the standard output stream, exit <b>0</b>.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Write the usage string information to the standard error stream, exit <b>0</b>.</dd>
</dl> <h2>KEYSTROKES</h2> <h3>Cursor Movement</h3>
<p>Use these to browse through the selection list:</p> <pre>  CURSOR-UP ..... Move cursor one line up
  CURSOR-DOWN ... Move cursor one line down
  PAGE-UP ....... Move cursor one page up
  PAGE-DOWN ..... Move cursor one page down
  g ............. Goto first line
  G ............. Goto last line</pre> <h3>Line Selection</h3>
<p>Use these to select one line and exit in standard mode, or one or more lines in multi-line mode:</p> <pre>  RETURN ........ Select line and exit
  CURSOR-RIGHT .. Select line and exit
  SPACE ......... Select line and stay (multi-line mode only)
  C ............. Clear current marks  (multi-line mode only)</pre> <h3>Others</h3>
<p>Use these to quit <code>iSelect</code> or to show the help or version pages:</p> <pre>  q ............. Quit (exit without selection)
  CURSOR-LEFT ... Quit (exit without selection)
  h ............. Help Page
  v ............. Version Page</pre> <h2>FILES</h2>
<p>The Curses session is always opened on /dev/tty, because the standard I/O streams are usually tied to pipes.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>if a selection was made, a selection wasn't made, or succumbed to <code>SIGINT</code> or <code>SIGTERM</code>.</dd> 
<dt><b>1</b></dt> 
<dd>if an unknown [<var>o</var>]<var>key</var> was given or an I/O error occurred.</dd>
</dl> <h2>EXAMPLES</h2>
<p>As an example we present a real-life situation where <code>iSelect</code> can enhance existing functionality. We define two shell functions (for your $HOME/.bashrc file) which enhance the shell's <code>cd</code> built-in.</p> <pre>#   database scan
cds () {
    find &quot;$HOME&quot; -type d | sort &gt; ~/.dirs &amp;
}

#   enhanced cd command
cd () {
    if [ -d &quot;$1&quot; ]; then
        builtin cd &quot;$1&quot;
    else
        builtin cd &quot;$(grep -E &quot;/$1[^/]*$&quot; ~/.dirs   |
                      iselect -a -Q &quot;$1&quot; -n &quot;chdir&quot; \
                      -t &quot;Change Directory to...&quot;)&quot;
    fi
}</pre> <p>This <code>cd</code>() is compatible with the built-in in the case where the specified directory actually exists. When it doesn't, the original <code>cd</code> would immediately give an error (assuming <code>CDPATH</code> is not set). This version tries harder by searching for such a directory in a previously-built (via <code>cds</code>()) ($HOME/.dirs) file. When no match is found, <code>iSelect</code> just returns the given directory as the default result and <code>cd</code> fails as usual. When only one directory was found, <code>iSelect</code> gives it to <code>cd</code> silently. Only when more then one directory was found, <code>iSelect</code> shows a menu to pick between matches interactively. The chosen directory is then given to <code>cd</code>.</p>
<p>For more useful examples on how to use <code>iSelect</code>, see /usr/share/doc/iselect/examples.</p> <h2>AUTHORS</h2>
<p>Ralf S. Engelschall ⟨rse@engelschall.com⟩ (<a href="http://www.engelschall.com">http://www.engelschall.com</a>)</p> <h2>SEE ALSO</h2>
<p><a href="https://sr.ht/~nabijaczleweli/ossp">New iSelect Home</a></p>
