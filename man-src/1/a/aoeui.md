---
title: "aoeui(1)"
name: "aoeui"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aoeui/"
description: "aoeui – a lightweight visual editor optimized for the Dvorak keyboard"
---

<p>aoeui – a lightweight visual editor optimized for the Dvorak keyboard</p> <h2>SYNOPSIS</h2>
<pre><code>aoeui [ -k ] [ -o ] [ -r ] [ -s | -S ] [ -t tab stop ] [ -u | -U ] [ -w command ] [file...]</code></pre><h2>DESCRIPTION</h2>
<p><b>aoeui</b> is an interactive display text editor optimized for users of the Dvorak keyboard layout.</p>
<p>When run with no file name arguments, <b>aoeui</b> displays a short command introduction and summary.</p>
<p><b>aoeui</b> can browse very large read-only files with quick start-up time, since the original texts are memory-mapped from files and not duplicated in memory unless they are about to be modified.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-k</b></dt> 
<dd>Disable keyword highlighting.</dd> 
<dt><b>-o</b></dt> 
<dd>Do not save the original contents of a modified file in <i>file</i>~.</dd> 
<dt><b>-r</b></dt> 
<dd>Read-only mode: do not modify the file on disk.</dd> 
<dt><b>-s</b></dt> 
<dd>Use spaces, not tabs, for automatic indentation, even if the file seems to currently use tabs.</dd> 
<dt><b>-S</b></dt> 
<dd>Use tabs, not spaces, for automatic indentation, even if the file seems to currently use spaces.</dd> 
<dt><b>-t</b><i> 8</i></dt> 
<dd>Set the tab stop to 8 or to some unreasonable value. This setting can be overridden on a per-text basis later.</dd> 
<dt><b>-u</b></dt> 
<dd>Treat files as UTF-8 even if they contain invalid UTF-8 encodings.</dd> 
<dt><b>-U</b></dt> 
<dd>Don't treat files as UTF-8 even if they look like it.</dd> 
<dt><b>-w</b><i> writability command</i></dt> 
<dd>When an attempt is made to modify a read-only file, use this command (within which the string <b>%s</b> will be replaced with the path name of the file) to attempt to put the file into a writable state. This is useful for interacting with source code control systems (e.g., <b>p4 edit %s</b>).</dd>
</dl> <h2>INTENTIONALLY MISSING FEATURES</h2>
<p><b>aoeui</b> has no embedded extension language, since it is trivial to pass regions of text from the editor to any program or script that can read standard input and write standard output. The shell, <b>sed</b><i>(1),</i> <b>awk</b><i>(1),</i> <b>python</b><i>(1),</i> and <b>perl</b><i>(1)</i> are all usable for such scripting. Further, since <b>aoeui</b> ships will full sources and the rights to modify it, users can customize it directly.</p>
<p>The editor has only basic syntax highlighting of C and C++ keywords with subtle color cues that help match up parentheses, brackets, and braces.</p>
<p><b>aoeui</b> has no mail or news reader, IRC client, or artificial intelligence psychologist mode.</p>
<p>There is no X window system interface; that's what <b>xterm</b><i>(1)</i> and <b>gnome-terminal</b><i>(1)</i> are used for.</p> <h2>BASICS</h2>
<p>A <i>text</i> is a sequence of characters to be viewed or edited, such as a file. If it is not ASCII, the editor will automatically determine whether it is encoded in legal UTF-8 and do the right thing. The editor can also automatically detect DOS-style line endings.</p>
<p>A <i>view</i> comprises all or part of a text. A text in the editor has at least one view, and possibly more.</p>
<p>A <i>window</i> is a rectangular portion of the display, and is always associated with a single view, a contiguous portion of whose text is rendered in the window. Not every view has a window.</p>
<p>Each view has a <i>cursor</i> and possibly a <i>selection</i>, which has the cursor at one end and the <i>mark</i> at the other. The view's window, if any, always renders part of the text containing the view's cursor.</p>
<p>The selection plays a critical role in <b>aoeui</b>. Besides highlighting regions to be cut or copied, it also serves to supply arguments to some commands, such as the path name of a file to open.</p>
<p>The <i>clip buffer</i> is not visible in any window. It receives snippets of data that have been cut or copied out of texts, so that they may be moved or copied elsewhere. It also supplies the standard input to a background command launched with <b>^E</b> (below). There is one clip buffer shared by all views.</p> <h2>COLOR CUES</h2>
<p>aoeui uses colors to convey information without cluttering the display with status lines or borders between windows.</p>
<p>aoeui uses distinct background colors to distinguish tiled windows. The active window is always presented in the terminal's default color scheme. Color is also used to highlight the current selection (in cyan) and folded regions (in red).</p>
<p>Needless tabs and spaces are marked in violet. These include any tabs or spaces before the end of a line, as well as any spaces followed by a tab or multiple spaces that could be replaced by a tab.</p>
<p>Bracketing characters are presented in alternating colors so that matching parentheses, brackets, and braces are colored identically.</p>
<p>A red cursor signifies a read-only text, whereas a green cursor indicates a dirty text (meaning one that needs saving, not one unfit for young persons).</p> <h2>COMMANDS</h2>
<p><b>aoeui</b> understands the arrow, page up and down, and Delete keys on your keyboard, so you can actually just use it like a dumb notepad with no mouse if you don't want to read any further than the next section, which tells you how to leave the editor.</p>
<p>In the following sections of the manual, commands are denoted by <b>^key</b> to signify the use of Control, Alt, or a preceding Escape key. They all mean the same thing.</p>
<p><b>Variant</b> commands always begin with <b>^Space</b>, or its synonym, <b>^@</b>. A few commands take a numeric argument, which is specified by <b>^Space</b> followed by a decimal or hexadecimal number, the latter using C language syntax (0xdeadbeef).</p>
<p>Many commands are sensitive to the presence or absence of a <b>selection</b>.</p> <h2>LEAVING</h2>
<dl> 
<dt><b>^Space^\</b></dt> 
<dd>aborts the editor, leaving no original file modified since the last time <b>^K</b> was used.</dd> 
<dt><b>^Q</b></dt> 
<dd>suspends the editor and returns the terminal to the shell that invoked it. Use the shell's foreground command, probably <b>fg</b>, to resume editing.</dd> 
<dt><b>^Space^Q</b></dt> 
<dd>saves all modified texts and terminates the editor.</dd>
</dl> <h2>NAVIGATION</h2>
<p>The &quot;backward and forward by unit&quot; commands treat a numeric argument, if any, as a repeat count.</p>
<dl> 
<dt><b>^H</b></dt> 
<dd>moves the cursor backward by characters.</dd> 
<dt><b>^T</b></dt> 
<dd>moves the cursor forward by characters.</dd> 
<dt><b>^Space^H</b></dt> 
<dd>moves the cursor up a line on the screen.</dd> 
<dt><b>^Space^T</b></dt> 
<dd>moves the cursor down a line on the screen.</dd> 
<dt><b>^N</b></dt> 
<dd>moves the cursor backward by words.</dd> 
<dt><b>^S</b></dt> 
<dd>moves the cursor forward by words.</dd> 
<dt><b>^Space^N</b></dt> 
<dd>moves the cursor backward one sentence.</dd> 
<dt><b>^Space^S</b></dt> 
<dd>moves the cursor forward one sentence.</dd> 
<dt><b>^G</b></dt> 
<dd>moves the cursor back to the beginning of the line. If already there, it moves back to the beginning of the previous line.</dd> 
<dt><b>^C</b></dt> 
<dd>moves the cursor forward to the end of the line. If already there, it moves forward to the end of the next line.</dd> 
<dt><b>^Space^G</b></dt> 
<dd>moves the cursor back to the beginning of the paragraph. If already there, it moves back to the beginning of the previous paragraph.</dd> 
<dt><b>^Space^C</b></dt> 
<dd>moves the cursor forward to the end of the paragraph. If already there, it moves forward to the end of the next paragraph.</dd> 
<dt><b>^R</b></dt> 
<dd>moves the window backward by screenfulls.</dd> 
<dt><b>^L</b></dt> 
<dd>moves the window forward by screenfulls.</dd> 
<dt><b>^Space^R</b></dt> 
<dd>moves to the very beginning of the view.</dd> 
<dt><b>^Space^L</b></dt> 
<dd>moves to the very end of the view.</dd> 
<dt><b>^]</b></dt> 
<dd>moves to the corresponding parenthesis, bracket, or brace, respecting nesting, if the cursor sits atop such a character. Otherwise, it moves to the nearest enclosing bracketing character.</dd> 
<dt><b>^Z</b></dt> 
<dd>recenters the window so that the line containing the cursor lies in the middle of its portion of the display.</dd> 
<dt><b>^Space^Z</b></dt> 
<dd>causes the current window to occupy the entire display and recenters the window. With a numeric argument, however, it simply moves the cursor to the indicated line in the view, with 1 being the number of the first line.</dd> 
<dt><b>^Space=</b></dt> 
<dd>(note that <b>=</b> is not a control character) sets a bookmark on the current selection or cursor position. A numeric argument may be used to manage multiple bookmarks.</dd> 
<dt><b>^Space-</b></dt> 
<dd>(note that <b>-</b> is not a control character) returns to a previously set bookmark, possibly identified with a numeric argument.</dd> 
<dt><b>^Space'</b></dt> 
<dd>(note that the single quote <b>'</b> is not a control character) looks an identifier up the identifier in the <b>TAGS</b> files, which are sought in the same directory as the current view and then all of its parents, until one is found that contains the identifier. A new little window is opened for each of the identifier's entries in the TAGS file.</dd>
</dl>
<p>The <b>TAGS</b> files should be generated with the <b>ctags</b> or <b>exuberant-ctags</b> utilities and their <b>-x</b> output format. If there is a selection, it is deleted from the view and its entire contents will constitute the identifier to be looked up; otherwise, the identifier that is immediately before or around the cursor is sought.</p> <h2>SELECTION</h2>
<p>These commands are sensitive to the presence or absence of a current selection.</p>
<dl> 
<dt><b>^V</b></dt> 
<dd>begins a new selection if non exists, setting its mark at the current cursor, which is then typically navigated to its intended other end. <b>^V</b> in the presence of selection simply removes the mark.</dd> 
<dt><b>^Space^V</b></dt> 
<dd>without a selection causes the entire current line to be selected by placing the mark at the end of the line and the cursor at its beginning. It is the same as the command sequence <b>^C^V^G</b> with no selection. With a selection present, <b>^Space^V</b> exchanges its cursor with its mark.</dd>
</dl>
<p>Note that <b>^Space^V</b> with a numeric argument unconditionally unsets the mark, which can be handy in a macro.</p>
<dl> 
<dt><b>^Space^D</b></dt> 
<dd>with no selection causes all of the contiguous white space characters surrounding the cursor to be selected, with the cursor at the beginning so that they can be easily replaced by retyping.</dd>
</dl> <h2>UNDO</h2>
<p><b>aoeui</b> has infinite undo capabilities.</p>
<dl> 
<dt><b>^U</b></dt> 
<dd>reverses the effects of the last command, apart from <b>^U</b> itself, that modified the current text in any of its views.</dd> 
<dt><b>^Space^U</b></dt> 
<dd>reverses the effects of the most recent undo. After <b>^U</b>, any <i>other</i> command that modifies the text will permanently commit the undo(s).</dd>
</dl> <h2>MODIFICATION</h2>
<p>In the default mode, characters typed without a command indicator are inserted at the current cursor position. Further, if the cursor is at the beginning of a selection, the selection is first cut to the clip buffer, so that the new text replaces it.</p>
<dl> 
<dt><b>^^</b></dt> 
<dd>(that's Control-Shift-6, the caret character, on most keyboards, and ^6 will probably also work) inserts an otherwise untypeable control character into the text. The very next key to be pressed is either taken literally, if it is a control character, or converted to a control character if it is not, and inserted. (For example, you can press <b>^^</b> and then hit either Control-A or just a plain A, to get the character code 0x01 inserted.)</dd> 
<dt><b>^Space^^</b></dt> 
<dd>with a numeric argument, probably in hexadecimal, inserts the specified Unicode character into the text in UTF-8 format. If the text is not UTF-8, the character code is inserted directly as a big-endian literal.</dd> 
<dt><b>Tab</b></dt> 
<dd>(or <b>^I</b>) attempts to perform tab completion; if that fails, a TAB character is inserted. If there is a selection with the cursor at its end, the editor tries to find an unambiguous continuation based on path names and words in all the views. A continuation, if found, is appended to the selection, to facilitate opening a file with <b>^X</b>. With no selection, but the cursor immediately after one or more identifier characters, the editor searches for an unambiguous continuation using the words in the views. A continuation, if found, is inserted as the new selection with the cursor at its end. No tab completion occurs when the cursor is at the beginning of a selection; in that case, the selection is cut and replaced with a single TAB character.</dd> 
<dt><b>^SpaceTab</b></dt> 
<dd>(or <b>^Space^I</b>) will align the current line to the indentation of the previous one. With a numeric argument of 1, it toggles the text's use of tab characters for indentation. With a numeric argument between 2 and 20, it will set the tab stop pitch.</dd> 
<dt><b>Enter</b></dt> 
<dd>(or <b>^M</b>) inserts a new line into the text without automatic indentation.</dd> 
<dt><b>^J</b></dt> 
<dd>(or <b>^Enter</b> under some good terminal emulators) inserts a new line into the text with automatic indentation. If <b>^J</b> is executed immediately after a <b>{</b> character that does not yet have a closing <b>}</b>, <b>^J</b> will also add a properly-indented closing brace.</dd> 
<dt><b>Backspace</b></dt> 
<dd>(or more properly, its synonym <b>^?</b> and sometimes, as in Mac OS X's Terminal application, <b>^/</b>), deletes the character immediately before the cursor.</dd> 
<dt><b>^D</b></dt> 
<dd>with no selection deletes the character &quot;under&quot; the cursor. When a selection exists, <b>^D</b> moves it into the clip buffer, discarding any previously clipped text.</dd> 
<dt><b>^Space^D</b></dt> 
<dd>with no selection will select surrounding white space, as described earlier. When a selection exists, <b>^Space^D</b> moves it into the clip buffer, putting it before any old text if the cursor was at its beginning and appending it to the clip buffer if the cursor was at its end. The intent is for multiple <b>^Space^D</b> commands to collect data together in the same order in which they are most likely to have been visited.</dd>
</dl>
<p>A numeric argument to <b>^Space^D</b> places the indicated number of copies of the selection into the clip buffer.</p>
<dl> 
<dt><b>^F</b></dt> 
<dd>requires a selection, which is copied into the clip buffer and then unmarked.</dd> 
<dt><b>^Space^F</b></dt> 
<dd>is to <b>^F</b> what <b>^Space^D</b> is to <b>^D</b>. It copies the selection to the clip buffer, putting it at the beginning or the end in the same way as <b>^Space^D</b> (above). A numeric argument to <b>^Space^F</b> places the indicated number of copies of the selection into the clip buffer.</dd> 
<dt><b>^B</b></dt> 
<dd>with no selection will paste the current clip buffer's contents. But in the presence of a selection it performs a more general function: the contents of the selection and the clip buffer are exchanged. With a numeric argument, <b>^B</b> pastes or exchanges with a numbered <i>register</i>, which is an alternate clip buffer. (The main clip buffer is the same as register 0.) Besides being a means for preserving some text for longer periods of editing, the registers also serve as a means for extracting the text that matches a parenthesized subpattern in a regular expression search.</dd>
</dl> <h2>SEARCHING</h2>
<dl> 
<dt><b>^_</b></dt> 
<dd>and its synonyms <b>^/</b>, <b>^-</b>, and <b>^A</b> enter search mode. The many synonyms are defined because they're often synonymous or reserved key sequences in the various window managers and the <b><a href="/docs/linux/man/1-screen/">screen</a></b>(1) utility.</dd>
</dl>
<p>(Specifically, <b>^/</b> gets mapped to <b>^_</b> by many X terminal emulators, while <b>^-</b> gets mapped to <b>^_</b> by the Mac OS X Terminal application. <b>^A</b> is the default escape sequence in <b><a href="/docs/linux/man/1-screen/">screen</a></b>(1).)</p>
<p>The variant version of this command (<b>^Space^_</b> and its synonyms) searches for occurrences of POSIX regular expressions. Each non-command character that is typed thereafter will be appended to the current search target string and the selection is moved to the next occurrence thereof.</p>
<p>The case of alphabetic characters is <i>not</i> significant to the search.</p>
<p>Most command characters will automatically take the editor out of search mode before executing, and the most recently discovered occurrence of the search target string will be its selection.</p>
<p>A few commands have different meanings in search mode:</p>
<dl> 
<dt><b>Backspace</b></dt> 
<dd>will remove the last character from the search target and move the selection back to its previous position.</dd> 
<dt><b>^V</b></dt> 
<dd>is typically used to leave search mode with the currently highlighted search target as the selection.</dd> 
<dt><b>^_</b></dt> 
<dd>(or its synonyms) with no characters in the search target string will cause the last successful search's target string to be reused.</dd> 
<dt><b>^H</b></dt> 
<dd>and <b>^T</b> cause motion to the previous and next occurrences of the search target string, not single-character motion.</dd> 
<dt><b>Enter</b></dt> 
<dd>(and <b>^_</b> and its synonyms) simply leaves search mode with the cursor at the latest hit, with the mark returned to where it was before the search (if anywhere). This is useful for using search to place the bounds of a selection.</dd>
</dl> <h2>TEXTS, VIEWS, and WINDOWS</h2>
<dl> 
<dt><b>^K</b></dt> 
<dd>saves <i>all</i> modified texts back to their files.</dd> 
<dt><b>^Space^K</b></dt> 
<dd>saves just the current text.</dd> 
<dt><b>^X</b></dt> 
<dd>with no selection inserts, as the new selection, the path name of the current text. With a selection containing a path name, possibly constructed with the assistance of tab completion (above), <b>^X</b> will raise up a window containing a view into the indicated file, creating a new text to hold it if one does not already exist.</dd> 
<dt><b>^Space^X</b></dt> 
<dd>with a selection will rename the current text, so that it will be saved in another file.</dd> 
<dt><b>^W</b></dt> 
<dd>finds an invisible view and associates it with the current window, making its current view invisible. Hitting <b>^W</b> repeatedly will cycle through all of the views. If there was no invisible view, <b>^W</b> creates a new scratch text, as does <b>^Space;</b> below.</dd> 
<dt><b>^Space^W</b></dt> 
<dd>does the same thing. but will close the window's current view, and also its text if it was the last view thereof.</dd> 
<dt><b>^Y</b></dt> 
<dd>splits the current window horizontally, raising up an invisible or new view in the lower half of the original window.</dd> 
<dt><b>^Space^Y</b></dt> 
<dd>splits the current window vertically, raising up an invisible or new view in the right half of the original window.</dd> 
<dt><b>^P</b></dt> 
<dd>moves to another window.</dd> 
<dt><b>^P</b></dt> 
<dd>with a numeric argument moves to a specific window; number 1 is in the upper left-hand corner of the display.</dd> 
<dt><b>^Space^P</b></dt> 
<dd>moves to another window, closing the old one.</dd> 
<dt><b>^Space;</b></dt> 
<dd>(note that <b>;</b> is not a control character) creates a new anonymous text.</dd> 
<dt><b>^Space#</b></dt> 
<dd>(note that the number sign <b>is not a control character)</b> displays the current positions path name and line number.</dd> 
<dt><b>^Space?</b></dt> 
<dd>(note that the question mark <b>?</b> is not a control character) displays a new window with the built-in help summary of commands.</dd>
</dl> <h2>MACROS</h2>
<dl> 
<dt><b>^Space^O</b></dt> 
<dd>commences the recording of your keystrokes as the macro, which continues until the next <b>^O</b> or another macro recording.</dd> 
<dt><b>^SpaceF1-F12</b></dt> 
<dd>commences the recording of your keystrokes as a new macro for a function key. Note that <b>F1</b> and <b>F11</b> are typically hijacked by window managers for their own purposes and probably will not be usable.</dd> 
<dt><b>^O</b></dt> 
<dd>ends the recording of a macro, if one is in progress. Afterwards, <b>^O</b> replays the macro, possibly with a repeat count as the argument. Note that a failed search in a macro will terminate its execution.</dd>
</dl> <h2>FOLDING</h2>
<p><b>aoeui</b> supports the &quot;folding&quot; of portions of text into what appear to be single characters, and the reverse &quot;unfolding&quot; operation. Further, to provide outline views of texts such as source code that are heavily indented, <b>aoeui</b> has an automatic nested folding capability.</p>
<dl> 
<dt><b>^Space,</b></dt> 
<dd>with a selection will fold the selection. Otherwise, it will repeatedly fold indented regions of the text to provide an outline view. A numeric value, if any, specifies the number of leading spaces or equivalent tabs at which code lines will be folded. The default is 1, causing the folding of any line that isn't left-justified.</dd> 
<dt><b>^Space.</b></dt> 
<dd>with a selection, or immediately atop a folded section, will unfold the topmost foldings within it. Otherwise, and if there is a numeric value, it will completely unfold the entire view.</dd>
</dl> <h2>SHELLS</h2>
<dl> 
<dt><b>^E</b></dt> 
<dd>with no selection will launch an interactive shell in a new scratch text. With a selection, however, <b>^E</b> will execute the shell command in the selection with the contents of the clip buffer, if any, as its standard input, and collect its output asynchronously in the background to replace the selection. This allows many helpful UNIX text processing commands to be used directly. Some handy commands to know:</dd> 
<dt><b><a href="/docs/linux/man/1-cat/">cat</a></b>(1)</dt> 
<dd>to include another entire file, or to receive writes to a named pipe</dd> 
<dt><b><a href="/docs/linux/man/1-mkfifo/">mkfifo</a></b>(1)</dt> 
<dd>to create a named pipe so that commands in other windows may direct their output into a text running <b>cat</b> in the background.</dd> 
<dt><b>cd </b><i>path</i></dt> 
<dd>to change the editor's current working directory (a special case command that is not actually passed to a shell)</dd> 
<dt><b><a href="/docs/linux/man/1-grep/">grep</a></b>(1)</dt> 
<dd>to search for lines containing a pattern</dd> 
<dt><b><a href="/docs/linux/man/1-sort/">sort</a></b>(1)</dt> 
<dd>to rearrange lines alphabetically or numerically, possibly reversed</dd> 
<dt><b><a href="/docs/linux/man/1-uniq/">uniq</a></b>(1)</dt> 
<dd>to discard duplicated lines</dd> 
<dt><b><a href="/docs/linux/man/1-sed/">sed</a></b>(1)</dt> 
<dd>as in <b>sed 's/FROM/TO/g'</b> to perform unconditional search-and-replace with regular expressions</dd> 
<dt><b><a href="/docs/linux/man/1-tr/">tr</a></b>(1)</dt> 
<dd>to convert lower to upper case with <b>a-z A-Z</b> and to remove DOS carriage returns with <b>-d '[\r]'</b></dd> 
<dt><b><a href="/docs/linux/man/1-fmt/">fmt</a></b>(1)</dt> 
<dd>to reformat paragraphs of natural language text</dd> 
<dt><b>indent -st -kr -i8 -nbbo</b></dt> 
<dd>to reformat C language source code sensibly</dd> 
<dt><b>column -t</b></dt> 
<dd>to realign data nicely into columns</dd> 
<dt><b>man | colcrt</b></dt> 
<dd>to read a man page</dd> 
<dt><b><a href="/docs/linux/man/1-tail/">tail</a></b>(1)</dt> 
<dd>to monitor additions to a file such as a log</dd> 
<dt><b><a href="/docs/linux/man/1-make/">make</a></b>(1)</dt> 
<dd>to compile your code</dd> 
<dt><b>aspell list | sort | uniq | column</b></dt> 
<dd>to get a list of words that may be misspelled</dd>
</dl>
<p><b>^Space^E</b> with no selection will terminate the output of any asynchronous child process that's still running.</p> <h2>TIPS</h2>
<dl> 
<dt><b>*</b></dt> 
<dd>To select the rest of the line after the cursor, use <b>^V^C</b></dd> 
<dt><b>*</b></dt> 
<dd>It is often faster to retype a bungled word than to fix it, using <b>^V^N</b> and then retyping.</dd> 
<dt><b>*</b></dt> 
<dd>Transposing multiple blocks of text is easy with <b>^B</b>, which generalized the usual paste operation into an exchange of the clip buffer with the selection.</dd> 
<dt><b>*</b></dt> 
<dd>Incremental search and replacement can be done with a macro or by clipping the replacement text, and on search hits that are to be replaced, using <b>^V^B^F^/^/</b> to exchange the hit with the replacement text, copy it back to the clip buffer, and proceed to the next occurrence of the search pattern. But when the replacement text is short, it's sometimes easiest to just overwrite the selection by hitting <b>^V^D</b> and immediately retyping the new text.</dd> 
<dt><b>*</b></dt> 
<dd>Reconfigure your keyboards so that the key to the left of A, which is probably labeled <b>Caps Lock</b>, is interpreted as a Control modifier instead.</dd> 
<dt><b>*</b></dt> 
<dd>The <b><a href="/docs/linux/man/1-gnome-terminal/">gnome-terminal</a></b>(1) terminal emulator works well with <b>aoeui</b> if you configure the terminal's scrollback limit to a relatively small value.</dd> 
<dt><b>*</b></dt> 
<dd>To move backward or forward by half a screenfull, use <b>^R</b> or <b>^L</b> and then <b>^Z</b>. (Or set the environment variable <b>AOEUI_OVERLAP</b> to 50.)</dd> 
<dt><b>*</b></dt> 
<dd>To insert characters with a repeat count, type the characters into a new selection, cut into the clip buffer with a repeat count with <b>^Space^D</b>, and then paste with <b>^B</b>.</dd>
</dl> <h2>BUGS</h2>
<p>Inevitable; please tell me about any that you find.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SHELL</b></dt> 
<dd>is used to name the program run by the <b>^E</b> command.</dd> 
<dt><b>ROWS</b></dt> 
<dd>and</dd> 
<dt><b>COLUMNS</b></dt> 
<dd>may be set to override <b>aoeui</b>'s automatic mechanisms for determining the size of the display surface.</dd> 
<dt><b>TERM</b></dt> 
<dd>will, when set to a string beginning with <b>xterm</b>, cause <b>aoeui</b> use the title bar of the terminal emulator as a status indicator that displays the path name of the active view and whether or not it has been saved since last modified. Unless the file is large, it also displays the line number of the cursor.</dd> 
<dt><b>TERM_PROGRAM</b></dt> 
<dd>will, if set to Apple_Terminal, make <b>aoeui</b> work around Apple's Terminal emulator's behavioral differences from standard Xterm.</dd> 
<dt><b>AOEUI_WRITABLE</b></dt> 
<dd>Default command used in the absence of the <b>-w</b> option.</dd> 
<dt><b>AOEUI_OVERLAP</b></dt> 
<dd>The percentage of overlap when scrolling a window up with <b>^R</b> or down with <b>^L</b>. The default is 1, for minimal overlap.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>file</i><b>~</b></dt> 
<dd>is overwritten with the original contents of <i>file</i> unless the <b>-o</b> option is used.</dd> 
<dt><i>file</i><b>#</b></dt> 
<dd>contains the temporary image of the edited file while <b>aoeui</b> is running, and may be useful in recovery if the editor is killed.</dd> 
<dt><b>TAGS</b></dt> 
<dd>is found and read in by the <b>^Space'</b> command to supply the tags that are scanned. The search for <b>TAGS</b> begins in the same directory as the current view's text and proceeds up through its parents.</dd> 
<dt><b>$HOME/.aoeui</b></dt> 
<dd>holds any new &quot;anonymous&quot; texts created during editing sessions.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>asdfg</b>(1), <b><a href="/docs/linux/man/1-ctags/">ctags</a></b>(1), <b>exuberant-ctags</b>(1), <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7)</p>
<p>Helpful commands to use with <b>^E</b>: <b><a href="/docs/linux/man/1-aspell/">aspell</a></b>(1), <b><a href="/docs/linux/man/1-cat/">cat</a></b>(1), <b><a href="/docs/linux/man/1-colcrt/">colcrt</a></b>(1), <b><a href="/docs/linux/man/1-column/">column</a></b>(1), <b><a href="/docs/linux/man/1-fmt/">fmt</a></b>(1), <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1), <b><a href="/docs/linux/man/1-indent/">indent</a></b>(1), <b><a href="/docs/linux/man/1-mkfifo/">mkfifo</a></b>(1), <b><a href="/docs/linux/man/1-sed/">sed</a></b>(1), <b><a href="/docs/linux/man/1-sort/">sort</a></b>(1), <b><a href="/docs/linux/man/1-tailf/">tailf</a></b>(1), <b><a href="/docs/linux/man/1-tr/">tr</a></b>(1), <b><a href="/docs/linux/man/1-uniq/">uniq</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Peter Klausler &lt;pmklausler@gmail.com&gt; wrote <b>aoeui</b>.</p>
