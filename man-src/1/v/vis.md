---
title: "vis(1)"
name: "vis"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vis/"
description: "vis – a highly efficient text editor"
---

<p><code>vis</code> – a highly efficient text editor</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>vis</code></td> <td>[<code>-v</code>] [<code>+</code><var>command</var>] [<code>--</code>] [<var>files ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>vis</code> is a highly efficient screen-oriented text editor combining the strengths of both <code>vi(m)</code> and <code>sam</code>. This manual page is intended for users already familiar with <code>vi</code>/<code>sam</code>. Anyone else should almost certainly read a good tutorial on either editor before this manual page. The following options are available:</p>
<dl> 
<dt><code>-v</code></dt> 
<dd>Print version information and exit.</dd> 
<dt><code>+</code><var>command</var></dt> 
<dd>Execute <var>command</var> after loading file.</dd> 
<dt><code>--</code></dt> 
<dd>Denotes the end of the options. Arguments after this will be handled as a file name.</dd>
</dl>
<p>The special file <code>-</code> instructs <code>vis</code> to read from standard input in which case <code>:wq</code> will write to standard output, thereby enabling usage as an interactive filter.</p>
<p>If standard input is redirected and all input is consumed, <code>vis</code> will open /dev/tty to gather further commands. Failure to do so results in program termination.</p> <h3>Selections</h3>
<p><code>vis</code> uses selections as core editing primitives. A selection is a non-empty, directed range with two endpoints called <i>cursor</i> and <i>anchor</i>. A selection can be anchored in which case the anchor remains fixed while only the position of the cursor is adjusted. For non-anchored selections both endpoints are updated. A singleton selection covers one character on which both cursor and anchor reside. There always exists a primary selection which remains visible (i.e. changes to its position will adjust the viewport).</p> <h3>Modes</h3>
<p><code>vis</code> employs the same <i>modal</i> editing approach as <code>vi</code>. It supports a ‘normal’, ‘operator pending’, ‘insert’, ‘replace’ and ‘visual’ (in both line and character wise variants) mode. The visual block and ex modes are deliberately not implemented, instead <code>vis</code> has built in support for multiple selections and an <i>interactive</i> variant of the structural regular expression based command language of <code>sam</code>.</p>
<p>In normal mode all selections are non-anchored and reduced to a single character.</p> <h3>Undo/Redo</h3>
<p><code>vis</code> uses an undo tree to keep track of text revisions. The <code>u</code> (undo) and ⟨<code>C-r</code>⟩ (redo) commands can be used to traverse the tree along the main branch. <code>g+</code> and <code>g-</code> traverse the history in chronological order. The <code>:earlier</code> and <code>:later</code> commands provide means to restore the text to an arbitrary state.</p> <h3>Marks</h3>
<p>A mark associates a symbolic name to a set of selections. A stored selection becomes invalid when its delimiting boundaries change in the underlying buffer. If said changes are later undone the mark becomes valid again. <code>m</code> sets a mark, <code>M</code> restores it. For example, <code>'</code><var>a</var><code>m</code> sets the mark <var>a</var> while <code>'</code><var>a</var><code>M</code> restores it. Use of <code>m</code> or <code>M</code> without specifying a mark uses the default mark.</p>
<p>Available marks are:</p>
<dl> 
<dt><code>''</code></dt> 
<dd>default mark</dd> 
<dt><code>'^</code></dt> 
<dd>active selections when leaving visual mode</dd> 
<dt><code>'a</code>–<code>'z</code></dt> 
<dd>general purpose marks</dd>
</dl>
<p>No marks across files are supported. Marks are not preserved over editing sessions.</p> <h3>Jump list</h3>
<p>A per window, fixed sized file local jump list exists which stores marks (i.e. set of selections).</p>
<dl> 
<dt><code>g&lt;</code></dt> 
<dd>jump backward</dd> 
<dt><code>g&gt;</code></dt> 
<dd>jump forward</dd> 
<dt><code>gs</code></dt> 
<dd>save currently active selections</dd>
</dl> <h3>Registers</h3>
<p>Registers are named lists of text. Uninitialized register slots default to the empty string. Available registers are:</p>
<dl> 
<dt><code>&quot;&quot;</code></dt> 
<dd>default register</dd> 
<dt><code>&quot;a</code>–<code>&quot;z</code></dt> 
<dd>general purpose registers</dd> 
<dt><code>&quot;A</code>–<code>&quot;Z</code></dt> 
<dd>append to corresponding general purpose register</dd> 
<dt><code>&quot;*</code>, <code>&quot;+</code></dt> 
<dd>system clipboard integration via shell script vis-clipboard(1)</dd> 
<dt><code>&quot;0</code></dt> 
<dd>yank register, most recently yanked range</dd> 
<dt><code>&quot;1</code>–<code>&quot;9</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>&quot;&amp;</code></dt> 
<dd>sub expression matches of most recent <code>x</code> or <code>y</code> command</dd> 
<dt><code>&quot;/</code></dt> 
<dd>search register, most recently used search pattern</dd> 
<dt><code>&quot;:</code></dt> 
<dd>command register, most recently executed command</dd> 
<dt><code>&quot;_</code></dt> 
<dd>black hole (/dev/null) register, ignore content is always empty</dd> 
<dt><code>&quot;#</code></dt> 
<dd>selection number (readonly)</dd>
</dl>
<p>If no explicit register is specified the default register is used.</p> <h3>Macros</h3>
<p>The general purpose registers <code>&quot;a</code>–<code>&quot;z</code> can be used to record macros. Use one of <code>&quot;A</code>–<code>&quot;Z</code> to append to an existing macro. <code>q</code> starts a recording, <code>@</code> plays it back. <code>@@</code> refers to the most recently recorded macro. <code>@:</code> repeats the last <code>:</code>-command. <code>@/</code> is equivalent to <code>n</code> in normal mode. These operations always use the first register slot.</p> <h3>Encoding, Tab and Newline handling</h3>
<p><code>vis</code> always assumes the input file to be UTF-8 encoded with <code>\n</code> line endings. If you wish to edit files with legacy encodings or non-Unix line endings, use <a href="/docs/linux/man/1-iconv/">iconv</a>(1) and <a href="/docs/linux/man/1-dos2unix/">dos2unix</a>(1) to convert them as needed. ⟨<code>Tab</code>⟩ can optionally be expanded to a configurable number of spaces (see SET OPTIONS).</p> <h3>Mouse support</h3>
<p>The mouse is currently not used at all.</p> <h2>SAM COMMANDS</h2>
<p><code>vis</code> supports an interactive variant of the structural regular expression based command language introduced by <a href="/docs/linux/man/1-sam/">sam</a>(1).</p> <h3>Regular expressions</h3>
<p><code>vis</code> currently defers regular expression matching to the underlying C library. It uses what POSIX refers to as “Extended Regular Expressions” as described in <a href="/docs/linux/man/7-regex/">regex</a>(7). The anchors <code>^</code> and <code>$</code> match the beginning / end of the range they are applied to. Additionally <code>\n</code> and <code>\t</code> may be used to refer to newlines and tabs, respectively. The <code>.</code> atom matches any character except newline. The empty regular expression stands for the last complete expression encountered.</p> <h3>Addresses</h3>
<p>An address identifies a substring (or range) in a file. In the following “character <var>n</var>” means the null string after the <var>n</var>-th character in the file, with 1 the first character in the file. “Line <var>n</var>” means the <var>n</var>-th match, starting at the beginning of the file, of the regular expression “<code>.*\n?</code>”.</p>
<p>All windows always have at least one current substring which is the default address. In sam this is referred to as <b>dot</b>. In <code>vis</code> multiple “dots” (or selections) can exist at the same time.</p> <h3>Simple addresses</h3>
<dl> 
<dt><code>#</code><var>n</var></dt> 
<dd>The empty string after character <var>n</var>; <code>#0</code> is the beginning of the file.</dd> 
<dt><var>n</var></dt> 
<dd>Line <var>n</var>.</dd> 
<dt><code>/</code><var>regexp</var><code>/</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>?</code><var>regexp</var><code>?</code></dt> 
<dd>The substring that matches the regular expression, found by looking towards the end (<code>/</code>) or beginning (<code>?</code>) of the file. The search does not wrap around when hitting the end (start) of the file.</dd> 
<dt><code>0</code></dt> 
<dd>The string before the first full line. This is not necessarily the null string; see <code>+</code> and <code>-</code> below.</dd> 
<dt><code>$</code></dt> 
<dd>The null string at the end of the file.</dd> 
<dt><code>.</code></dt> 
<dd>Dot, the current range.</dd> 
<dt><code>'</code><var>m</var></dt> 
<dd>The mark <var>m</var> in the file.</dd>
</dl> <h3>Compound addresses</h3>
<p>In the following, <var>a1</var> and <var>a2</var> are addresses.</p>
<dl> 
<dt><var>a1</var><code>+</code><var>a2</var></dt> 
<dd>The address <var>a2</var> evaluated starting at the end of <var>a1</var>.</dd> 
<dt><var>a1</var><code>-</code><var>a2</var></dt> 
<dd>The address <var>a2</var> evaluated looking the reverse direction starting at the beginning of <var>a1</var>.</dd> 
<dt><var>a1</var><code>,</code><var>a2</var></dt> 
<dd>The substring from the beginning of <var>a1</var> to the end of <var>a2</var>. If <var>a1</var> is missing, <code>0</code> is substituted. If <var>a2</var> is missing, <code>$</code> is substituted.</dd> 
<dt><var>a1</var><code>;</code><var>a2</var></dt> 
<dd>Like <var>a1</var><code>,</code><var>a2</var> but with <var>a2</var> evaluated at the end of, and range set to, <var>a1</var>.</dd>
</dl>
<p>The operators <code>+</code> and <code>-</code> are high precedence, while <code>,</code> and <code>;</code> are low precedence.</p>
<p>In both <code>+</code> and <code>-</code> forms, if <var>a2</var> is a line or character address with a missing number, the number defaults to 1. If <var>a1</var> is missing, <code>.</code> is substituted. If both <var>a1</var> and <var>a2</var> are present and distinguishable, <code>+</code> may be elided. <var>a2</var> may be a regular expression; if it is delimited by <code>?</code> characters, the effect of the <code>+</code> or <code>-</code> is reversed. The <code>%</code> sign is an alias for <code>,</code> and hence <code>0,$</code>. It is an error for a compound address to represent a malformed substring.</p> <h3>Commands</h3>
<p>In the following, text demarcated by slashes represents text delimited by any printable ASCII character except alphanumerics. Any number of trailing delimiters may be elided, with multiple elisions then representing null strings, but the first delimiter must always be present. In any delimited text, newline may not appear literally; <code>\n</code> and <code>\t</code> may be typed for newline and tab; <code>\/</code> quotes the delimiter, here <code>/</code>. An ampersand <code>&amp;</code> and <code>\</code><var>n</var>, where <var>n</var> is a digit (1–9) are replaced by the corresponding register. Backslash is otherwise interpreted literally.</p>
<p>Most commands may be prefixed with an address to indicate their range of operation. If a command takes an address and none is supplied, a default address is used. In normal mode this equates to the character the selection is currently over. If only one selection exists <code>x</code> and <code>y</code> default to the whole file <code>0,$</code>. In normal mode the write commands <code>w</code> and <code>wq</code> always apply to the whole file. Commands are executed once for every selection. In visual mode the commands are applied to every selection as if an implicit <code>x</code> command, matching the existing selections, was present.</p>
<p>In the description, “range” is used to represent whatever address is supplied.</p>
<p>Many commands create new selections as a side effect when issued from a visual mode. If so, it is always to the “result” of the change: the new text for an insertion, the empty string for a deletion, the command output of a filter etc. If after a successful command execution no selections remain, the editor will switch to normal mode, otherwise it remains in visual mode. This allows <i>interactive</i> refinements of ranges.</p> <h3>Text commands</h3>
<dl> 
<dt><code>a</code>[<var>count</var>]/<var>text</var><code>/</code></dt> 
<dd>Insert the <var>text</var> <var>count</var> times into the file after the range. <p>May also be written as</p> <pre> a
 lines
 of
 text
 .</pre> </dd> 
<dt><code>c</code> or <code>i</code></dt> 
<dd>Same as <code>a</code>, but <code>c</code> replaces the text, while <code>i</code> inserts <i>before</i> the range.</dd> 
<dt><code>d</code></dt> 
<dd>Delete the text in range.</dd>
</dl> <h3>Display commands</h3>
<dl> 
<dt><code>p</code></dt> 
<dd>Create a new selection for the range.</dd>
</dl> <h3>I/O commands</h3>
<dl> 
<dt><code>e</code>[<code>!</code>] [file name]</dt> 
<dd>Replace the file by the contents of the named external file. If no file name is given, reload file from disk.</dd> 
<dt><code>r</code> <var>file name</var></dt> 
<dd>Replace the text in the range by the contents of the named external file.</dd> 
<dt><code>w</code>[<code>!</code>] [<var>file name</var>]</dt> 
<dd>Write the range (default <code>0,$</code>) to the named external file.</dd> 
<dt><code>wq</code>[<code>!</code>] [<var>file name</var>]</dt> 
<dd>Same as <code>w</code>, but close file afterwards.</dd>
</dl>
<p>If the file name argument is absent from any of these, the current file name is used. <code>e</code> always sets the file name, <code>w</code> will do so if the file has no name. Forcing the <code>e</code> command with <code>!</code> will discard any unsaved changes. Forcing <code>w</code> will overwrite the file on disk even if it has been externally modified since loading it. Write commands with a non-default addresses and no file name are destructive and need always to be forced.</p>
<dl> 
<dt><code>&lt;</code> <var>shell command</var></dt> 
<dd>Replace the range by the standard output of the shell command.</dd> 
<dt><code>&gt;</code> <var>shell command</var></dt> 
<dd>Sends the range to the standard input of the shell command.</dd> 
<dt><code>|</code> <var>shell command</var></dt> 
<dd>Send the range to the standard input, and replace it by the standard output, of the shell command.</dd> 
<dt><code>!</code> <var>shell command</var></dt> 
<dd>Run interactive shell command, redirect keyboard input to it.</dd> 
<dt><code>cd</code> <var>directory</var></dt> 
<dd>Change working directory. If no directory is specified, <code>$HOME</code> is used.</dd>
</dl>
<p>In any of <code>&lt;</code>, <code>&gt;</code>, <code>|</code>, or <code>!</code>, if the shell command is omitted, the last shell command (of any type) is substituted. Unless the file being edited is unnamed, all these external commands can refer to its absolute path and file name through the <code>vis_filepath</code> and <code>vis_filename</code> environment variables.</p> <h3>Loops and conditionals</h3>
<dl> 
<dt><code>x/</code><var>regexp</var><code>/</code> [<var>command</var>]</dt> 
<dd>For each match of the regular expression in the range, run the command with range set to the match. If the regular expression and its slashes are omitted, <var>/.*\n/</var> is assumed. Null string matches potentially occur before every character of the range and at the end of the range. <p>The <code>&quot;1</code>–<code>&quot;9</code> and <code>&quot;&amp;</code> registers are updated with the (sub) expression matches of the pattern.</p> </dd> 
<dt><code>y/</code><var>regexp</var><code>/</code> [<var>command</var>]</dt> 
<dd>Like <code>x</code>, but run the command for each substring that lies before, between, or after the matches that would be generated by <code>x</code>. There is no default behavior. Null substrings potentially occur before every character in the range.</dd> 
<dt><code>X/</code><var>regexp</var><code>/</code> <var>command</var></dt> 
<dd>For each file whose file name matches the regular expression, make that the current file and run the command. If the expression is omitted, the command is run in every file.</dd> 
<dt><code>Y/</code><var>regexp</var><code>/</code> <var>command</var></dt> 
<dd>Same as <code>X</code>, but for files that do not match the regular expression, and the expression is required.</dd> 
<dt><code>g</code>[<var>count</var>][<var>/regexp/</var>] <var>command</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>v</code>[<var>count</var>][<var>/regexp/</var>] <var>command</var></dt> 
<dd>If the <var>count</var> range contains (<code>g</code>) or does not contain (<code>v</code>) a match for the expression, run command on the range. <p>The <var>count</var> specifier has the following format, where <var>n</var> and <var>m</var> are integers denoting the ranges.</p> <dl> 
<dt><var>n</var><code>,</code><var>m</var></dt> 
<dd>The closed interval from <var>n</var> to <var>m</var>. If <var>n</var> is missing, <code>1</code> is substituted. If <var>m</var> is missing, <code>∞</code> is substituted. Negative values are interpreted relative to the last range.</dd> 
<dt><code>%</code><var>n</var></dt> 
<dd>Matches every <var>n</var>-th range.</dd> </dl> </dd>
</dl>
<p>These may be nested arbitrarily deeply. An empty command in an <code>x</code> or <code>y</code> defaults to <code>p</code>. <code>X</code>, <code>Y</code>, <code>g</code> and <code>v</code> do not have defaults.</p> <h3>Grouping and multiple changes</h3>
<p>Commands may be grouped by enclosing them in curly braces. Semantically, the opening brace is like a command: it takes an (optional) address and runs each sub-command on the range. Commands within the braces are executed sequentially, but changes made by one command are not visible to other commands.</p>
<p>When a command makes a number of changes to a file, as in <code>x/</code><var>re</var><code>/</code> <code>c/</code><var>text</var><code>/</code>, the addresses of all changes are computed based on the initial state. If the changes are non-overlapping, they are applied in the specified order. Conflicting changes are rejected.</p>
<p>Braces may be nested arbitrarily.</p> <h2>VI(M) KEY BINDINGS</h2>
<p>In the following sections angle brackets are used to denote special keys. The prefixes <code>C-</code>, <code>S-</code>, and <code>M-</code> are used to refer to the ⟨Ctrl⟩, ⟨Shift⟩ and ⟨Alt⟩ modifiers, respectively.</p>
<p>All active key bindings can be listed at runtime using the <code>:help</code> command.</p> <h3>Operators</h3>
<p>Operators perform a certain operation on a text range indicated by either a motion, a text object or an existing selection.</p>
<p>When used in normal mode, the following operators wait for a motion, putting vis into operator pending mode.</p>
<dl> 
<dt><code>c</code></dt> 
<dd>change, delete range and enter insert mode</dd> 
<dt><code>d</code></dt> 
<dd>delete, cut range to register</dd> 
<dt><code>&lt;</code></dt> 
<dd>shift-left, decrease indent</dd> 
<dt><code>&gt;</code></dt> 
<dd>shift-right, increase indent</dd> 
<dt><code>y</code></dt> 
<dd>yank, copy range to register</dd>
</dl>
<p>When used in normal mode, the following actions take effect immediately.</p>
<dl> 
<dt><code>=</code></dt> 
<dd>format, filter range through <a href="/docs/linux/man/1-fmt/">fmt</a>(1)</dd> 
<dt><code>gu</code></dt> 
<dd>make lowercase</dd> 
<dt><code>gU</code></dt> 
<dd>make uppercase</dd> 
<dt><code>g~</code></dt> 
<dd>swap case</dd> 
<dt><code>J</code></dt> 
<dd>join lines, insert spaces in between</dd> 
<dt><code>gJ</code></dt> 
<dd>join lines remove any delimiting white spaces</dd> 
<dt><code>p</code></dt> 
<dd>put register content after cursor</dd> 
<dt><code>P</code></dt> 
<dd>put register content before cursor</dd>
</dl> <h3>Motions</h3>
<p>Motions take an initial file position and transform it to a destination file position, thereby defining a range.</p>

<dl> 
<dt><code>0</code></dt> 
<dd>start of line</dd> 
<dt><code>b</code></dt> 
<dd>previous start of a word</dd> 
<dt><code>B</code></dt> 
<dd>previous start of a WORD</dd> 
<dt><code>$</code></dt> 
<dd>end of line</dd> 
<dt><code>e</code></dt> 
<dd>next end of a word</dd> 
<dt><code>E</code></dt> 
<dd>next end of a WORD</dd> 
<dt><code>F</code>⟨<var>char</var>⟩</dt> 
<dd>to next occurrence of ⟨<var>char</var>⟩ to the left</dd> 
<dt><code>f</code>⟨<var>char</var>⟩</dt> 
<dd>to next occurrence of ⟨<var>char</var>⟩ to the right</dd> 
<dt><code>^</code></dt> 
<dd>first non-blank of line</dd> 
<dt><code>g0</code></dt> 
<dd>begin of display line</dd> 
<dt><code>g$</code></dt> 
<dd>end of display line</dd> 
<dt><code>ge</code></dt> 
<dd>previous end of a word</dd> 
<dt><code>gE</code></dt> 
<dd>previous end of a WORD</dd> 
<dt><code>gg</code></dt> 
<dd>begin of file</dd> 
<dt><code>G</code></dt> 
<dd>goto line or end of file</dd> 
<dt><code>gj</code></dt> 
<dd>display line down</dd> 
<dt><code>gk</code></dt> 
<dd>display line up</dd> 
<dt><code>gh</code></dt> 
<dd>codepoint left</dd> 
<dt><code>gl</code></dt> 
<dd>codepoint right</dd> 
<dt><code>gH</code></dt> 
<dd>byte left</dd> 
<dt><code>gL</code></dt> 
<dd>byte right</dd> 
<dt><code>g_</code></dt> 
<dd>last non-blank of line</dd> 
<dt><code>gm</code></dt> 
<dd>middle of display line</dd> 
<dt><code>g|</code></dt> 
<dd>goto column</dd> 
<dt><code>h</code></dt> 
<dd>char left</dd> 
<dt><code>H</code></dt> 
<dd>goto top/home line of window</dd> 
<dt><code>j</code></dt> 
<dd>line down</dd> 
<dt><code>k</code></dt> 
<dd>line up</dd> 
<dt><code>l</code></dt> 
<dd>char right</dd> 
<dt><code>L</code></dt> 
<dd>goto bottom/last line of window</dd> 
<dt><code>%</code></dt> 
<dd>match bracket, quote or backtick</dd> 
<dt><code>}</code></dt> 
<dd>next paragraph</dd> 
<dt><code>)</code></dt> 
<dd>next sentence</dd> 
<dt><code>N</code></dt> 
<dd>repeat last search backwards</dd> 
<dt><code>n</code></dt> 
<dd>repeat last search forward</dd> 
<dt><code>[{</code></dt> 
<dd>previous start of block</dd> 
<dt><code>]}</code></dt> 
<dd>next start of block</dd> 
<dt><code>[(</code></dt> 
<dd>previous start of parentheses pair</dd> 
<dt><code>])</code></dt> 
<dd>next start of parentheses pair</dd> 
<dt><code>{</code></dt> 
<dd>previous paragraph</dd> 
<dt><code>(</code></dt> 
<dd>previous sentence</dd> 
<dt><code>;</code></dt> 
<dd>repeat last to/till movement</dd> 
<dt><code>,</code></dt> 
<dd>repeat last to/till movement but in opposite direction</dd> 
<dt><code>#</code></dt> 
<dd>search word under selection backwards</dd> 
<dt><code>*</code></dt> 
<dd>search word under selection forwards</dd> 
<dt><code>T</code>⟨<var>char</var>⟩</dt> 
<dd>till before next occurrence of ⟨<var>char</var>⟩ to the left</dd> 
<dt><code>t</code>⟨<var>char</var>⟩</dt> 
<dd>till before next occurrence of ⟨<var>char</var>⟩ to the right</dd> 
<dt><code>?</code><var>pattern</var></dt> 
<dd>to next match of <var>pattern</var> in backward direction</dd> 
<dt><code>/</code><var>pattern</var></dt> 
<dd>to next match of <var>pattern</var> in forward direction</dd> 
<dt><code>w</code></dt> 
<dd>next start of a word</dd> 
<dt><code>W</code></dt> 
<dd>next start of a WORD</dd>
</dl> <h3>Text objects</h3>
<p>Text objects take an initial file position and transform it to a range where the former does not necessarily have to be contained in the latter. All of the following text objects are implemented in an inner variant (prefixed with <code>i</code>) where the surrounding white space or delimiting characters are not part of the resulting range and a normal variant (prefixed with <code>a</code>) where they are.</p>

<dl> 
<dt><code>w</code></dt> 
<dd>word</dd> 
<dt><code>W</code></dt> 
<dd>WORD</dd> 
<dt><code>s</code></dt> 
<dd>sentence</dd> 
<dt><code>p</code></dt> 
<dd>paragraph</dd> 
<dt><code>[, ], (, ), {, }, &lt;, &gt;, &quot;, ', `</code></dt> 
<dd>block enclosed by these symbols</dd>
</dl>
<p>Further available text objects include:</p>
<dl> 
<dt><code>gn</code></dt> 
<dd>matches the last used search term in forward direction</dd> 
<dt><code>gN</code></dt> 
<dd>matches the last used search term in backward direction</dd> 
<dt><code>al</code></dt> 
<dd>current line</dd> 
<dt><code>il</code></dt> 
<dd>current line without leading and trailing white spaces</dd>
</dl> <h3>Multiple Selections</h3>
<p><code>vis</code> supports multiple selections with immediate visual feedback. There always exists one primary selection located within the current view port. Additional selections can be created as needed. If more than one selection exists, the primary one is styled differently.</p>
<p>To manipulate selections use in normal mode:</p>

<dl> 
<dt>⟨<code>C-k</code>⟩</dt> 
<dd>create count new selections on the lines above</dd> 
<dt>⟨<code>C-M-k</code>⟩</dt> 
<dd>create count new selections on the lines above the first selection</dd> 
<dt>⟨<code>C-j</code>⟩</dt> 
<dd>create count new selections on the lines below</dd> 
<dt>⟨<code>C-M-j</code>⟩</dt> 
<dd>create count new selections on the lines below the last selection</dd> 
<dt>⟨<code>C-p</code>⟩</dt> 
<dd>remove primary selection</dd> 
<dt>⟨<code>C-n</code>⟩</dt> 
<dd>select word the selection is currently over, switch to visual mode</dd> 
<dt>⟨<code>C-u</code>⟩</dt> 
<dd>make the count previous selection primary</dd> 
<dt>⟨<code>C-d</code>⟩</dt> 
<dd>make the count next selection primary</dd> 
<dt>⟨<code>C-c</code>⟩</dt> 
<dd>remove the count selection column</dd> 
<dt>⟨<code>C-l</code>⟩</dt> 
<dd>remove all but the count selection column</dd> 
<dt>⟨<code>Tab</code>⟩</dt> 
<dd>try to align all selections on the same column</dd> 
<dt>⟨<code>Escape</code>⟩</dt> 
<dd>dispose all but the primary selection</dd>
</dl>
<p>The visual modes were enhanced to recognize:</p>

<dl> 
<dt><code>I</code></dt> 
<dd>create a selection at the start of every selected line</dd> 
<dt><code>A</code></dt> 
<dd>create a selection at the end of every selected line</dd> 
<dt>⟨<code>Tab</code>⟩</dt> 
<dd>left align selections by inserting spaces</dd> 
<dt>⟨<code>S-Tab</code>⟩</dt> 
<dd>right align selections by inserting spaces</dd> 
<dt>⟨<code>C-a</code>⟩</dt> 
<dd>create new selections everywhere matching current word or selection</dd> 
<dt>⟨<code>C-n</code>⟩</dt> 
<dd>create new selection and select next word matching current selection</dd> 
<dt>⟨<code>C-x</code>⟩</dt> 
<dd>clear (skip) current selection, but select next matching word</dd> 
<dt>⟨<code>C-p</code>⟩</dt> 
<dd>remove primary selection</dd> 
<dt>⟨<code>C-u</code>⟩ ⟨<code>C-k</code>⟩</dt> 
<dd>make the count previous selection primary</dd> 
<dt>⟨<code>C-d</code>⟩ ⟨<code>C-j</code>⟩</dt> 
<dd>make the count next selection primary</dd> 
<dt>⟨<code>C-c</code>⟩</dt> 
<dd>remove the count selection column</dd> 
<dt>⟨<code>C-l</code>⟩</dt> 
<dd>remove all but the count selection column</dd> 
<dt><code>+</code></dt> 
<dd>rotate selections rightwards count times</dd> 
<dt><code>-</code></dt> 
<dd>rotate selections leftwards count times</dd> 
<dt><code>_</code></dt> 
<dd>trim selections, remove leading and trailing white space</dd> 
<dt><code>o</code></dt> 
<dd>flip selection direction, swap cursor and anchor</dd> 
<dt>⟨<code>Escape</code>⟩</dt> 
<dd>clear all selections, switch to normal mode</dd>
</dl>
<p>In insert and replace mode:</p>

<dl> 
<dt>⟨<code>S-Tab</code>⟩</dt> 
<dd>align all selections by inserting spaces</dd>
</dl>
<p>Selections can be manipulated using set operations. The first operand is the currently active selections while the second can be specified as a mark. For example, <code>'</code><var>a</var><code>|</code> produces the union of the mark <var>a</var> and the current selection. Use of set operations without specifying a mark use the default mark as the first operand.</p>

<dl> 
<dt><code>|</code></dt> 
<dd>set union</dd> 
<dt><code>&amp;</code></dt> 
<dd>set intersection</dd> 
<dt><code>\</code></dt> 
<dd>set minus</dd> 
<dt><code>~</code></dt> 
<dd>set complement</dd>
</dl> <h2>VI(M) COMMANDS</h2>
<p>Any unique prefix can be used to abbreviate a command.</p> <h3>File and Window management</h3>
<p>A file must be opened in at least one window. If the last window displaying a certain file is closed all unsaved changes are discarded. Windows are equally sized and can be displayed in rows (horizontally) or in columns (vertically). The ⟨<code>C-w</code>⟩ <code>h</code>, ⟨<code>C-w</code>⟩ <code>j</code>, ⟨<code>C-w</code>⟩ <code>k</code> and ⟨<code>C-w</code>⟩ <code>l</code> key mappings can be used to switch between windows.</p>
<dl> 
<dt><code>:new</code></dt> 
<dd>open an empty window, arranged as a new row (horizontally)</dd> 
<dt><code>:vnew</code></dt> 
<dd>open an empty window, arranged as a new column (vertically)</dd> 
<dt><code>:open</code>[<code>!</code>] [<var>file name</var>]</dt> 
<dd>open a new window, displaying file name if given</dd> 
<dt><code>:split</code> [<var>file name</var>]</dt> 
<dd>split window into rows (horizontally)</dd> 
<dt><code>:vsplit</code> [<var>file name</var>]</dt> 
<dd>split window into columns (vertically)</dd> 
<dt><code>:q</code>[<code>!</code>] [<var>exit code</var>]</dt> 
<dd>close currently focused window</dd> 
<dt><code>:qall</code>[<code>!</code>] [<var>exit code</var>]</dt> 
<dd>close all windows, terminate editor with exit code (defaults to 0)</dd>
</dl>
<p>Commands taking a file name will invoke the vis-open(1) utility, if given a file pattern or directory.</p> <h3>Runtime key mappings</h3>
<p><code>vis</code> supports global as well as window local run time key mappings which are always evaluated recursively.</p>
<dl> 
<dt><code>:map</code>[<code>!</code>] <var>mode</var> <var>lhs</var> <var>rhs</var></dt> 
<dd>add a global key mapping</dd> 
<dt><code>:map-window</code>[<code>!</code>] <var>mode</var> <var>lhs</var> <var>rhs</var></dt> 
<dd>add a window local key mapping</dd> 
<dt><code>:unmap</code> <var>mode</var> <var>lhs</var></dt> 
<dd>remove a global key mapping</dd> 
<dt><code>:unmap-window</code> <var>mode</var> <var>lhs</var></dt> 
<dd>remove a window local key mapping</dd>
</dl>
<p>In the above <var>mode</var> refers to one of ‘<code>normal</code>’, ‘<code>insert</code>’, ‘<code>replace</code>’, ‘<code>visual</code>’, ‘<code>visual-line</code>’ or ‘<code>operator-pending</code>’; <var>lhs</var> refers to the key to map and <var>rhs</var> is a key action or alias. An existing mapping may be overridden by forcing the map command by specifying <code>!</code>.</p>
<p>Because key mappings are always recursive, doing something like:</p>

<p><code>:map! normal j 2j</code></p>
<p>will not work because it would enter an endless loop. Instead, <code>vis</code> uses pseudo keys referred to as key actions which can be used to invoke a set of available editor functions. <code>:help</code> lists all currently active key bindings as well as all available symbolic keys.</p> <h3>Keyboard Layout Specific Mappings</h3>
<p>In order to facilitate usage of non-latin keyboard layouts, <code>vis</code> allows one to map locale specific keys to their latin equivalents by means of the</p>

<p><code>:langmap</code> <var>locale-keys</var> <var>latin-keys</var></p>
<p>command. As an example, the following maps the movement keys in Russian layout:</p>

<p><code>:langmap ролд hjkl</code></p>
<p>If the key sequences have not the same length, the remainder of the longer sequence will be discarded.</p>
<p>The defined mappings take effect in all non-input modes, i.e. everywhere except in insert and replace mode.</p> <h3>Undo/Redo</h3>
<dl> 
<dt><code>:earlier</code> [<var>count</var>]</dt> 
<dd>revert to older text state</dd> 
<dt><code>:later</code> [<var>count</var>]</dt> 
<dd>revert to newer text state</dd>
</dl>
<p>If count is suffixed by either of <b>d</b> (days), <b>h</b> (hours), <b>m</b> (minutes) or <b>s</b> (seconds) it is interpreted as an offset from the current system time and the closest available text state is restored.</p> <h2>SET OPTIONS</h2>
<p>There are a small number of options that may be set (or unset) to change the editor's behavior using the <code>:set</code> command. This section describes the options, their abbreviations and their default values. Boolean options can be toggled by appending <b>!</b> to the option name.</p>
<p>In each entry below, the first part of the tag line is the full name of the option, followed by any equivalent abbreviations. The part in square brackets is the default value of the option.</p>
<dl> 
<dt><code>shell</code> [“/bin/sh”]</dt> 
<dd>User shell to use for external commands, overrides <code>SHELL</code> and shell field of password database /etc/passwd</dd> 
<dt><code>escdelay</code> [<var>50</var>]</dt> 
<dd>Milliseconds to wait before deciding whether an escape sequence should be treated as an ⟨<code>Escape</code>⟩ key.</dd> 
<dt><code>tabwidth</code>, <code>tw</code> [<var>8</var>]</dt> 
<dd>Display width of a tab and number of spaces to use if <code>expandtab</code> is enabled.</dd> 
<dt><code>autoindent</code>, <code>ai</code> [<code>off</code>]</dt> 
<dd>Automatically indent new lines by copying white space from previous line.</dd> 
<dt><code>expandtab</code>, <code>et</code> [<code>off</code>]</dt> 
<dd>Whether ⟨<code>Tab</code>⟩ should be expanded to <code>tabwidth</code> spaces.</dd> 
<dt><code>number</code>, <code>nu</code> [<code>off</code>]</dt> 
<dd>Display absolute line numbers.</dd> 
<dt><code>relativenumbers</code>, <code>rnu</code> [<code>off</code>]</dt> 
<dd>Display relative line numbers.</dd> 
<dt><code>cursorline</code>, <code>cul</code> [<code>off</code>]</dt> 
<dd>Highlight line primary cursor resides on.</dd> 
<dt><code>colorcolumn</code>, <code>cc</code> [<var>0</var>]</dt> 
<dd>Highlight a fixed column.</dd> 
<dt><code>horizon</code> [<var>32768</var>]</dt> 
<dd>How many bytes back the lexer will look to synchronize parsing.</dd> 
<dt><code>theme</code> [“default-16” or “default-256”]</dt> 
<dd>Color theme to use, name without file extension. Loaded from a themes/ sub directory of the paths listed in the FILES section.</dd> 
<dt><code>syntax</code> [<code>auto</code>]</dt> 
<dd>Syntax highlighting lexer to use, name without file extension.</dd> 
<dt><code>showtabs</code> [<code>off</code>]</dt> 
<dd>Whether to display replacement symbol instead of tabs.</dd> 
<dt><code>shownewlines</code> [<code>off</code>]</dt> 
<dd>Whether to display replacement symbol instead of newlines.</dd> 
<dt><code>showspaces</code> [<code>off</code>]</dt> 
<dd>Whether to display replacement symbol instead of blank cells.</dd> 
<dt><code>showeof</code> [<code>on</code>]</dt> 
<dd>Whether to display replacement symbol for lines after the end of the file.</dd> 
<dt><code>savemethod</code> [<var>auto</var>]</dt> 
<dd>How the current file should be saved, <var>atomic</var> which uses <a href="/docs/linux/man/2-rename/">rename</a>(2) to atomically replace the file, <var>inplace</var> which truncates the file and then rewrites it or <var>auto</var> which tries the former before falling back to the latter. The rename method fails for symlinks, hardlinks, in case of insufficient directory permissions or when either the file owner, group, POSIX ACL or SELinux labels can not be restored.</dd> 
<dt><code>loadmethod</code> [<var>auto</var>]</dt> 
<dd>How existing files should be loaded, <var>read</var> which copies the file content to an independent in-memory buffer, <var>mmap</var> which memory maps the file from disk and uses OS capabilities as caching layer or <var>auto</var> which tries the former for files smaller than 8Mb and the latter for lager ones. WARNING: modifying a memory mapped file in-place will cause data loss.</dd> 
<dt><code>layout</code> [“v” or “h”]</dt> 
<dd>Whether to use vertical or horizontal layout.</dd> 
<dt><code>ignorecase</code>, <code>ic</code> [<code>off</code>]</dt> 
<dd>Whether to ignore case when searching.</dd> 
<dt><code>wrapcolumn</code>, <code>wc</code> [<var>0</var>]</dt> 
<dd>Wrap lines at minimum of window width and wrapcolumn.</dd> 
<dt><code>breakat</code>, <code>brk</code> [“”]</dt> 
<dd>Characters which might cause a word wrap.</dd>
</dl> <h2>COMMAND and SEARCH PROMPT</h2>
<p>The command and search prompt as opened by <code>:</code>, <code>/</code>, or <code>?</code> is implemented as a single line height window, displaying a regular file whose editing starts in insert mode. ⟨<code>Escape</code>⟩ switches to normal mode, a second ⟨<code>Escape</code>⟩ cancels the prompt. ⟨<code>Up</code>⟩ enlarges the window, giving access to the command history. ⟨<code>C-v</code>⟩ ⟨<code>Enter</code>⟩ inserts a literal new line thus enabling multiline commands. ⟨<code>Enter</code>⟩ executes the visual selection if present, or else everything in the region spawned by the selection position and the delimiting prompt symbols at the start of adjacent lines.</p> <h2>CONFIGURATION</h2>
<p><code>vis</code> uses Lua for configuration and scripting purposes. During startup visrc.lua (see the FILES section) is sourced which can be used to set personal configuration options. As an example the following will enable the display of line numbers:</p>

<p><code>vis:command('set number')</code></p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>VIS_PATH</code></dt> 
<dd>The default path to use to load Lua support files.</dd> 
<dt><code>HOME</code></dt> 
<dd>The home directory used for the <code>cd</code> command if no argument is given.</dd> 
<dt><code>TERM</code></dt> 
<dd>The terminal type to use to initialize the curses interface, defaults to <b>xterm</b> if unset.</dd> 
<dt><code>SHELL</code></dt> 
<dd>The command shell to use for I/O related commands like <code>!</code>, <code>&gt;</code>, <code>&lt;</code> and <code>|</code>.</dd> 
<dt><code>XDG_CONFIG_HOME</code></dt> 
<dd>The configuration directory to use, defaults to $HOME/.config if unset.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<dl> 
<dt><code>SIGSTOP</code></dt> 
<dd>Suspend editor.</dd> 
<dt><code>SIGCONT</code></dt> 
<dd>Resume editor.</dd> 
<dt><code>SIGBUS</code></dt> 
<dd>An <a href="/docs/linux/man/2-mmap/">mmap</a>(2) ed file got truncated, unsaved file contents will be lost.</dd> 
<dt><code>SIGHUP</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>SIGTERM</code></dt> 
<dd>Restore initial terminal state. Unsaved file contents will be lost.</dd> 
<dt><code>SIGINT</code></dt> 
<dd>When an interrupt occurs while an external command is being run it is terminated.</dd> 
<dt><code>SIGWINCH</code></dt> 
<dd>The screen is resized.</dd>
</dl> <h2>FILES</h2>
<p>Upon startup <code>vis</code> will source the first visrc.lua configuration file found from these locations. All actively used paths can be listed at runtime using the <code>:help</code> command.</p>
<ul> <li>$VIS_PATH</li> <li>The location of the <code>vis</code> binary (on systems where /proc/self/exe is available).</li> <li>$XDG_CONFIG_HOME/vis where <code>XDG_CONFIG_HOME</code> refers to $HOME/.config if unset.</li> <li>/etc/vis for a system-wide configuration provided by administrator.</li> <li>/usr/local/share/vis or /usr/share/vis depending on the build configuration. <p>When creating a new visrc.lua be sure to copy the structure from here.</p> </li>
</ul> <h2>EXIT STATUS</h2>
<p>The <code>vis</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Use <code>vis</code> as an interactive filter.</p>

<p><code>$ { echo Pick your number; seq 1 10; } | vis - &gt; choice</code></p>
<p>Use the vis-open(1) based file browser to list all C language source files:</p>

<p><code>:e *.c</code></p>
<p>Spawn background process and pipe range to its standard input:</p>

<p><code>:&gt; { plumber &lt;&amp;3 3&lt;&amp;- &amp; } 3&lt;&amp;0 1&gt;&amp;- 2&gt;&amp;-</code></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sam/">sam</a>(1), <a href="/docs/linux/man/1-vi/">vi</a>(1), vis-clipboard(1), vis-complete(1), vis-digraph(1), vis-menu(1), vis-open(1)</p>
<p><a href="http://doc.cat-v.org/bell_labs/sam_lang_tutorial/sam_tut.pdf">A Tutorial for the Sam Command Language</a> by Rob Pike</p>
<p><a href="http://doc.cat-v.org/plan_9/4th_edition/papers/sam/">The Text Editor sam</a> by Rob Pike</p>
<p><a href="http://man.cat-v.org/plan_9/1/sam">Plan 9 manual page for sam(1)</a></p>
<p><a href="http://doc.cat-v.org/bell_labs/structural_regexps/se.pdf">Structural Regular Expressions</a> by Rob Pike</p>
<p><a href="http://pubs.opengroup.org/onlinepubs/9699919799/utilities/vi.html">vi - screen-oriented (visual) display editor</a> IEEE Std 1003.1 (“POSIX.1”)</p> <h2>STANDARDS</h2>
<p><code>vis</code> does not strive to be IEEE Std 1003.1 (“POSIX.1”) compatible, but shares obvious similarities with the <code>vi</code> utility.</p> <h2>AUTHORS</h2>
<p><code>vis</code> is written by Marc André Tanner ⟨mat at brain-dump.org⟩</p> <h2>BUGS</h2>
<p>On some systems there already exists a <code>vis</code> binary, thus causing a name conflict.</p>
