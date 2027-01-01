---
title: "sam(1)"
name: "sam"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sam/"
description: "sam, B, E, sam.save, samterm, samsave – screen editor with structural regular expressions"
---

<p>sam, B, E, sam.save, samterm, samsave – screen editor with structural regular expressions</p> <h2>SYNOPSIS</h2>
<p>sam [ option ... ] [ files ]</p><p>sam -r machine</p><p>sam.save</p><p>B file[:line] ...</p><p>E file</p><h2>DESCRIPTION</h2>
<p><i>Sam</i> is a multi-file editor. It modifies a local copy of an external file. The copy is here called a <i>file</i>. The files are listed in a menu available through mouse button 3 or the <b>n</b> command. Each file has an associated name, usually the name of the external file from which it was read, and a `modified' bit that indicates whether the editor's file agrees with the external file. The external file is not read into the editor's file until it first becomes the current file—that to which editing commands apply—whereupon its menu entry is printed. The options are</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Autoindent. In this mode, when a newline character is typed in the terminal interface, <i>samterm</i> copies leading white space on the current line to the new line.</dd> 
<dt><b>-d</b></dt> 
<dd>Do not `download' the terminal part of <i>sam</i>. Editing will be done with the command language only, as in <i><a href="/docs/linux/man/1-ed/">ed</a></i>(1).</dd> 
<dt><b>-r</b><i> machine</i></dt> 
<dd>Run the host part remotely on the specified machine, the terminal part locally.</dd> 
<dt><b>-s</b><i> path</i></dt> 
<dd>Start the host part from the specified file on the remote host. Only meaningful with the <b>-r</b> option.</dd> 
<dt><b>-t</b><i> path</i></dt> 
<dd>Start the terminal part from the specified file. Useful for debugging.</dd>
</dl> <h3>Regular expressions</h3>
<p>Regular expressions are as in <i>regexp</i>(7) with the addition of <b>\n</b> to represent newlines. A regular expression may never contain a literal newline character. The empty regular expression stands for the last complete expression encountered. A regular expression in <i>sam</i> matches the longest leftmost substring formally matched by the expression. Searching in the reverse direction is equivalent to searching backwards with the catenation operations reversed in the expression.</p> <h3>Addresses</h3>
<p>An address identifies a substring in a file. In the following, `character <i>n</i>' means the null string after the <i>n</i>-th character in the file, with 1 the first character in the file. `Line <i>n</i>' means the <i>n</i>-th match, starting at the beginning of the file, of the regular expression All files always have a current substring, called dot, that is the default address.</p> <h3>Simple Addresses</h3>
<dl> 
<dt><b>#</b><i>n</i></dt> 
<dd>The empty string after character <i>n</i>; <b>#0</b> is the beginning of the file.</dd> 
<dt><i>n</i></dt> 
<dd>Line <i>n</i>; <b>0</b> is the beginning of the file.</dd> 
<dt><b>/</b><i>regexp</i><b>/</b></dt> 
 
<dt><b>?</b><i>regexp</i><b>?</b></dt> 
<dd>The substring that matches the regular expression, found by looking toward the end (<b>/</b>) or beginning (<b>?</b>) of the file, and if necessary continuing the search from the other end to the starting point of the search. The matched substring may straddle the starting point. When entering a pattern containing a literal question mark for a backward search, the question mark should be specified as a member of a class.</dd> 
<dt><b>0</b></dt> 
<dd>The string before the first full line. This is not necessarily the null string; see <b>+</b> and <b>-</b> below.</dd> 
<dt><b>$</b></dt> 
<dd>The null string at the end of the file.</dd> 
<dt><b>.</b></dt> 
<dd>Dot.</dd> 
<dt><b>'</b></dt> 
<dd>The mark in the file (see the <b>k</b> command below).</dd> 
<dt><b>&quot;</b><i>regexp</i><b>&quot;</b></dt> 
<dd>Preceding a simple address (default <b>.</b>), refers to the address evaluated in the unique file whose menu line matches the regular expression.</dd>
</dl> <h3>Compound Addresses</h3>
<p>In the following, <i>a1</i> and <i>a2</i> are addresses.</p>
<dl> 
<dt><i>a1</i><b>+</b><i>a2</i></dt> 
<dd>The address <i>a2</i> evaluated starting at the end of <i>a1</i>.</dd> 
<dt><i>a1</i><b>-</b><i>a2</i></dt> 
<dd>The address <i>a2</i> evaluated looking in the reverse direction starting at the beginning of <i>a1</i>.</dd> 
<dt><i>a1</i><b>,</b><i>a2</i></dt> 
<dd>The substring from the beginning of <i>a1</i> to the end of <i>a2</i>. If <i>a1</i> is missing, <b>0</b> is substituted. If <i>a2</i> is missing, <b>$</b> is substituted.</dd> 
<dt><i>a1</i><b>;</b><i>a2</i></dt> 
<dd>Like <i>a1</i><b>,</b><i>a2,</i> but with <i>a2</i> evaluated at the end of, and dot set to, <i>a1</i>.</dd>
</dl>
<p>The operators <b>+</b> and <b>-</b> are high precedence, while <b>,</b> and <b>;</b> are low precedence.</p>
<p>In both <b>+</b> and <b>-</b> forms, if <i>a2</i> is a line or character address with a missing number, the number defaults to 1. If <i>a1</i> is missing, is substituted. If both <i>a1</i> and <i>a2</i> are present and distinguishable, <b>+</b> may be elided. <i>a2</i> may be a regular expression; if it is delimited by the effect of the <b>+</b> or <b>-</b> is reversed.</p>
<p>It is an error for a compound address to represent a malformed substring. Some useful idioms: <i>a1</i><b>+-</b> (<i>a1</i><b>-+</b>) selects the line containing the end (beginning) of a1. <b>0/</b><i>regexp</i><b>/</b> locates the first match of the expression in the file. (The form <b>0;//</b> sets dot unnecessarily.) <b>./</b><i>regexp</i><b>///</b> finds the second following occurrence of the expression, and <b>.,/</b><i>regexp</i><b>/</b> extends dot.</p> <h3>Commands</h3>
<p>In the following, text demarcated by slashes represents text delimited by any printable character except alphanumerics. Any number of trailing delimiters may be elided, with multiple elisions then representing null strings, but the first delimiter must always be present. In any delimited text, newline may not appear literally; <b>\n</b> may be typed for newline; and <b>\/</b> quotes the delimiter, here Backslash is otherwise interpreted literally, except in <b>s</b> commands.</p>
<p>Most commands may be prefixed by an address to indicate their range of operation. Those that may not are marked with a below. If a command takes an address and none is supplied, dot is used. The sole exception is the <b>w</b> command, which defaults to <b>0,$</b>. In the description, `range' is used to represent whatever address is supplied. Many commands set the value of dot as a side effect. If so, it is always set to the `result' of the change: the empty string for a deletion, the new text for an insertion, etc. (but see the <b>s</b> and <b>e</b> commands). <br/>
</p> <h3>Text commands</h3>
<dl> 
<dt><b>a/</b><i>text</i><b>/</b></dt> 
 
<dt>or</dt> 
 
<dt><b>a</b></dt> 
 
<dt><i>lines of text</i></dt> 
 
<dt><b>.</b></dt> 
<dd>Insert the text into the file after the range. Set dot.</dd> 
<dt><b>c<b></b></b></dt> 
<dd></dd> 
<dt><b>i<b></b></b></dt> 
<dd>Same as <b>a</b>, but <b>c</b> replaces the text, while <b>i</b> inserts <i>before</i> the range.</dd> 
<dt><b>d</b></dt> 
<dd>Delete the text in the range. Set dot.</dd> 
<dt><b>s/</b><i>regexp</i><b>/</b><i>text</i><b>/</b></dt> 
<dd>Substitute <i>text</i> for the first match to the regular expression in the range. Set dot to the modified range. In <i>text</i> the character <b>&amp;</b> stands for the string that matched the expression. Backslash behaves as usual unless followed by a digit: <b>\</b><i>d</i> stands for the string that matched the subexpression begun by the <i>d</i>-th left parenthesis. If <i>s</i> is followed immediately by a number <i>n</i>, as in <b>s2/x/y/</b>, the <i>n</i>-th match in the range is substituted. If the command is followed by a <b>g</b>, as in <b>s/x/y/g</b>, all matches in the range are substituted.</dd> 
<dt><b>m</b><i> a1</i></dt> 
<dd></dd> 
<dt><b>t</b><i> a1</i></dt> 
<dd>Move (<b>m</b>) or copy (<b>t</b>) the range to after <i>a1</i>. Set dot.</dd>
</dl> <h3>Display commands</h3>
<dl> 
<dt><b>p</b></dt> 
<dd>Print the text in the range. Set dot.</dd> 
<dt><b>=</b></dt> 
<dd>Print the line address and character address of the range.</dd> 
<dt><b>=#</b></dt> 
<dd>Print just the character address of the range.</dd>
</dl> <h3>File commands</h3>
<dl> 
<dt><b>* b</b><i> file-list</i></dt> 
<dd>Set the current file to the first file named in the list that <i>sam</i> also has in its menu. The list may be expressed <b>&lt;</b><i>Plan 9 command</i> in which case the file names are taken as words (in the shell sense) generated by the Plan 9 command.</dd> 
<dt><b>* B</b><i> file-list</i></dt> 
<dd>Same as <b>b</b>, except that file names not in the menu are entered there, and all file names in the list are examined.</dd> 
<dt><b>* n</b></dt> 
<dd>Print a menu of files. The format is:</dd>
</dl> <dl> 
<dt><b>'</b> or blank</dt> 
<dd>indicating the file is modified or clean,</dd> 
<dt><b>-</b> or <b>+</b></dt> 
<dd>indicating the file is unread or has been read (in the terminal, <b>*</b> means more than one window is open),</dd> 
<dt><b>.</b> or blank</dt> 
<dd>indicating the current file,</dd> 
<dt>a blank,</dt> 
 
<dt>and the file name.</dt> 

</dl> <dl> 
<dt><b>* D</b><i> file-list</i></dt> 
<dd>Delete the named files from the menu. If no files are named, the current file is deleted. It is an error to <b>D</b> a modified file, but a subsequent <b>D</b> will delete such a file.</dd>
</dl> <h3>I/O Commands</h3>
<dl> 
<dt><b>* e</b><i> filename</i></dt> 
<dd>Replace the file by the contents of the named external file. Set dot to the beginning of the file.</dd> 
<dt><b>r</b><i> filename</i></dt> 
<dd>Replace the text in the range by the contents of the named external file. Set dot.</dd> 
<dt><b>w</b><i> filename</i></dt> 
<dd>Write the range (default <b>0,$</b>) to the named external file.</dd> 
<dt><b>* f</b><i> filename</i></dt> 
<dd>Set the file name and print the resulting menu entry.</dd>
</dl>
<p>If the file name is absent from any of these, the current file name is used. <b>e</b> always sets the file name; <b>r</b> and <b>w</b> do so if the file has no name.</p>
<dl> 
<dt><b>&lt;</b><i> Plan 9-command</i></dt> 
<dd>Replace the range by the standard output of the Plan 9 command.</dd> 
<dt><b>&gt;</b><i> Plan 9-command</i></dt> 
<dd>Send the range to the standard input of the Plan 9 command.</dd> 
<dt><b>|</b><i> Plan 9-command</i></dt> 
<dd>Send the range to the standard input, and replace it by the standard output, of the Plan 9 command.</dd> 
<dt><b>* !</b><i> Plan 9-command</i></dt> 
<dd>Run the Plan 9 command.</dd> 
<dt><b>* cd</b><i> directory</i></dt> 
<dd>Change working directory. If no directory is specified, <b>$home</b> is used.</dd>
</dl>
<p>In any of <b>&lt;</b>, <b>&gt;</b>, <b>|</b> or <b>!</b>, if the <i>Plan 9 command</i> is omitted the last <i>Plan 9 command</i> (of any type) is substituted. If <i>sam</i> is <i>downloaded</i> (using the mouse and raster display, i.e. not using option <b>-d</b>), <b>!</b> sets standard input to <b>/dev/null</b>, and otherwise unassigned output (<b>stdout</b> for <b>!</b> and <b>&gt;</b>, <b>stderr</b> for all) is placed in <b>/tmp/sam.err</b> and the first few lines are printed.</p> <h3>Loops and Conditionals</h3>
<dl> 
<dt><b>x/</b><i>regexp</i><b>/</b><i> command</i></dt> 
<dd>For each match of the regular expression in the range, run the command with dot set to the match. Set dot to the last match. If the regular expression and its slashes are omitted, is assumed. Null string matches potentially occur before every character of the range and at the end of the range.</dd> 
<dt><b>y/</b><i>regexp</i><b>/</b><i> command</i></dt> 
<dd>Like <b>x</b>, but run the command for each substring that lies before, between, or after the matches that would be generated by <b>x</b>. There is no default regular expression. Null substrings potentially occur before every character in the range.</dd> 
<dt><b>* X/</b><i>regexp</i><b>/</b><i> command</i></dt> 
<dd>For each file whose menu entry matches the regular expression, make that the current file and run the command. If the expression is omitted, the command is run in every file.</dd> 
<dt><b>* Y/</b><i>regexp</i><b>/</b><i> command</i></dt> 
<dd>Same as <b>X</b>, but for files that do not match the regular expression, and the expression is required.</dd> 
<dt><b>g/</b><i>regexp</i><b>/</b><i> command</i></dt> 
<dd></dd> 
<dt><b>v/</b><i>regexp</i><b>/</b><i> command</i></dt> 
<dd>If the range contains (<b>g</b>) or does not contain (<b>v</b>) a match for the expression, set dot to the range and run the command.</dd>
</dl>
<p>These may be nested arbitrarily deeply, but only one instance of either <b>X</b> or <b>Y</b> may appear in a single command. An empty command in an <b>x</b> or <b>y</b> defaults to <b>p</b>; an empty command in <b>X</b> or <b>Y</b> defaults to <b>f</b>. <b>g</b> and <b>v</b> do not have defaults.</p> <h3>Miscellany</h3>
<dl> 
<dt><b>k</b></dt> 
<dd>Set the current file's mark to the range. Does not set dot.</dd> 
<dt><b>* q</b></dt> 
<dd>Quit. It is an error to quit with modified files, but a second <b>q</b> will succeed.</dd> 
<dt><b>* u</b><i> n</i></dt> 
<dd>Undo the last <i>n</i> (default 1) top-level commands that changed the contents or name of the current file, and any other file whose most recent change was simultaneous with the current file's change. Successive <b>u</b>'s move further back in time. The only commands for which u is ineffective are <b>cd</b>, <b>u</b>, <b>q</b>, <b>w</b> and <b>D</b>. If <i>n</i> is negative, <b>u</b> `redoes,' undoing the undo, going forwards in time again.</dd> 
<dt>(empty)</dt> 
<dd>If the range is explicit, set dot to the range. If <i>sam</i> is downloaded, the resulting dot is selected on the screen; otherwise it is printed. If no address is specified (the command is a newline) dot is extended in either direction to line boundaries and printed. If dot is thereby unchanged, it is set to <b>.+1</b> and printed.</dd>
</dl> <h3>Grouping and multiple changes</h3>
<p>Commands may be grouped by enclosing them in braces <b>{}</b>. Commands within the braces must appear on separate lines (no backslashes are required between commands). Semantically, an opening brace is like a command: it takes an (optional) address and sets dot for each sub-command. Commands within the braces are executed sequentially, but changes made by one command are not visible to other commands (see the next paragraph). Braces may be nested arbitrarily.</p>
<p>When a command makes a number of changes to a file, as in <b>x/re/c/text/</b>, the addresses of all changes to the file are computed in the original file. If the changes are in sequence, they are applied to the file. Successive insertions at the same address are catenated into a single insertion composed of the several insertions in the order applied.</p> <h3>The terminal</h3>
<p>What follows refers to behavior of <i>sam</i> when downloaded, that is, when operating as a display editor on a raster display. This is the default behavior; invoking <i>sam</i> with the <b>-d</b> (no download) option provides access to the command language only.</p>
<p>Each file may have zero or more windows open. Each window is equivalent and is updated simultaneously with changes in other windows on the same file. Each window has an independent value of dot, indicated by a highlighted substring on the display. Dot may be in a region not within the window. There is usually a `current window', marked with a dark border, to which typed text and editing commands apply. Text may be typed and edited as in <i>rio</i>(1); also the escape key (ESC) selects (sets dot to) text typed since the last mouse button hit.</p>
<p>The button 3 menu controls window operations. The top of the menu provides the following operators, each of which uses one or more <i>rio</i>-like cursors to prompt for selection of a window or sweeping of a rectangle. `Sweeping' a null rectangle gets a large window, disjoint from the command window or the whole screen, depending on where the null rectangle is.</p>
<dl> 
<dt><b>new</b></dt> 
<dd>Create a new, empty file.</dd> 
<dt><b>zerox</b></dt> 
<dd>Create a copy of an existing window.</dd> 
<dt><b>resize</b></dt> 
<dd>As in <i>rio</i>.</dd> 
<dt><b>close</b></dt> 
<dd>Delete the window. In the last window of a file, <b>close</b> is equivalent to a <b>D</b> for the file.</dd> 
<dt><b>write</b></dt> 
<dd>Equivalent to a <b>w</b> for the file.</dd>
</dl>
<p>Below these operators is a list of available files, starting with <b>~~sam~~</b>, the command window. Selecting a file from the list makes the most recently used window on that file current, unless it is already current, in which case selections cycle through the open windows. If no windows are open on the file, the user is prompted to open one. Files other than <b>~~sam~~</b> are marked with one of the characters <b>-+*</b> according as zero, one, or more windows are open on the file. A further mark appears on the file in the current window and a single quote, <b>'</b>, on a file modified since last write.</p>
<p>The command window, created automatically when <b>sam</b> starts, is an ordinary window except that text typed to it is interpreted as commands for the editor rather than passive text, and text printed by editor commands appears in it. The behavior is like <i>rio</i>, with an `output point' that separates commands being typed from previous output. Commands typed in the command window apply to the current open file—the file in the most recently current window.</p> <h3>Manipulating text</h3>
<p>Button 1 changes selection, much like <i>rio</i>. Pointing to a non-current window with button 1 makes it current; within the current window, button 1 selects text, thus setting dot. Double-clicking selects text to the boundaries of words, lines, quoted strings or bracketed strings, depending on the text at the click.</p>
<p>Button 2 provides a menu of editing commands:</p>
<dl> 
<dt><b>cut</b></dt> 
<dd>Delete dot and save the deleted text in the snarf buffer.</dd> 
<dt><b>paste</b></dt> 
<dd>Replace the text in dot by the contents of the snarf buffer.</dd> 
<dt><b>snarf</b></dt> 
<dd>Save the text in dot in the snarf buffer.</dd> 
<dt><b>plumb</b></dt> 
<dd>Send the text in the selection as a plumb message. If the selection is empty, the white-space-delimited block of text is sent as a plumb message with a <b>click</b> attribute defining where the selection lies (see <i>plumb</i>(7)).</dd> 
<dt><b>look</b></dt> 
<dd>Search forward for the next occurrence of the literal text in dot. If dot is the null string, the text in the snarf buffer is used. The snarf buffer is unaffected.</dd> 
<dt><b>&lt;rio&gt;</b></dt> 
<dd>Exchange snarf buffers with <i>rio</i>.</dd> 
<dt><b>/</b><i>regexp</i></dt> 
<dd>Search forward for the next match of the last regular expression typed in a command. (Not in command window.)</dd> 
<dt><b>send</b></dt> 
<dd>Send the text in dot, or the snarf buffer if dot is the null string, as if it were typed to the command window. Saves the sent text in the snarf buffer. (Command window only.)</dd>
</dl> <h3>External communication</h3>
<p><i>Sam</i> listens to the <b>edit</b> plumb port. If plumbing is not active, on invocation <i>sam</i> creates a named pipe <b>/srv/sam.</b><i>user</i> which acts as an additional source of commands. Characters written to the named pipe are treated as if they had been typed in the command window.</p>
<p><i>B</i> is a shell-level command that causes an instance of <i>sam</i> running on the same terminal to load the named <i>files</i>. <i>B</i> uses either plumbing or the named pipe, whichever service is available. If plumbing is not enabled, the option allows a line number to be specified for the initial position to display in the last named file (plumbing provides a more general mechanism for this ability).</p>
<p><i>E</i> is a shell-level command that can be used as <b>$EDITOR</b> in a Unix environment. It runs <i>B</i> on <i>file</i> and then does not exit until <i>file</i> is changed, which is taken as a signal that <i>file</i> is done being edited.</p> <h3>Abnormal termination</h3>
<p>If <i>sam</i> terminates other than by a <b>q</b> command (by hangup, deleting its window, etc.), modified files are saved in an executable file, <b>$HOME/sam.save</b>. This program, when executed, asks whether to write each file back to a external file. The answer causes writing; anything else skips the file.</p> <h2>FILES</h2>
<dl> 
<dt><b>$HOME/sam.save</b></dt> 
 
<dt><b>$HOME/sam.err</b></dt> 
 
<dt><b>/bin/samsave</b></dt> 
<dd>the program called to unpack <b>$HOME/sam.save</b>.</dd>
</dl> <h2>SOURCE</h2>
<dl> 
<dt><b>/src/cmd/sam</b></dt> 
<dd>source for <i>sam</i> itself</dd> 
<dt><b>/src/cmd/samterm</b></dt> 
<dd>source for the separate terminal part</dd> 
<dt><b>/bin/B</b></dt> 
 
<dt><b>/bin/E</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-ed/">ed</a></i>(1), <i><a href="/docs/linux/man/1-sed/">sed</a></i>(1), <i><a href="/docs/linux/man/1-grep/">grep</a></i>(1), <i>rio</i>(1), <i>regexp</i>(7).</p>
<p>Rob Pike, ``The text editor sam''.</p>
