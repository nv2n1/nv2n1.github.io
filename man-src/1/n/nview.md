---
title: "nview(1)"
name: "nview"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nview/"
description: "ex, vi, view – text editors"
---

<p>ex, vi, view – text editors</p> <h2>SYNOPSIS</h2>
<pre><code>ex [-eRrSsv] [-c cmd] [-t tag] [-w size] [file ...]
vi [-elRrSv] [-c cmd] [-t tag] [-w size] [file ...]
view [-eRrSv] [-c cmd] [-t tag] [-w size] [file ...]</code></pre><h2>LICENSE</h2>
<p>The vi program is freely redistributable. You are welcome to copy, modify and share it with others under the conditions listed in the LICENSE file. If any company (not individual!) finds vi sufficiently useful that you would have purchased it, or if any company wishes to redistribute it, contributions to the authors would be appreciated.</p> <h2>DESCRIPTION</h2>
<p><i>Vi</i> is a screen oriented text editor. <i>Ex</i> is a line‐oriented text editor. <i>Ex</i> and <i>vi</i> are different interfaces to the same program, and it is possible to switch back and forth during an edit session. <i>View</i> is the equivalent of using the <b>-R</b> (read‐only) option of <i>vi</i>.</p>
<p>This manual page is the one provided with the <i>nex/nvi</i> versions of the <i>ex/vi</i> text editors. <i>Nex/nvi</i> are intended as bug‐for‐bug compatible replacements for the original Fourth Berkeley Software Distribution (4BSD) <i>ex</i> and <i>vi</i> programs. For the rest of this manual page, <i>nex/nvi</i> is used only when it's necessary to distinguish it from the historic implementations of <i>ex/vi</i>.</p>
<p>This manual page is intended for users already familiar with <i>ex/vi</i>. Anyone else should almost certainly read a good tutorial on the editor before this manual page. If you're in an unfamiliar environment, and you absolutely have to get work done immediately, read the section after the options description, entitled “Fast Startup”. It's probably enough to get you going.</p>
<p>The following options are available:</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Execute <b>cmd</b> immediately after starting the edit session. Particularly useful for initial positioning in the file, however <b>cmd</b> is not limited to positioning commands. This is the POSIX 1003.2 interface for the historic “+cmd” syntax. <i>Nex/nvi</i> supports both the old and new syntax.</dd> 
<dt><b>-e</b></dt> 
<dd>Start editing in ex mode, as if the command name were <i>ex</i>.</dd> 
<dt><b>-l</b></dt> 
<dd>Start editing with the lisp and showmatch options set.</dd> 
<dt><b>-R</b></dt> 
<dd>Start editing in read‐only mode, as if the command name was <i>view</i>, or the <b>readonly</b> option was set.</dd> 
<dt><b>-r</b></dt> 
<dd>Recover the specified files, or, if no files are specified, list the files that could be recovered. If no recoverable files by the specified name exist, the file is edited as if the <b>-r</b> option had not been specified.</dd> 
<dt><b>-S</b></dt> 
<dd>Run with the <b>secure</b> edit option set, disallowing all access to external programs.</dd> 
<dt><b>-s</b></dt> 
<dd>Enter batch mode; applicable only to <i>ex</i> edit sessions. Batch mode is useful when running <i>ex</i> scripts. Prompts, informative messages and other user oriented message are turned off, and no startup files or environmental variables are read. This is the POSIX 1003.2 interface for the historic “-” argument. <i>Nex/nvi</i> supports both the old and new syntax.</dd> 
<dt><b>-t</b></dt> 
<dd>Start editing at the specified tag. (See <i><a href="/docs/linux/man/1-ctags/">ctags</a></i>(1)).</dd> 
<dt><b>-w</b></dt> 
<dd>Set the initial window size to the specified number of lines.</dd> 
<dt><b>-v</b></dt> 
<dd>Start editing in vi mode, as if the command name was <i>vi</i> or <i>view</i>.</dd>
</dl>
<p>Note that the <b>-F</b> option (which prevented <i>ex/vi</i> from making a full backup of the target file) has been removed and is no longer available.</p>
<p>Command input for <i>ex/vi</i> is read from the standard input. In the <i>vi</i> interface, it is an error if standard input is not a terminal. In the <i>ex</i> interface, if standard input is not a terminal, <i>ex</i> will read commands from it regardless, however, the session will be a batch mode session, exactly as if the <b>-s</b> option had been specified.</p>
<p><i>Ex/vi</i> exits 0 on success, and greater than 0 if an error occurs.</p> <h2>FAST STARTUP</h2>
<p>This section will tell you the minimum amount that you need to do simple editing tasks using <i>vi</i>. If you've never used any screen editor before, you're likely to have problems even with this simple introduction. In that case you should find someone that already knows <i>vi</i> and have them walk you through this section.</p>
<p><i>Vi</i> is a screen editor. This means that it takes up almost the entire screen, displaying part of the file on each screen line, except for the last line of the screen. The last line of the screen is used for you to give commands to <i>vi</i>, and for <i>vi</i> to give information to you.</p>
<p>The other fact that you need to understand is that <i>vi</i> is a modeful editor, i.e. you are either entering text or you are executing commands, and you have to be in the right mode to do one or the other. You will be in command mode when you first start editing a file. There are commands that switch you into input mode. There is only one key that takes you out of input mode, and that is the &lt;escape&gt; key. (Key names are written using less‐than and greater‐than signs, e.g. &lt;escape&gt; means the “escape” key, usually labeled “esc” on your terminal's keyboard.) If you're ever confused as to which mode you're in, keep entering the &lt;escape&gt; key until <i>vi</i> beeps at you. (Generally, <i>vi</i> will beep at you if you try and do something that's not allowed. It will also display error messages.)</p>
<p>To start editing a file, enter the command “vi file_name&lt;carriage‐return&gt;”. The command you should enter as soon as you start editing is “:set verbose showmode&lt;carriage‐return&gt;”. This will make the editor give you verbose error messages and display the current mode at the bottom of the screen.</p>
<p>The commands to move around the file are:</p>
<dl> 
<dt><b>h</b></dt> 
<dd>Move the cursor left one character.</dd> 
<dt><b>j</b></dt> 
<dd>Move the cursor down one line.</dd> 
<dt><b>k</b></dt> 
<dd>Move the cursor up one line.</dd> 
<dt><b>l</b></dt> 
<dd>Move the cursor right one character.</dd> 
<dt><b>&lt;cursor‐arrows&gt;</b></dt> 
<dd>The cursor arrow keys should work, too.</dd> 
<dt><b>/text&lt;carriage‐return&gt;</b></dt> 
<dd>Search for the string “text” in the file, and move the cursor to its first character.</dd>
</dl>
<p>The commands to enter new text are:</p>
<dl> 
<dt><b>a</b></dt> 
<dd>Append new text, <i>after</i> the cursor.</dd> 
<dt><b>i</b></dt> 
<dd>Insert new text, <i>before</i> the cursor.</dd> 
<dt><b>o</b></dt> 
<dd>Open a new line below the line the cursor is on, and start entering text.</dd> 
<dt><b>O</b></dt> 
<dd>Open a new line above the line the cursor is on, and start entering text.</dd> 
<dt><b>&lt;escape&gt;</b></dt> 
<dd>Once you've entered input mode using the one of the <b>a</b>, <b>i</b>, <b>O</b> or <b>o</b> commands, use <b>&lt;escape&gt;</b> to quit entering text and return to command mode.</dd>
</dl>
<p>The commands to copy text are:</p>
<dl> 
<dt><b>yy</b></dt> 
<dd>Copy the line the cursor is on.</dd> 
<dt><b>p</b></dt> 
<dd>Append the copied line after the line the cursor is on.</dd>
</dl>
<p>The commands to delete text are:</p>
<dl> 
<dt><b>dd</b></dt> 
<dd>Delete the line the cursor is on.</dd> 
<dt><b>x</b></dt> 
<dd>Delete the character the cursor is on.</dd>
</dl>
<p>The commands to write the file are:</p>
<dl> 
<dt><b>:w&lt;carriage‐return&gt;</b></dt> 
<dd>Write the file back to the file with the name that you originally used as an argument on the <i>vi</i> command line.</dd> 
<dt><b>:w file_name&lt;carriage‐return&gt;</b></dt> 
<dd>Write the file back to the file with the name “file_name”.</dd>
</dl>
<p>The commands to quit editing and exit the editor are:</p>
<dl> 
<dt><b>:q&lt;carriage‐return&gt;</b></dt> 
<dd>Quit editing and leave vi (if you've modified the file, but not saved your changes, <i>vi</i> will refuse to quit).</dd> 
<dt><b>:q!&lt;carriage‐return&gt;</b></dt> 
<dd>Quit, discarding any modifications that you may have made.</dd>
</dl>
<p>One final caution. Unusual characters can take up more than one column on the screen, and long lines can take up more than a single screen line. The above commands work on “physical” characters and lines, i.e. they affect the entire line no matter how many screen lines it takes up and the entire character no matter how many screen columns it takes up.</p> <h2>VI COMMANDS</h2>
<p>The following section describes the commands available in the command mode of the <i>vi</i> editor. In each entry below, the tag line is a usage synopsis for the command character.</p>
<dl> 
<dt><b>[count] &lt;control‐A&gt;</b></dt> 
<dd>Search forward <i>count</i> times for the current word.</dd> 
<dt><b>[count] &lt;control‐B&gt;</b></dt> 
<dd>Page backwards <i>count</i> screens.</dd> 
<dt><b>[count] &lt;control‐D&gt;</b></dt> 
<dd>Scroll forward <i>count</i> lines.</dd> 
<dt><b>[count] &lt;control‐E&gt;</b></dt> 
<dd>Scroll forward <i>count</i> lines, leaving the current line and column as is, if possible.</dd> 
<dt><b>[count] &lt;control‐F&gt;</b></dt> 
<dd>Page forward <i>count</i> screens.</dd> 
<dt><b>&lt;control‐G&gt;</b></dt> 
<dd>Display the file information.</dd> 
<dt><b>&lt;control‐H&gt;</b></dt> 
 
<dt><b>[count] h</b></dt> 
<dd>Move the cursor back <i>count</i> characters in the current line.</dd> 
<dt><b>[count] &lt;control‐J&gt;</b></dt> 
 
<dt><b>[count] &lt;control‐N&gt;</b></dt> 
 
<dt><b>[count] j</b></dt> 
<dd>Move the cursor down <i>count</i> lines without changing the current column.</dd> 
<dt><b>&lt;control‐L&gt;</b></dt> 
 
<dt><b>&lt;control‐R&gt;</b></dt> 
<dd>Repaint the screen.</dd> 
<dt><b>[count] &lt;control‐M&gt;</b></dt> 
 
<dt><b>[count] +</b></dt> 
<dd>Move the cursor down <i>count</i> lines to the first nonblank character of that line.</dd> 
<dt><b>[count] &lt;control‐P&gt;</b></dt> 
 
<dt><b>[count] k</b></dt> 
<dd>Move the cursor up <i>count</i> lines, without changing the current column.</dd> 
<dt><b>&lt;control‐T&gt;</b></dt> 
<dd>Return to the most recent tag context.</dd> 
<dt><b>&lt;control‐U&gt;</b></dt> 
<dd>Scroll backwards <i>count</i> lines.</dd> 
<dt><b>&lt;control‐W&gt;</b></dt> 
<dd>Switch to the next lower screen in the window, or, to the first screen if there are no lower screens in the window.</dd> 
<dt><b>&lt;control‐Y&gt;</b></dt> 
<dd>Scroll backwards <i>count</i> lines, leaving the current line and column as is, if possible.</dd> 
<dt><b>&lt;control‐Z&gt;</b></dt> 
<dd>Suspend the current editor session.</dd> 
<dt><b>&lt;escape&gt;</b></dt> 
<dd>Execute <i>ex</i> commands or cancel partial commands.</dd> 
<dt><b>&lt;control‐]&gt;</b></dt> 
<dd>Push a tag reference onto the tag stack.</dd> 
<dt><b>&lt;control‐^&gt;</b></dt> 
<dd>Switch to the most recently edited file.</dd> 
<dt><b>[count] &lt;space&gt;</b></dt> 
 
<dt><b>[count] l</b></dt> 
<dd>Move the cursor forward <i>count</i> characters without changing the current line.</dd> 
<dt><b>[count] ! motion shell‐argument(s)</b></dt> 
<dd>Replace text with results from a shell command.</dd> 
<dt><b>[count] # #|+|-</b></dt> 
<dd>Increment or decrement the cursor number.</dd> 
<dt><b>[count] $</b></dt> 
<dd>Move the cursor to the end of a line.</dd> 
<dt><b>%</b></dt> 
<dd>Move to the matching character.</dd> 
<dt><b>&amp;</b></dt> 
<dd>Repeat the previous substitution command on the current line.</dd> 
<dt><b>'&lt;character&gt;</b></dt> 
 
<dt><b>`&lt;character&gt;</b></dt> 
<dd>Return to a context marked by the character <i>&lt;character&gt;</i>.</dd> 
<dt><b>[count] (</b></dt> 
<dd>Back up <i>count</i> sentences.</dd> 
<dt><b>[count] )</b></dt> 
<dd>Move forward <i>count</i> sentences.</dd> 
<dt><b>[count] ,</b></dt> 
<dd>Reverse find character <i>count</i> times.</dd> 
<dt><b>[count] -</b></dt> 
<dd>Move to first nonblank of the previous line, <i>count</i> times.</dd> 
<dt><b>[count] .</b></dt> 
<dd>Repeat the last <i>vi</i> command that modified text.</dd> 
<dt><b>/RE&lt;carriage‐return&gt;</b></dt> 
 
<dt><b>/RE/ [offset]&lt;carriage‐return&gt;</b></dt> 
 
<dt><b>?RE&lt;carriage‐return&gt;</b></dt> 
 
<dt><b>?RE? [offset]&lt;carriage‐return&gt;</b></dt> 
 
<dt><b>N</b></dt> 
 
<dt><b>n</b></dt> 
<dd>Search forward or backward for a regular expression.</dd> 
<dt><b>0</b></dt> 
<dd>Move to the first character in the current line.</dd> 
<dt><b>:</b></dt> 
<dd>Execute an ex command.</dd> 
<dt><b>[count] ;</b></dt> 
<dd>Repeat the last character find <i>count</i> times.</dd> 
<dt><b>[count] &lt; motion</b></dt> 
 
<dt><b>[count] &gt; motion</b></dt> 
<dd>Shift lines left or right.</dd> 
<dt><b>@ buffer</b></dt> 
<dd>Execute a named buffer.</dd> 
<dt><b>[count] A</b></dt> 
<dd>Enter input mode, appending the text after the end of the line.</dd> 
<dt><b>[count] B</b></dt> 
<dd>Move backwards <i>count</i> bigwords.</dd> 
<dt><b>[buffer] [count] C</b></dt> 
<dd>Change text from the current position to the end‐of‐line.</dd> 
<dt><b>[buffer] D</b></dt> 
<dd>Delete text from the current position to the end‐of‐line.</dd> 
<dt><b>[count] E</b></dt> 
<dd>Move forward <i>count</i> end‐of‐bigwords.</dd> 
<dt><b>[count] F &lt;character&gt;</b></dt> 
<dd>Search <i>count</i> times backward through the current line for <i>&lt;character&gt;</i>.</dd> 
<dt><b>[count] G</b></dt> 
<dd>Move to line <i>count</i>, or the last line of the file if <i>count</i> not specified.</dd> 
<dt><b>[count] H</b></dt> 
<dd>Move to the screen line <i>count - 1</i> lines below the top of the screen.</dd> 
<dt><b>[count] I</b></dt> 
<dd>Enter input mode, inserting the text at the beginning of the line.</dd> 
<dt><b>[count] J</b></dt> 
<dd>Join lines.</dd> 
<dt><b>[count] L</b></dt> 
<dd>Move to the screen line <i>count - 1</i> lines above the bottom of the screen.</dd> 
<dt><b> M</b></dt> 
<dd>Move to the screen line in the middle of the screen.</dd> 
<dt><b>[count] O</b></dt> 
<dd>Enter input mode, appending text in a new line above the current line.</dd> 
<dt><b>[buffer] P</b></dt> 
<dd>Insert text from a buffer.</dd> 
<dt><b>Q</b></dt> 
<dd>Exit <i>vi</i> (or visual) mode and switch to <i>ex</i> mode.</dd> 
<dt><b>[count] R</b></dt> 
<dd>Enter input mode, replacing the characters in the current line.</dd> 
<dt><b>[buffer] [count] S</b></dt> 
<dd>Substitute <i>count</i> lines.</dd> 
<dt><b>[count] T &lt;character&gt;</b></dt> 
<dd>Search backwards, <i>count</i> times, through the current line for the character <i>after</i> the specified <i>&lt;character&gt;</i>.</dd> 
<dt><b>U</b></dt> 
<dd>Restore the current line to its state before the cursor last moved to it.</dd> 
<dt><b>[count] W</b></dt> 
<dd>Move forward <i>count</i> bigwords.</dd> 
<dt><b>[buffer] [count] X</b></dt> 
<dd>Delete <i>count</i> characters before the cursor.</dd> 
<dt><b>[buffer] [count] Y</b></dt> 
<dd>Copy (or “yank”) <i>count</i> lines into the specified buffer.</dd> 
<dt><b>ZZ</b></dt> 
<dd>Write the file and exit <i>vi</i>.</dd> 
<dt><b>[count] [[</b></dt> 
<dd>Back up <i>count</i> section boundaries.</dd> 
<dt><b>[count] ]]</b></dt> 
<dd>Move forward <i>count</i> section boundaries.</dd> 
<dt><b>^</b></dt> 
<dd>Move to first nonblank character on the current line.</dd> 
<dt><b>[count] _</b></dt> 
<dd>Move down <i>count - 1</i> lines, to the first nonblank character.</dd> 
<dt><b>[count] a</b></dt> 
<dd>Enter input mode, appending the text after the cursor.</dd> 
<dt><b>[count] b</b></dt> 
<dd>Move backwards <i>count</i> words.</dd> 
<dt><b>[buffer] [count] c motion</b></dt> 
<dd>Change a region of text.</dd> 
<dt><b>[buffer] [count] d motion</b></dt> 
<dd>Delete a region of text.</dd> 
<dt><b>[count] e</b></dt> 
<dd>Move forward <i>count</i> end‐of‐words.</dd> 
<dt><b>[count] f&lt;character&gt;</b></dt> 
<dd>Search forward, <i>count</i> times, through the rest of the current line for <i>&lt;character&gt;</i>.</dd> 
<dt><b>[count] i</b></dt> 
<dd>Enter input mode, inserting the text before the cursor.</dd> 
<dt><b>m &lt;character&gt;</b></dt> 
<dd>Save the current context (line and column) as <i>&lt;character&gt;</i>.</dd> 
<dt><b>[count] o</b></dt> 
<dd>Enter input mode, appending text in a new line under the current line.</dd> 
<dt><b>[buffer] p</b></dt> 
<dd>Append text from a buffer.</dd> 
<dt><b>[count] r &lt;character&gt;</b></dt> 
<dd>Replace <i>count</i> characters.</dd> 
<dt><b>[buffer] [count] s</b></dt> 
<dd>Substitute <i>count</i> characters in the current line starting with the current character.</dd> 
<dt><b>[count] t &lt;character&gt;</b></dt> 
<dd>Search forward, <i>count</i> times, through the current line for the character immediately <i>before</i> <i>&lt;character&gt;</i>.</dd> 
<dt><b>u</b></dt> 
<dd>Undo the last change made to the file.</dd> 
<dt><b>[count] w</b></dt> 
<dd>Move forward <i>count</i> words.</dd> 
<dt><b>[buffer] [count] x</b></dt> 
<dd>Delete <i>count</i> characters.</dd> 
<dt><b>[buffer] [count] y motion</b></dt> 
<dd>Copy (or “yank”) a text region specified by the <i>count</i> and motion into a buffer.</dd> 
<dt><b>[count1] z [count2] -|.|+|^|&lt;carriage‐return&gt;</b></dt> 
<dd>Redraw, optionally repositioning and resizing the screen.</dd> 
<dt><b>[count] {</b></dt> 
<dd>Move backward <i>count</i> paragraphs.</dd> 
<dt><b>[count] |</b></dt> 
<dd>Move to a specific <i>column</i> position on the current line.</dd> 
<dt><b>[count] }</b></dt> 
<dd>Move forward <i>count</i> paragraphs.</dd> 
<dt><b>[count] ~</b></dt> 
<dd>Reverse the case of the next <i>count</i> character(s), if the <b>tildeop</b> option is <i>unset</i>.</dd> 
<dt><b>[count] ~ motion</b></dt> 
<dd>Reverse the case of the characters in a text region specified by the <i>count</i> and <i>motion</i>, if the <b>tildeop</b> option is <i>set</i>.</dd> 
<dt><b>&lt;interrupt&gt;</b></dt> 
<dd>Interrupt the current operation.</dd>
</dl> <h2>VI TEXT INPUT COMMANDS</h2>
<p>The following section describes the commands available in the text input mode of the <i>vi</i> editor.</p>
<dl> 
<dt><b>&lt;nul&gt;</b></dt> 
<dd>Replay the previous input.</dd> 
<dt><b>&lt;control‐D&gt;</b></dt> 
<dd>Erase to the previous <b>shiftwidth</b> column boundary.</dd> 
<dt><b>^&lt;control‐D&gt;</b></dt> 
<dd>Erase all of the autoindent characters, and reset the autoindent level.</dd> 
<dt><b>0&lt;control‐D&gt;</b></dt> 
<dd>Erase all of the autoindent characters.</dd> 
<dt><b>&lt;control‐T&gt;</b></dt> 
<dd>Insert sufficient <i>&lt;tab&gt;</i> and <i>&lt;space&gt;</i> characters to move forward to the next <b>shiftwidth</b> column boundary.</dd> 
<dt><b>&lt;erase&gt;</b></dt> 
 
<dt><b>&lt;control‐H&gt;</b></dt> 
<dd>Erase the last character.</dd> 
<dt><b>&lt;literal next&gt;</b></dt> 
<dd>Quote the next character.</dd> 
<dt><b>&lt;escape&gt;</b></dt> 
<dd>Resolve all text input into the file, and return to command mode.</dd> 
<dt><b>&lt;line erase&gt;</b></dt> 
<dd>Erase the current line.</dd> 
<dt><b>&lt;control‐W&gt;</b></dt> 
 
<dt><b>&lt;word erase&gt;</b></dt> 
<dd>Erase the last word. The definition of word is dependent on the <b>altwerase</b> and <b>ttywerase</b> options.</dd> 
<dt><b>&lt;control‐X&gt;[0-9A-Fa-f]+</b></dt> 
<dd>Insert a character with the specified hexadecimal value into the text.</dd> 
<dt><b>&lt;interrupt&gt;</b></dt> 
<dd>Interrupt text input mode, returning to command mode.</dd>
</dl> <h2>EX COMMANDS</h2>
<p>The following section describes the commands available in the <i>ex</i> editor. In each entry below, the tag line is a usage synopsis for the command.</p>
<dl> 
<dt><b>&lt;end‐of‐file&gt;</b></dt> 
<dd>Scroll the screen.</dd> 
<dt><b>! argument(s)</b></dt> 
 
<dt><b>[range]! argument(s)</b></dt> 
<dd>Execute a shell command, or filter lines through a shell command.</dd> 
<dt><b>&quot;</b></dt> 
<dd>A comment.</dd> 
<dt><b>[range] nu[mber] [count] [flags]</b></dt> 
 
<dt><b>[range] # [count] [flags]</b></dt> 
<dd>Display the selected lines, each preceded with its line number.</dd> 
<dt><b>@ buffer</b></dt> 
 
<dt><b>* buffer</b></dt> 
<dd>Execute a buffer.</dd> 
<dt><b>[line] a[ppend][!]</b></dt> 
<dd>The input text is appended after the specified line.</dd> 
<dt><b>[range] c[hange][!] [count]</b></dt> 
<dd>The input text replaces the specified range.</dd> 
<dt><b>cs[cope] add | find | help | kill | reset</b></dt> 
<dd>Execute a Cscope command.</dd> 
<dt><b>[range] d[elete] [buffer] [count] [flags]</b></dt> 
<dd>Delete the lines from the file.</dd> 
<dt><b>di[splay] b[uffers] | c[onnections] | s[creens] | t[ags]</b></dt> 
<dd>Display buffers, Cscope connections, screens or tags.</dd> 
<dt><b>[Ee][dit][!] [+cmd] [file]</b></dt> 
 
<dt><b>[Ee]x[!] [+cmd] [file]</b></dt> 
<dd>Edit a different file.</dd> 
<dt><b>exu[sage] [command]</b></dt> 
<dd>Display usage for an <i>ex</i> command.</dd> 
<dt><b>f[ile] [file]</b></dt> 
<dd>Display and optionally change the file name.</dd> 
<dt><b>[Ff]g [name]</b></dt> 
<dd><i>Vi</i> mode only. Foreground the specified screen.</dd> 
<dt><b>[range] g[lobal] /pattern/ [commands]</b></dt> 
 
<dt><b>[range] v /pattern/ [commands]</b></dt> 
<dd>Apply commands to lines matching (or not matching) a pattern.</dd> 
<dt><b>he[lp]</b></dt> 
<dd>Display a help message.</dd> 
<dt><b>[line] i[nsert][!]</b></dt> 
<dd>The input text is inserted before the specified line.</dd> 
<dt><b>[range] j[oin][!] [count] [flags]</b></dt> 
<dd>Join lines of text together.</dd> 
<dt><b>[range] l[ist] [count] [flags]</b></dt> 
<dd>Display the lines unambiguously.</dd> 
<dt><b>map[!] [lhs rhs]</b></dt> 
<dd>Define or display maps (for <i>vi</i> only).</dd> 
<dt><b>[line] ma[rk] &lt;character&gt;</b></dt> 
 
<dt><b>[line] k &lt;character&gt;</b></dt> 
<dd>Mark the line with the mark <i>&lt;character&gt;</i>.</dd> 
<dt><b>[range] m[ove] line</b></dt> 
<dd>Move the specified lines after the target line.</dd> 
<dt><b>mk[exrc][!] file</b></dt> 
<dd>Write the abbreviations, editor options and maps to the specified file.</dd> 
<dt><b>[Nn][ext][!] [file ...]</b></dt> 
<dd>Edit the next file from the argument list.</dd> 
<dt><b>[line] o[pen] /pattern/ [flags]</b></dt> 
<dd>Enter open mode.</dd> 
<dt><b>pre[serve]</b></dt> 
<dd>Save the file in a form that can later be recovered using the <i>ex</i> <b>-r</b> option.</dd> 
<dt><b>[Pp]rev[ious][!]</b></dt> 
<dd>Edit the previous file from the argument list.</dd> 
<dt><b>[range] p[rint] [count] [flags]</b></dt> 
<dd>Display the specified lines.</dd> 
<dt><b>[line] pu[t] [buffer]</b></dt> 
<dd>Append buffer contents to the current line.</dd> 
<dt><b>q[uit][!]</b></dt> 
<dd>End the editing session.</dd> 
<dt><b>[line] r[ead][!] [file]</b></dt> 
<dd>Read a file.</dd> 
<dt><b>rec[over] file</b></dt> 
<dd>Recover <i>file</i> if it was previously saved.</dd> 
<dt><b>res[ize] [+|-]size</b></dt> 
<dd><i>Vi</i> mode only. Grow or shrink the current screen.</dd> 
<dt><b>rew[ind][!]</b></dt> 
<dd>Rewind the argument list.</dd> 
<dt><b>se[t] [option[=[value]] ...] [nooption ...] [option? ...] [all]</b></dt> 
<dd>Display or set editor options.</dd> 
<dt><b>sh[ell]</b></dt> 
<dd>Run a shell program.</dd> 
<dt><b>so[urce] file</b></dt> 
<dd>Read and execute <i>ex</i> commands from a file.</dd> 
<dt><b>[range] s[ubstitute] [/pattern/replace/] [options] [count] [flags]</b></dt> 
 
<dt><b>[range] &amp; [options] [count] [flags]</b></dt> 
 
<dt><b>[range] ~ [options] [count] [flags]</b></dt> 
<dd>Make substitutions.</dd> 
<dt><b>su[spend][!]</b></dt> 
 
<dt><b>st[op][!]</b></dt> 
 
<dt><b>&lt;suspend&gt;</b></dt> 
<dd>Suspend the edit session.</dd> 
<dt><b>[Tt]a[g][!] tagstring</b></dt> 
<dd>Edit the file containing the specified tag.</dd> 
<dt><b>tagn[ext][!]</b></dt> 
<dd>Edit the file containing the next context for the current tag.</dd> 
<dt><b>tagp[op][!] [file | number]</b></dt> 
<dd>Pop to the specified tag in the tags stack.</dd> 
<dt><b>tagp[rev][!]</b></dt> 
<dd>Edit the file containing the previous context for the current tag.</dd> 
<dt><b>unm[ap][!] lhs</b></dt> 
<dd>Unmap a mapped string.</dd> 
<dt><b>ve[rsion]</b></dt> 
<dd>Display the version of the <i>ex/vi</i> editor.</dd> 
<dt><b>[line] vi[sual] [type] [count] [flags]</b></dt> 
<dd><i>Ex</i> mode only. Enter <i>vi</i>.</dd> 
<dt><b>[Vi]i[sual][!] [+cmd] [file]</b></dt> 
<dd><i>Vi</i> mode only. Edit a new file.</dd> 
<dt><b>viu[sage] [command]</b></dt> 
<dd>Display usage for a <i>vi</i> command.</dd> 
<dt><b>[range] w[rite][!] [&gt;&gt;] [file]</b></dt> 
 
<dt><b>[range] w[rite] [!] [file]</b></dt> 
 
<dt><b>[range] wn[!] [&gt;&gt;] [file]</b></dt> 
 
<dt><b>[range] wq[!] [&gt;&gt;] [file]</b></dt> 
<dd>Write the file.</dd> 
<dt><b>[range] x[it][!] [file]</b></dt> 
<dd>Write the file if it has been modified.</dd> 
<dt><b>[range] ya[nk] [buffer] [count]</b></dt> 
<dd>Copy the specified lines to a buffer.</dd> 
<dt><b>[line] z [type] [count] [flags]</b></dt> 
<dd>Adjust the window.</dd>
</dl> <h2>SET OPTIONS</h2>
<p>There are a large number of options that may be set (or unset) to change the editor's behavior. This section describes the options, their abbreviations and their default values.</p>
<p>In each entry below, the first part of the tag line is the full name of the option, followed by any equivalent abbreviations. The part in square brackets is the default value of the option. Most of the options are boolean, i.e. they are either on or off, and do not have an associated value.</p>
<p>Options apply to both <i>ex</i> and <i>vi</i> modes, unless otherwise specified. Multiple options can be given in one set or unset, separated by spaces or tabs. Spaces and tabs can be included in string options (eg. tags or filec) by preceding each with a backslash. There's no way to get backslash itself into an option.</p>
<dl> 
<dt><b>altwerase [off]</b></dt> 
<dd><i>Vi</i> only. Select an alternate word erase algorithm.</dd> 
<dt><b>autoindent, ai [off]</b></dt> 
<dd>Automatically indent new lines.</dd> 
<dt><b>autoprint, ap [off]</b></dt> 
<dd><i>Ex</i> only. Display the current line automatically.</dd> 
<dt><b>autowrite, aw [off]</b></dt> 
<dd>Write modified files automatically when changing files.</dd> 
<dt><b>backup [&quot;&quot;]</b></dt> 
<dd>Backup files before they are overwritten.</dd> 
<dt><b>beautify, bf [off]</b></dt> 
<dd>Discard control characters.</dd> 
<dt><b>cdpath [environment variable CDPATH, or current directory]</b></dt> 
<dd>The directory paths used as path prefixes for the <b>cd</b> command.</dd> 
<dt><b>cedit [no default]</b></dt> 
<dd>Set the character to edit the colon command‐line history.</dd> 
<dt><b>columns, co [80]</b></dt> 
<dd>Set the number of columns in the screen.</dd> 
<dt><b>comment [off]</b></dt> 
<dd><i>Vi</i> only. Skip leading comments in shell, C and C++ language files.</dd> 
<dt><b>directory, dir [environment variable TMPDIR, or /tmp]</b></dt> 
<dd>The directory where temporary files are created.</dd> 
<dt><b>edcompatible, ed [off]</b></dt> 
<dd>Remember the values of the “c” and “g” suffices to the <b>substitute</b> commands, instead of initializing them as unset for each new command.</dd> 
<dt><b>errorbells, eb [off]</b></dt> 
<dd><i>Ex</i> only. Announce error messages with a bell.</dd> 
<dt><b>exrc, ex [off]</b></dt> 
<dd>Read the startup files in the local directory.</dd> 
<dt><b>extended [off]</b></dt> 
<dd>Regular expressions are extended (i.e. <i><a href="/docs/linux/man/1-egrep/">egrep</a></i>(1)-style) expressions.</dd> 
<dt><b>filec [no default]</b></dt> 
<dd>Set the character to perform file path completion on the colon command line.</dd> 
<dt><b>flash [on]</b></dt> 
<dd>Flash the screen instead of beeping the keyboard on error.</dd> 
<dt><b>hardtabs, ht [8]</b></dt> 
<dd>Set the spacing between hardware tab settings.</dd> 
<dt><b>iclower [off]</b></dt> 
<dd>Makes all Regular Expressions case‐insensitive, as long as an upper‐case letter does not appear in the search string.</dd> 
<dt><b>ignorecase, ic [off]</b></dt> 
<dd>Ignore case differences in regular expressions.</dd> 
<dt><b>keytime [6]</b></dt> 
<dd>The 10th's of a second <i>ex/vi</i> waits for a subsequent key to complete a key mapping.</dd> 
<dt><b>leftright [off]</b></dt> 
<dd><i>Vi</i> only. Do left‐right scrolling.</dd> 
<dt><b>lines, li [24]</b></dt> 
<dd><i>Vi</i> only. Set the number of lines in the screen.</dd> 
<dt><b>lisp [off]</b></dt> 
<dd><i>Vi</i> only. Modify various search commands and options to work with Lisp. <i>This option is not yet implemented.</i></dd> 
<dt><b>list [off]</b></dt> 
<dd>Display lines in an unambiguous fashion.</dd> 
<dt><b>lock [on]</b></dt> 
<dd>Attempt to get an exclusive lock on any file being edited, read or written.</dd> 
<dt><b>magic [on]</b></dt> 
<dd>Treat certain characters specially in regular expressions.</dd> 
<dt><b>matchtime [7]</b></dt> 
<dd><i>Vi</i> only. The 10th's of a second <i>ex/vi</i> pauses on the matching character when the <b>showmatch</b> option is set.</dd> 
<dt><b>mesg [on]</b></dt> 
<dd>Permit messages from other users.</dd> 
<dt><b>modelines, modeline [off]</b></dt> 
<dd>Read the first and last few lines of each file for <i>ex</i> commands. <i>This option will never be implemented.</i></dd> 
<dt><b>noprint [&quot;&quot;]</b></dt> 
<dd>Characters that are never handled as printable characters.</dd> 
<dt><b>number, nu [off]</b></dt> 
<dd>Precede each line displayed with its current line number.</dd> 
<dt><b>octal [off]</b></dt> 
<dd>Display unknown characters as octal numbers, instead of the default hexadecimal.</dd> 
<dt><b>open [on]</b></dt> 
<dd><i>Ex</i> only. If this option is not set, the <b>open</b> and <b>visual</b> commands are disallowed.</dd> 
<dt><b>optimize, opt [on]</b></dt> 
<dd><i>Vi</i> only. Optimize text throughput to dumb terminals. <i>This option is not yet implemented.</i></dd> 
<dt><b>paragraphs, para [IPLPPPQPP LIpplpipbp]</b></dt> 
<dd><i>Vi</i> only. Define additional paragraph boundaries for the <b>{</b> and <b>}</b> commands.</dd> 
<dt><b>path []</b></dt> 
<dd>Define additional directories to search for files being edited.</dd> 
<dt><b>print [&quot;&quot;]</b></dt> 
<dd>Characters that are always handled as printable characters.</dd> 
<dt><b>prompt [on]</b></dt> 
<dd><i>Ex</i> only. Display a command prompt.</dd> 
<dt><b>readonly, ro [off]</b></dt> 
<dd>Mark the file and session as read‐only.</dd> 
<dt><b>recdir [/var/tmp/vi.recover]</b></dt> 
<dd>The directory where recovery files are stored.</dd> 
<dt><b>redraw, re [off]</b></dt> 
<dd><i>Vi</i> only. Simulate an intelligent terminal on a dumb one. <i>This option is not yet implemented.</i></dd> 
<dt><b>remap [on]</b></dt> 
<dd>Remap keys until resolved.</dd> 
<dt><b>report [5]</b></dt> 
<dd>Set the number of lines about which the editor reports changes or yanks.</dd> 
<dt><b>ruler [off]</b></dt> 
<dd><i>Vi</i> only. Display a row/column ruler on the colon command line.</dd> 
<dt><b>scroll, scr [window / 2]</b></dt> 
<dd>Set the number of lines scrolled.</dd> 
<dt><b>searchincr [off]</b></dt> 
<dd>Makes the <b>/</b> and <b>?</b> commands incremental.</dd> 
<dt><b>sections, sect [NHSHH HUnhsh]</b></dt> 
<dd><i>Vi</i> only. Define additional section boundaries for the <b>[[</b> and <b>]]</b> commands.</dd> 
<dt><b>secure [off]</b></dt> 
<dd>Turns off all access to external programs.</dd> 
<dt><b>shell, sh [environment variable SHELL, or /bin/sh]</b></dt> 
<dd>Select the shell used by the editor.</dd> 
<dt><b>shellmeta [~{[*?$`'&quot;\]</b></dt> 
<dd>Set the meta characters checked to determine if file name expansion is necessary.</dd> 
<dt><b>shiftwidth, sw [8]</b></dt> 
<dd>Set the autoindent and shift command indentation width.</dd> 
<dt><b>showmatch, sm [off]</b></dt> 
<dd><i>Vi</i> only. Note matching “{” and “(” for “}” and “)” characters.</dd> 
<dt><b>showmode, smd [off]</b></dt> 
<dd><i>Vi</i> only. Display the current editor mode and a “modified” flag.</dd> 
<dt><b>sidescroll [16]</b></dt> 
<dd><i>Vi</i> only. Set the amount a left‐right scroll will shift.</dd> 
<dt><b>slowopen, slow [off]</b></dt> 
<dd>Delay display updating during text input. <i>This option is not yet implemented.</i></dd> 
<dt><b>sourceany [off]</b></dt> 
<dd>Read startup files not owned by the current user. <i>This option will never be implemented.</i></dd> 
<dt><b>tabstop, ts [8]</b></dt> 
<dd>This option sets tab widths for the editor display.</dd> 
<dt><b>taglength, tl [0]</b></dt> 
<dd>Set the number of significant characters in tag names.</dd> 
<dt><b>tags, tag [tags /var/db/libc.tags /sys/kern/tags]</b></dt> 
<dd>Set the list of tags files.</dd> 
<dt><b>term, ttytype, tty [environment variable TERM]</b></dt> 
<dd>Set the terminal type.</dd> 
<dt><b>terse [off]</b></dt> 
<dd>This option has historically made editor messages less verbose. It has no effect in this implementation.</dd> 
<dt><b>tildeop [off]</b></dt> 
<dd>Modify the <b>~</b> command to take an associated motion.</dd> 
<dt><b>timeout, to [on]</b></dt> 
<dd>Time out on keys which may be mapped.</dd> 
<dt><b>ttywerase [off]</b></dt> 
<dd><i>Vi</i> only. Select an alternate erase algorithm.</dd> 
<dt><b>verbose [off]</b></dt> 
<dd><i>Vi</i> only. Display an error message for every error.</dd> 
<dt><b>w300 [no default]</b></dt> 
<dd><i>Vi</i> only. Set the window size if the baud rate is less than 1200 baud.</dd> 
<dt><b>w1200 [no default]</b></dt> 
<dd><i>Vi</i> only. Set the window size if the baud rate is equal to 1200 baud.</dd> 
<dt><b>w9600 [no default]</b></dt> 
<dd><i>Vi</i> only. Set the window size if the baud rate is greater than 1200 baud.</dd> 
<dt><b>warn [on]</b></dt> 
<dd><i>Ex</i> only. This option causes a warning message to the terminal if the file has been modified, since it was last written, before a <b>!</b> command.</dd> 
<dt><b>window, w, wi [environment variable LINES]</b></dt> 
<dd>Set the window size for the screen.</dd> 
<dt><b>windowname [off]</b></dt> 
<dd>Change the icon/window name to the current file name even if it can't be restored on editor exit.</dd> 
<dt><b>wraplen, wl [0]</b></dt> 
<dd><i>Vi</i> only. Break lines automatically, the specified number of columns from the left‐hand margin. If both the <b>wraplen</b> and <b>wrapmargin</b> edit options are set, the <b>wrapmargin</b> value is used.</dd> 
<dt><b>wrapmargin, wm [0]</b></dt> 
<dd><i>Vi</i> only. Break lines automatically, the specified number of columns from the right‐hand margin. If both the <b>wraplen</b> and <b>wrapmargin</b> edit options are set, the <b>wrapmargin</b> value is used.</dd> 
<dt><b>wrapscan, ws [on]</b></dt> 
<dd>Set searches to wrap around the end or beginning of the file.</dd> 
<dt><b>writeany, wa [off]</b></dt> 
<dd>Turn off file‐overwriting checks.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><i>COLUMNS</i></dt> 
<dd>The number of columns on the screen. This value overrides any system or terminal specific values. If the <i>COLUMNS</i> environmental variable is not set when <i>ex/vi</i> runs, or the <b>columns</b> option is explicitly reset by the user, <i>ex/vi</i> enters the value into the environment.</dd> 
<dt><i>EXINIT</i></dt> 
<dd>A list of <i>ex</i> startup commands, read if the variable <i>NEXINIT</i> is not set.</dd> 
<dt><i>HOME</i></dt> 
<dd>The user's home directory, used as the initial directory path for the startup “$<i>HOME</i>/.nexrc” and “$<i>HOME</i>/.exrc” files. This value is also used as the default directory for the <i>vi</i> <b>cd</b> command.</dd> 
<dt><i>LINES</i></dt> 
<dd>The number of rows on the screen. This value overrides any system or terminal specific values. If the <i>LINES</i> environmental variable is not set when <i>ex/vi</i> runs, or the <b>lines</b> option is explicitly reset by the user, <i>ex/vi</i> enters the value into the environment.</dd> 
<dt><i>NEXINIT</i></dt> 
<dd>A list of <i>ex</i> startup commands.</dd> 
<dt><i>SHELL</i></dt> 
<dd>The user's shell of choice (see also the <b>shell</b> option).</dd> 
<dt><i>TERM</i></dt> 
<dd>The user's terminal type. The default is the type “unknown”. If the <i>TERM</i> environmental variable is not set when <i>ex/vi</i> runs, or the <b>term</b> option is explicitly reset by the user, <i>ex/vi</i> enters the value into the environment.</dd> 
<dt><i>TMPDIR</i></dt> 
<dd>The location used to stored temporary files (see also the <b>directory</b> edit option).</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<dl> 
<dt>SIGALRM</dt> 
<dd><i>Vi/ex</i> uses this signal for periodic backups of file modifications and to display “busy” messages when operations are likely to take a long time.</dd> 
<dt>SIGHUP</dt> 
 
<dt>SIGTERM</dt> 
<dd>If the current buffer has changed since it was last written in its entirety, the editor attempts to save the modified file so it can be later recovered. See the <i>vi/ex</i> Reference manual section entitled “Recovery” for more information.</dd> 
<dt>SIGINT</dt> 
<dd>When an interrupt occurs, the current operation is halted, and the editor returns to the command level. If interrupted during text input, the text already input is resolved into the file as if the text input had been normally terminated.</dd> 
<dt>SIGWINCH</dt> 
<dd>The screen is resized. See the <i>vi/ex</i> Reference manual section entitled “Sizing the Screen” for more information.</dd> 
<dt>SIGCONT</dt> 
 
<dt>SIGQUIT</dt> 
 
<dt>SIGTSTP</dt> 
<dd><i>Vi/ex</i> ignores these signals.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/bin/sh</dt> 
<dd>The default user shell.</dd> 
<dt>/etc/vi.exrc</dt> 
<dd>System‐wide vi startup file.</dd> 
<dt>/tmp</dt> 
<dd>Temporary file directory.</dd> 
<dt>/var/tmp/vi.recover</dt> 
<dd>The default recovery file directory.</dd> 
<dt>$HOME/.nexrc</dt> 
<dd>1st choice for user's home directory startup file.</dd> 
<dt>$HOME/.exrc</dt> 
<dd>2nd choice for user's home directory startup file.</dd> 
<dt>.nexrc</dt> 
<dd>1st choice for local directory startup file.</dd> 
<dt>.exrc</dt> 
<dd>2nd choice for local directory startup file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-ctags/">ctags</a></i>(1), <i><a href="/docs/linux/man/1-more/">more</a></i>(1), <i><a href="/docs/linux/man/3-curses/">curses</a></i>(3), <i><a href="/docs/linux/man/3-dbopen/">dbopen</a></i>(3)</p>
<p>The “Vi Quick Reference” card.</p>
<p>“An Introduction to Display Editing with Vi”, found in the “UNIX User's Manual Supplementary Documents” section of both the 4.3BSD and 4.4BSD manual sets. This document is the closest thing available to an introduction to the <i>vi</i> screen editor.</p>
<p>“Ex Reference Manual (Version 3.7)”, found in the “UNIX User's Manual Supplementary Documents” section of both the 4.3BSD and 4.4BSD manual sets. This document is the final reference for the <i>ex</i> editor, as distributed in most historic 4BSD and System V systems.</p>
<p>“Edit: A tutorial”, found in the “UNIX User's Manual Supplementary Documents” section of the 4.3BSD manual set. This document is an introduction to a simple version of the <i>ex</i> screen editor.</p>
<p>“Ex/Vi Reference Manual”, found in the “UNIX User's Manual Supplementary Documents” section of the 4.4BSD manual set. This document is the final reference for the <i>nex/nvi</i> text editors, as distributed in 4.4BSD and 4.4BSD‐Lite.</p>
<p><i>Roff</i> source for all of these documents is distributed with <i>nex/nvi</i> in the <i>nvi/USD.doc</i> directory of the <i>nex/nvi</i> source code.</p>
<p>The files “autowrite”, “input”, “quoting” and “structures” found in the <i>nvi/docs/internals</i> directory of the <i>nex/nvi</i> source code.</p> <h2>HISTORY</h2>
<p>The <i>nex/nvi</i> replacements for the <i>ex/vi</i> editor first appeared in 4.4BSD.</p> <h2>STANDARDS</h2>
<p><i>Nex/nvi</i> is close to IEEE Std1003.2 (“POSIX”). That document differs from historical <i>ex/vi</i> practice in several places; there are changes to be made on both sides.</p>
