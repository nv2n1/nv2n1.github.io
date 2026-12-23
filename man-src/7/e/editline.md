---
title: "editline(7)"
name: "editline"
section: "7"
letter: "e"
url: "/docs/linux/man/7-editline/"
description: "editline – line editing user interface"
---

<p><code>editline</code> – line editing user interface</p> <h2>DESCRIPTION</h2>
<p>When a program using the <a href="/docs/linux/man/3-editline/">editline</a>(3) library prompts for an input string using the function el_wgets(3), it reads characters from the terminal. Invalid input bytes that do not form characters are silently discarded. For each character read, one editor command is executed. The mapping of input characters to editor commands depends on the editing mode. There are three editing modes: vi insert mode, vi command mode, and emacs mode. The default is vi insert mode. The program can switch the default to emacs mode by using the <a href="/docs/linux/man/3-el_set/">el_set</a>(3) or <a href="/docs/linux/man/3-el_parse/">el_parse</a>(3) functions, and the user can switch to emacs mode either in the <a href="/docs/linux/man/5-editrc/">editrc</a>(5edit) configuration file or interactively with the <code>ed-command</code> editor command, in all three cases executing the <code>bind</code> <code>-e</code> builtin command.</p>
<p>If trying to read from the terminal results in end of file or an error, the library signals end of file to the program and does not return a string.</p> <h3>Input character bindings</h3>
<p>All default bindings described below can be overridden by individual programs and can be changed with the <a href="/docs/linux/man/5-editrc/">editrc</a>(5edit) <code>bind</code> builtin command.</p>
<p>In the following tables, ‘Ctrl-’ indicates a character with the bit 0x40 flipped, and ‘Meta-’ indicates a character with the bit 0x80 set. In vi insert mode and in emacs mode, all Meta-characters considered printable by the current <a href="/docs/linux/man/1-locale/">locale</a>(1) are bound to <code>ed-insert</code> instead of to the editor command listed below. Consequently, in UTF-8 mode, most of the Meta-characters are not directly accessible because their code points are occupied by printable Unicode characters, and Meta-characters are usually input using the <code>em-meta-next</code> editor command. For example, to enter ‘Meta-B’ in order to call the <code>ed-prev-word</code> editor command in emacs mode, call <code>em-meta-next</code> by pressing and releasing the escape key (or equivalently, Ctrl-[), then press and release the ‘B’ key. If you have configured a Meta-key on your keyboard, for example with ‘<code>setxkbmap -option altwin:left_meta_win</code>’, the Ctrl-Meta-characters are directly accessible. For example, to enter ‘Ctrl-Meta-H’ in order to call the <code>ed-delete-prev-word</code> editor command in emacs mode, hold down the keys ‘Ctrl’, ‘Meta’, and ‘H’ at the same time. Alternatively, press and release the escape key, then press and release ‘Ctrl-H’.</p>
<p>In vi input mode, input characters are bound to the following editor commands by default:</p>
<table> <tr> <td>Ctrl-D, EOF</td> <td><code>vi-list-or-eof</code></td> </tr> <tr> <td>Ctrl-H, BS</td> <td><code>vi-delete-prev-char</code></td> </tr> <tr> <td>Ctrl-J, LF</td> <td><code>ed-newline</code></td> </tr> <tr> <td>Ctrl-M, CR</td> <td><code>ed-newline</code></td> </tr> <tr> <td>Ctrl-Q</td> <td><code>ed-tty-start-output</code></td> </tr> <tr> <td>Ctrl-S</td> <td><code>ed-tty-stop-output</code></td> </tr> <tr> <td>Ctrl-U</td> <td><code>vi-kill-line-prev</code></td> </tr> <tr> <td>Ctrl-V</td> <td><code>ed-quoted-insert</code></td> </tr> <tr> <td>Ctrl-W</td> <td><code>ed-delete-prev-word</code></td> </tr> <tr> <td>Ctrl-[, ESC</td> <td><code>vi-command-mode</code></td> </tr> <tr> <td>Ctrl-\, QUIT</td> <td><code>ed-tty-sigquit</code></td> </tr> <tr> <td>Ctrl-?, DEL</td> <td><code>vi-delete-prev-char</code></td> </tr>
</table>
<p>All other input characters except the NUL character (Ctrl-@) are bound to <code>ed-insert</code>.</p>
<p>In vi command mode, input characters are bound to the following editor commands by default:</p>
<table> <tr> <td>Ctrl-A</td> <td><code>ed-move-to-beg</code></td> </tr> <tr> <td>Ctrl-C, INT</td> <td><code>ed-tty-sigint</code></td> </tr> <tr> <td>Ctrl-E</td> <td><code>ed-move-to-end</code></td> </tr> <tr> <td>Ctrl-H, BS</td> <td><code>ed-delete-prev-char</code></td> </tr> <tr> <td>Ctrl-J, LF</td> <td><code>ed-newline</code></td> </tr> <tr> <td>Ctrl-K</td> <td><code>ed-kill-line</code></td> </tr> <tr> <td>Ctrl-L, FF</td> <td><code>ed-clear-screen</code></td> </tr> <tr> <td>Ctrl-M, CR</td> <td><code>ed-newline</code></td> </tr> <tr> <td>Ctrl-N</td> <td><code>ed-next-history</code></td> </tr> <tr> <td>Ctrl-O</td> <td><code>ed-tty-flush-output</code></td> </tr> <tr> <td>Ctrl-P</td> <td><code>ed-prev-history</code></td> </tr> <tr> <td>Ctrl-Q</td> <td><code>ed-tty-start-output</code></td> </tr> <tr> <td>Ctrl-R</td> <td><code>ed-redisplay</code></td> </tr> <tr> <td>Ctrl-S</td> <td><code>ed-tty-stop-output</code></td> </tr> <tr> <td>Ctrl-U</td> <td><code>vi-kill-line-prev</code></td> </tr> <tr> <td>Ctrl-W</td> <td><code>ed-delete-prev-word</code></td> </tr> <tr> <td>Ctrl-[, ESC</td> <td><code>em-meta-next</code></td> </tr> <tr> <td>Ctrl-\, QUIT</td> <td><code>ed-tty-sigquit</code></td> </tr> <tr> <td>Space</td> <td><code>ed-next-char</code></td> </tr> <tr> <td>#</td> <td><code>vi-comment-out</code></td> </tr> <tr> <td>$</td> <td><code>ed-move-to-end</code></td> </tr> <tr> <td>%</td> <td><code>vi-match</code></td> </tr> <tr> <td>+</td> <td><code>ed-next-history</code></td> </tr> <tr> <td>,</td> <td><code>vi-repeat-prev-char</code></td> </tr> <tr> <td>-</td> <td><code>ed-prev-history</code></td> </tr> <tr> <td>.</td> <td><code>vi-redo</code></td> </tr> <tr> <td>/</td> <td><code>vi-search-prev</code></td> </tr> <tr> <td>0</td> <td><code>vi-zero</code></td> </tr> <tr> <td>1 to 9</td> <td><code>ed-argument-digit</code></td> </tr> <tr> <td>:</td> <td><code>ed-command</code></td> </tr> <tr> <td>;</td> <td><code>vi-repeat-next-char</code></td> </tr> <tr> <td>?</td> <td><code>vi-search-next</code></td> </tr> <tr> <td>@</td> <td><code>vi-alias</code></td> </tr> <tr> <td>A</td> <td><code>vi-add-at-eol</code></td> </tr> <tr> <td>B</td> <td><code>vi-prev-big-word</code></td> </tr> <tr> <td>C</td> <td><code>vi-change-to-eol</code></td> </tr> <tr> <td>D</td> <td><code>ed-kill-line</code></td> </tr> <tr> <td>E</td> <td><code>vi-end-big-word</code></td> </tr> <tr> <td>F</td> <td><code>vi-prev-char</code></td> </tr> <tr> <td>G</td> <td><code>vi-to-history-line</code></td> </tr> <tr> <td>I</td> <td><code>vi-insert-at-bol</code></td> </tr> <tr> <td>J</td> <td><code>ed-search-next-history</code></td> </tr> <tr> <td>K</td> <td><code>ed-search-prev-history</code></td> </tr> <tr> <td>N</td> <td><code>vi-repeat-search-prev</code></td> </tr> <tr> <td>O</td> <td><code>ed-sequence-lead-in</code></td> </tr> <tr> <td>P</td> <td><code>vi-paste-prev</code></td> </tr> <tr> <td>R</td> <td><code>vi-replace-mode</code></td> </tr> <tr> <td>S</td> <td><code>vi-substitute-line</code></td> </tr> <tr> <td>T</td> <td><code>vi-to-prev-char</code></td> </tr> <tr> <td>U</td> <td><code>vi-undo-line</code></td> </tr> <tr> <td>W</td> <td><code>vi-next-big-word</code></td> </tr> <tr> <td>X</td> <td><code>ed-delete-prev-char</code></td> </tr> <tr> <td>Y</td> <td><code>vi-yank-end</code></td> </tr> <tr> <td>[</td> <td><code>ed-sequence-lead-in</code></td> </tr> <tr> <td>^</td> <td><code>ed-move-to-beg</code></td> </tr> <tr> <td>_</td> <td><code>vi-history-word</code></td> </tr> <tr> <td>a</td> <td><code>vi-add</code></td> </tr> <tr> <td>b</td> <td><code>vi-prev-word</code></td> </tr> <tr> <td>c</td> <td><code>vi-change-meta</code></td> </tr> <tr> <td>d</td> <td><code>vi-delete-meta</code></td> </tr> <tr> <td>e</td> <td><code>vi-end-word</code></td> </tr> <tr> <td>f</td> <td><code>vi-next-char</code></td> </tr> <tr> <td>h</td> <td><code>ed-prev-char</code></td> </tr> <tr> <td>i</td> <td><code>vi-insert</code></td> </tr> <tr> <td>j</td> <td><code>ed-next-history</code></td> </tr> <tr> <td>k</td> <td><code>ed-prev-history</code></td> </tr> <tr> <td>l</td> <td><code>ed-next-char</code></td> </tr> <tr> <td>n</td> <td><code>vi-repeat-search-next</code></td> </tr> <tr> <td>p</td> <td><code>vi-paste-next</code></td> </tr> <tr> <td>r</td> <td><code>vi-replace-char</code></td> </tr> <tr> <td>s</td> <td><code>vi-substitute-char</code></td> </tr> <tr> <td>t</td> <td><code>vi-to-next-char</code></td> </tr> <tr> <td>u</td> <td><code>vi-undo</code></td> </tr> <tr> <td>v</td> <td><code>vi-histedit</code></td> </tr> <tr> <td>w</td> <td><code>vi-next-word</code></td> </tr> <tr> <td>x</td> <td><code>ed-delete-next-char</code></td> </tr> <tr> <td>y</td> <td><code>vi-yank</code></td> </tr> <tr> <td>|</td> <td><code>vi-to-column</code></td> </tr> <tr> <td>~</td> <td><code>vi-change-case</code></td> </tr> <tr> <td>Ctrl-?, DEL</td> <td><code>ed-delete-prev-char</code></td> </tr> <tr> <td>Meta-O</td> <td><code>ed-sequence-lead-in</code></td> </tr> <tr> <td>Meta-[</td> <td><code>ed-sequence-lead-in</code></td> </tr>
</table>
<p>In emacs mode, input characters are bound to the following editor commands by default:</p>
<table> <tr> <td>0 to 9</td> <td><code>ed-digit</code></td> </tr> <tr> <td>Ctrl-@, NUL</td> <td><code>em-set-mark</code></td> </tr> <tr> <td>Ctrl-A</td> <td><code>ed-move-to-beg</code></td> </tr> <tr> <td>Ctrl-B</td> <td><code>ed-prev-char</code></td> </tr> <tr> <td>Ctrl-C, INT</td> <td><code>ed-tty-sigint</code></td> </tr> <tr> <td>Ctrl-D, EOF</td> <td><code>em-delete-or-list</code></td> </tr> <tr> <td>Ctrl-E</td> <td><code>ed-move-to-end</code></td> </tr> <tr> <td>Ctrl-F</td> <td><code>ed-next-char</code></td> </tr> <tr> <td>Ctrl-H, BS</td> <td><code>em-delete-prev-char</code></td> </tr> <tr> <td>Ctrl-J, LF</td> <td><code>ed-newline</code></td> </tr> <tr> <td>Ctrl-K</td> <td><code>ed-kill-line</code></td> </tr> <tr> <td>Ctrl-L, FF</td> <td><code>ed-clear-screen</code></td> </tr> <tr> <td>Ctrl-M, CR</td> <td><code>ed-newline</code></td> </tr> <tr> <td>Ctrl-N</td> <td><code>ed-next-history</code></td> </tr> <tr> <td>Ctrl-O</td> <td><code>ed-tty-flush-output</code></td> </tr> <tr> <td>Ctrl-P</td> <td><code>ed-prev-history</code></td> </tr> <tr> <td>Ctrl-Q</td> <td><code>ed-tty-start-output</code></td> </tr> <tr> <td>Ctrl-R</td> <td><code>ed-redisplay</code></td> </tr> <tr> <td>Ctrl-S</td> <td><code>ed-tty-stop-output</code></td> </tr> <tr> <td>Ctrl-T</td> <td><code>ed-transpose-chars</code></td> </tr> <tr> <td>Ctrl-U</td> <td><code>ed-kill-line</code></td> </tr> <tr> <td>Ctrl-V</td> <td><code>ed-quoted-insert</code></td> </tr> <tr> <td>Ctrl-W</td> <td><code>em-kill-region</code></td> </tr> <tr> <td>Ctrl-X</td> <td><code>ed-sequence-lead-in</code></td> </tr> <tr> <td>Ctrl-Y</td> <td><code>em-yank</code></td> </tr> <tr> <td>Ctrl-Z, TSTP</td> <td><code>ed-tty-sigtstp</code></td> </tr> <tr> <td>Ctrl-[, ESC</td> <td><code>em-meta-next</code></td> </tr> <tr> <td>Ctrl-\, QUIT</td> <td><code>ed-tty-sigquit</code></td> </tr> <tr> <td>Ctrl-]</td> <td><code>ed-tty-dsusp</code></td> </tr> <tr> <td>Ctrl-?, DEL</td> <td><code>em-delete-prev-char</code></td> </tr> <tr> <td>Ctrl-Meta-H</td> <td><code>ed-delete-prev-word</code></td> </tr> <tr> <td>Ctrl-Meta-L</td> <td><code>ed-clear-screen</code></td> </tr> <tr> <td>Ctrl-Meta-_</td> <td><code>em-copy-prev-word</code></td> </tr> <tr> <td>Meta-0 to 9</td> <td><code>ed-argument-digit</code></td> </tr> <tr> <td>Meta-B</td> <td><code>ed-prev-word</code></td> </tr> <tr> <td>Meta-C</td> <td><code>em-capitol-case</code></td> </tr> <tr> <td>Meta-D</td> <td><code>em-delete-next-word</code></td> </tr> <tr> <td>Meta-F</td> <td><code>em-next-word</code></td> </tr> <tr> <td>Meta-L</td> <td><code>em-lower-case</code></td> </tr> <tr> <td>Meta-N</td> <td><code>ed-search-next-history</code></td> </tr> <tr> <td>Meta-O</td> <td><code>ed-sequence-lead-in</code></td> </tr> <tr> <td>Meta-P</td> <td><code>ed-search-prev-history</code></td> </tr> <tr> <td>Meta-U</td> <td><code>em-upper-case</code></td> </tr> <tr> <td>Meta-W</td> <td><code>em-copy-region</code></td> </tr> <tr> <td>Meta-X</td> <td><code>ed-command</code></td> </tr> <tr> <td>Meta-[</td> <td><code>ed-sequence-lead-in</code></td> </tr> <tr> <td>Meta-b</td> <td><code>ed-prev-word</code></td> </tr> <tr> <td>Meta-c</td> <td><code>em-capitol-case</code></td> </tr> <tr> <td>Meta-d</td> <td><code>em-delete-next-word</code></td> </tr> <tr> <td>Meta-f</td> <td><code>em-next-word</code></td> </tr> <tr> <td>Meta-l</td> <td><code>em-lower-case</code></td> </tr> <tr> <td>Meta-n</td> <td><code>ed-search-next-history</code></td> </tr> <tr> <td>Meta-p</td> <td><code>ed-search-prev-history</code></td> </tr> <tr> <td>Meta-u</td> <td><code>em-upper-case</code></td> </tr> <tr> <td>Meta-w</td> <td><code>em-copy-region</code></td> </tr> <tr> <td>Meta-x</td> <td><code>ed-command</code></td> </tr> <tr> <td>Ctrl-Meta-?</td> <td><code>ed-delete-prev-word</code></td> </tr>
</table>
<p>The remaining <a href="/docs/linux/man/7-ascii/">ascii</a>(7) characters in the range 0x20 to 0x7e are bound to <code>ed-insert</code>.</p>
<p>If standard output is not connected to a terminal device or <a href="/docs/linux/man/3-el_set/">el_set</a>(3) was used to set <code>EL_EDITMODE</code> to 0, all input character bindings are disabled and all characters typed are appended to the edit buffer. In that case, the edit buffer is returned to the program after a newline or carriage return character is typed, or after the first character typed if <a href="/docs/linux/man/3-el_set/">el_set</a>(3) was used to set <code>EL_UNBUFFERED</code> to non-zero.</p> <h3>Editor commands</h3>
<p>Most editor commands accept an optional argument. The argument is entered by prefixing the editor command with one or more of the editor commands <code>ed-argument-digit</code>, <code>ed-digit</code>, <code>em-universal-argument</code>, or <code>vi-zero</code>. When an argument is not provided, it defaults to 1. For most editor commands, the effect of an argument is to repeatedly execute the command that number of times.</p>
<p>When talking about a character string from a left character to a right character, the left character is included in the string, while the right character is not included.</p>
<p>If an editor command causes an error, the input character is discarded, no action occurs, and the terminal bell is rung. In case of a non-fatal error, the terminal bell is also rung, but the editor command takes effect anyway.</p>
<p>In the following list, the default key bindings are listed after each editor command.</p>
<dl> 
<dt><code>ed-argument-digit</code> (vi command: 1 to 9; emacs: Meta-0 to Meta-9)</dt> 
<dd>If in argument input mode, append the input digit to the argument being read. Otherwise, switch to argument input mode and use the input digit as the most significant digit of the argument. It is an error if the input character is not a digit or if the existing argument is already greater than a million.</dd> 
<dt><code>ed-clear-screen</code> (vi command: Ctrl-L; emacs: Ctrl-L, Ctrl-Meta-L)</dt> 
<dd>Clear the screen and display the edit buffer at the top. Ignore any argument.</dd> 
<dt><code>ed-command</code> (vi command: ‘:’; emacs: Meta-X, Meta-x)</dt> 
<dd>Read a line from the terminal bypassing the normal line editing functionality and execute that line as an <a href="/docs/linux/man/5-editrc/">editrc</a>(5edit) builtin command. If in vi command mode, also switch back to vi insert mode. Ignore any argument.</dd> 
<dt><code>ed-delete-next-char</code> (vi command: x)</dt> 
<dd>Delete the character at the cursor position. With an argument, delete that number of characters. In emacs mode, it is an error if the cursor is at the end of the edit buffer. In vi mode, the last character in the edit buffer is deleted in that case, and it is an error if the buffer is empty.</dd> 
<dt><code>ed-delete-prev-char</code> (vi command: X, Ctrl-H, BS, Ctrl-?, DEL)</dt> 
<dd>Delete the character to the left of the cursor position. With an argument, delete that number of characters. It is an error if the cursor is at the beginning of the edit buffer.</dd> 
<dt><code>ed-delete-prev-word</code> (vi: Ctrl-W; emacs: Ctrl-Meta-H, Ctrl-Meta-?)</dt> 
<dd>Move to the left to the closest beginning of a word, delete the string from that position to the cursor, and save it to the cut buffer. With an argument, delete that number of words. It is an error if the cursor is at the beginning of the edit buffer.</dd> 
<dt><code>ed-digit</code> (emacs: 0 to 9)</dt> 
<dd>If in argument input mode, append the input digit to the argument being read. Otherwise, call <code>ed-insert</code>. It is an error if the input character is not a digit or if the existing argument is already greater than a million.</dd> 
<dt><code>ed-end-of-file</code> (not bound by default)</dt> 
<dd>Discard the edit buffer and indicate end of file to the program. Ignore any argument.</dd> 
<dt><code>ed-ignore</code> (various)</dt> 
<dd>Discard the input character and do nothing.</dd> 
<dt><code>ed-insert</code> (vi input: almost all; emacs: printable characters)</dt> 
<dd>In insert mode, insert the input character left of the cursor position. In replace mode, overwrite the character at the cursor and move the cursor to the right by one character position. Accept an argument to do this repeatedly. It is an error if the input character is the NUL character (Ctrl-@). Failure to enlarge the edit buffer also results in an error.</dd> 
<dt><code>ed-kill-line</code> (vi command: D, Ctrl-K; emacs: Ctrl-K, Ctrl-U)</dt> 
<dd>Delete the string from the cursor position to the end of the line and save it to the cut buffer. Ignore any argument.</dd> 
<dt><code>ed-move-to-beg</code> (vi command: ^, Ctrl-A; emacs: Ctrl-A)</dt> 
<dd>In vi mode, move the cursor to the first non-space character in the edit buffer. In emacs mode, move the cursor to the beginning of the edit buffer. Ignore any argument. Can be used as a movement command after <code>vi_change_meta</code>, <code>vi_delete_meta</code>, or <code>vi_yank</code>.</dd> 
<dt><code>ed-move-to-end</code> (vi command: $, Ctrl-E; emacs: Ctrl-E)</dt> 
<dd>Move the cursor to the end of the edit buffer. Ignore any argument. Can be used as a movement command after <code>vi_change_meta</code>, <code>vi_delete_meta</code>, or <code>vi_yank</code>.</dd> 
<dt><code>ed-newline</code> (all modes: Ctrl-J, LF, Ctrl-M, CR)</dt> 
<dd>Append a newline character to the edit buffer and return the edit buffer to the program. Ignore any argument.</dd> 
<dt><code>ed-next-char</code> (vi command: Space, l; emacs: Ctrl-F)</dt> 
<dd>Move the cursor one character position to the right. With an argument, move by that number of characters. Can be used as a movement command after <code>vi_change_meta</code>, <code>vi_delete_meta</code>, or <code>vi_yank</code>. It is an error if the cursor is already at the end of the edit buffer.</dd> 
<dt><code>ed-next-history</code> (vi command: j, +, Ctrl-N; emacs: Ctrl-N)</dt> 
<dd>Replace the edit buffer with the next history line. That line is older than the current line. With an argument, go forward by that number of history lines. It is a non-fatal error to advance by more lines than are available.</dd> 
<dt><code>ed-next-line</code> (not bound by default)</dt> 
<dd>Move the cursor down one line. With an argument, move down by that number of lines. It is an error if the edit buffer does not contain enough newline characters to the right of the cursor position.</dd> 
<dt><code>ed-prev-char</code> (vi command: h; emacs: Ctrl-B)</dt> 
<dd>Move the cursor one character position to the left. With an argument, move by that number of characters. Can be used as a movement command after <code>vi_change_meta</code>, <code>vi_delete_meta</code>, or <code>vi_yank</code>. It is an error if the cursor is already at the beginning of the edit buffer.</dd> 
<dt><code>ed-prev-history</code> (vi command: k, -, Ctrl-P; emacs: Ctrl-P)</dt> 
<dd>Replace the edit buffer with the previous history line. That line is newer than the current line. With an argument, go back by that number of lines. It is a non-fatal error to back up by more lines than are available.</dd> 
<dt><code>ed-prev-line</code> (not bound by default)</dt> 
<dd>Move the cursor up one line. With an argument, move up by that number of lines. It is an error if the edit buffer does not contain enough newline characters to the left of the cursor position.</dd> 
<dt><code>ed-prev-word</code> (emacs: Meta-B, Meta-b)</dt> 
<dd>Move the cursor to the left to the closest beginning of a word. With an argument, repeat that number of times. Can be used as a movement command after <code>vi_change_meta</code>, <code>vi_delete_meta</code>, or <code>vi_yank</code>. It is an error if the cursor is already at the beginning of the edit buffer.</dd> 
<dt><code>ed-quoted-insert</code> (vi insert, emacs: Ctrl-V)</dt> 
<dd>Read one character from the terminal bypassing the normal line editing functionality and call <code>ed-insert</code> on it. If trying to read the character returns end of file or an error, call <code>ed-end-of-file</code> instead.</dd> 
<dt><code>ed-redisplay</code> (vi command, emacs: Ctrl-R)</dt> 
<dd>Redisplay everything. Ignore any argument.</dd> 
<dt><code>ed-search-next-history</code> (vi command: J; emacs: Meta-N, Meta-n)</dt> 
<dd>Replace the edit buffer with the next matching history entry.</dd> 
<dt><code>ed-search-prev-history</code> (vi command: K; emacs: Meta-P, Meta-p)</dt> 
<dd>Replace the edit buffer with the previous matching history entry.</dd> 
<dt><code>ed-sequence-lead-in</code> (vi cmd: O, [; emacs: Ctrl-X; both: Meta-O, Meta-[)</dt> 
<dd>Call a macro. See the section about Macros below for details.</dd> 
<dt><code>ed-start-over</code> (not bound by default)</dt> 
<dd>Discard the contents of the edit buffer and start from scratch. Ignore any argument.</dd> 
<dt><code>ed-transpose-chars</code> (emacs: Ctrl-T)</dt> 
<dd>Exchange the character at the cursor position with the one to the left of it and move the cursor to the character to the right of the two exchanged characters. Ignore any argument. It is an error if the cursor is at the beginning of the edit buffer or if the edit buffer contains less than two characters.</dd> 
<dt><code>ed-unassigned</code> (all characters not listed)</dt> 
<dd>This editor command always results in an error.</dd> 
<dt><code>em-capitol-case</code> (emacs: Meta-C, Meta-c)</dt> 
<dd>Capitalize the string from the cursor to the end of the current word. That is, if it contains at least one alphabetic character, convert the first alphabetic character to upper case, and convert all characters to the right of it to lower case. In any case, move the cursor to the next character after the end of the current word.</dd> 
<dt><code>em-copy-prev-word</code> (emacs: Ctrl-Meta-_)</dt> 
<dd>Copy the string from the beginning of the current word to the cursor and insert it to the left of the cursor. Move the cursor to the character after the inserted string. It is an error if the cursor is at the beginning of the edit buffer.</dd> 
<dt><code>em-copy-region</code> (emacs: Meta-W, Meta-w)</dt> 
<dd>Copy the string from the cursor to the mark to the cut buffer. It is an error if the mark is not set.</dd> 
<dt><code>em-delete-next-word</code> (emacs: Meta-D, Meta-d)</dt> 
<dd>Delete the string from the cursor to the end of the current word and save it to the cut buffer. It is an error if the cursor is at the end of the edit buffer.</dd> 
<dt><code>em-delete-or-list</code> (emacs: Ctrl-D, EOF)</dt> 
<dd>If the cursor is not at the end of the line, delete the character at the cursor. If the edit buffer is empty, indicate end of file to the program. It is an error if the cursor is at the end of the edit buffer and the edit buffer is not empty.</dd> 
<dt><code>em-delete-prev-char</code> (emacs: Ctrl-H, BS, Ctrl-?, DEL)</dt> 
<dd>Delete the character to the left of the cursor. It is an error if the cursor is at the beginning of the edit buffer.</dd> 
<dt><code>em-exchange-mark</code> (not bound by default)</dt> 
<dd>Exchange the cursor and the mark.</dd> 
<dt><code>em-gosmacs-transpose</code> (not bound by default)</dt> 
<dd>Exchange the two characters to the left of the cursor. It is an error if the cursor is on the first or second character of the edit buffer.</dd> 
<dt><code>em-inc-search-next</code> (not bound by default)</dt> 
<dd>Emacs incremental next search.</dd> 
<dt><code>em-inc-search-prev</code> (not bound by default)</dt> 
<dd>Emacs incremental reverse search.</dd> 
<dt><code>em-kill-line</code> (not bound by default)</dt> 
<dd>Delete the entire contents of the edit buffer and save it to the cut buffer.</dd> 
<dt><code>em-kill-region</code> (emacs: Ctrl-W)</dt> 
<dd>Delete the string from the cursor to the mark and save it to the cut buffer. It is an error if the mark is not set.</dd> 
<dt><code>em-lower-case</code> (emacs: Meta-L, Meta-l)</dt> 
<dd>Convert the characters from the cursor to the end of the current word to lower case.</dd> 
<dt><code>em-meta-next</code> (vi command, emacs: Ctrl-[, ESC)</dt> 
<dd>Set the bit 0x80 on the next character typed. Unless the resulting code point is printable, holding down the ‘Meta-’ key while typing that character is a simpler way to achieve the same effect.</dd> 
<dt><code>em-next-word</code> (Meta-F, Meta-f)</dt> 
<dd>Move the cursor to the end of the current word. Can be used as a movement command after <code>vi_change_meta</code>, <code>vi_delete_meta</code>, or <code>vi_yank</code>. It is an error if the cursor is already at the end of the edit buffer.</dd> 
<dt><code>em-set-mark</code> (emacs: Ctrl-Q, NUL)</dt> 
<dd>Set the mark at the current cursor position.</dd> 
<dt><code>em-toggle-overwrite</code> (insert)</dt> 
<dd>Switch from insert to overwrite mode or vice versa.</dd> 
<dt><code>em-universal-argument</code> (not bound by default)</dt> 
<dd>If in argument input mode, multiply the argument by 4. Otherwise, switch to argument input mode and set the argument to 4. It is an error if the existing argument is already greater than a million.</dd> 
<dt><code>em-upper-case</code> (emacs: Meta-U, Meta-u)</dt> 
<dd>Convert the characters from the cursor to the end of the current word to upper case.</dd> 
<dt><code>em-yank</code> (emacs: Ctrl-Y)</dt> 
<dd>Paste the cut buffer to the left of the cursor.</dd> 
<dt><code>vi-add</code> (vi command: a)</dt> 
<dd>Switch to vi insert mode. Unless the cursor is already at the end of the edit buffer, move it one character position to the right.</dd> 
<dt><code>vi-add-at-eol</code> (vi command: A)</dt> 
<dd>Switch to vi insert mode and move the cursor to the end of the edit buffer.</dd> 
<dt><code>vi-alias</code> (vi command: @)</dt> 
<dd>If an alias function was defined by calling the <a href="/docs/linux/man/3-el_set/">el_set</a>(3) or el_wset(3) function with the argument <code>EL_ALIAS_TEXT</code>, read one character from the terminal bypassing the normal line editing functionality, call the alias function passing the argument that was specified with <code>EL_ALIAS_TEXT</code> as the first argument and the character read, with an underscore prepended, as the second argument, and pass the string returned from the alias function to el_wpush(3). It is an error if no alias function is defined or if trying to read the character results in end of file or an error.</dd> 
<dt><code>vi-change-case</code> (vi command: ~)</dt> 
<dd>Change the case of the character at the cursor and move the cursor one character position to the right. It is an error if the cursor is already at the end of the edit buffer.</dd> 
<dt><code>vi-change-meta</code> (vi command: c)</dt> 
<dd>Delete the string from the cursor to the position specified by the following movement command and save a copy of it to the cut buffer. When given twice in a row, instead delete the whole contents of the edit buffer and save a copy of it to the cut buffer. In either case, switch to vi insert mode after that.</dd> 
<dt><code>vi-change-to-eol</code> (vi command: C)</dt> 
<dd>Delete the string from the cursor position to the end of the line and save it to the cut buffer, then switch to vi insert mode.</dd> 
<dt><code>vi-command-mode</code> (vi insert: Ctrl-[, ESC)</dt> 
<dd>Discard pending actions and arguments and switch to vi command mode. Unless the cursor is already at the beginning of the edit buffer, move it to the left by one character position.</dd> 
<dt><code>vi-comment-out</code> (vi command: #)</dt> 
<dd>Insert a ‘#’ character at the beginning of the edit buffer and return the edit buffer to the program.</dd> 
<dt><code>vi-delete-meta</code> (vi command: d)</dt> 
<dd>Delete the string from the cursor to the position specified by the following movement command and save a copy of it to the cut buffer. When given twice in a row, instead delete the whole contents of the edit buffer and save a copy of it to the cut buffer.</dd> 
<dt><code>vi-delete-prev-char</code> (vi insert: Ctrl-H, BS, Ctrl-?, DEL)</dt> 
<dd>Delete the character to the left of the cursor. It is an error if the cursor is already at the beginning of the edit buffer.</dd> 
<dt><code>vi-end-big-word</code> (vi command: E)</dt> 
<dd>Move the cursor to the end of the current space delimited word. Can be used as a movement command after <code>vi_change_meta</code>, <code>vi_delete_meta</code>, or <code>vi_yank</code>. It is an error if the cursor is already at the end of the edit buffer.</dd> 
<dt><code>vi-end-word</code> (vi command: e)</dt> 
<dd>Move the cursor to the end of the current word. Can be used as a movement command after <code>vi_change_meta</code>, <code>vi_delete_meta</code>, or <code>vi_yank</code>. It is an error if the cursor is already at the end of the edit buffer.</dd> 
<dt><code>vi-history-word</code> (vi command: _)</dt> 
<dd>Insert the first word from the most recent history entry after the cursor, move the cursor after to the character after the inserted word, and switch to vi insert mode. It is an error if there is no history entry or the most recent history entry is empty.</dd> 
<dt><code>vi-histedit</code> (vi command: v)</dt> 
<dd>Edit the buffer with the editor and return the edit buffer to the program. The editor specified by the <code>EDITOR</code> environment variable will be invoked instead of the default editor <a href="/docs/linux/man/1-vi/">vi</a>(1).</dd> 
<dt><code>vi-insert</code> (vi command: i)</dt> 
<dd>Enter insert mode.</dd> 
<dt><code>vi-insert-at-bol</code> (vi command: I)</dt> 
<dd>Move the cursor to the beginning of the edit buffer and switch to vi insert mode.</dd> 
<dt><code>vi-kill-line-prev</code> (vi: Ctrl-U)</dt> 
<dd>Delete the string from the beginning of the edit buffer to the cursor and save it to the cut buffer.</dd> 
<dt><code>vi-list-or-eof</code> (vi insert: Ctrl-D, EOF)</dt> 
<dd>If the edit buffer is empty, indicate end of file to the program. It is an error if the edit buffer is not empty.</dd> 
<dt><code>vi-match</code> (vi command: %)</dt> 
<dd>Consider opening and closing parentheses, braces, and brackets as delimiters. If the cursor is not at a delimiter, move it to the right until it gets to one, then move it to the matching delimiter. Can be used as a movement command after <code>vi_change_meta</code>, <code>vi_delete_meta</code>, or <code>vi_yank</code>. It is an error if there is no delimiter at the cursor or in the string to the right of the cursor, or if the first such delimiter has no matching delimiter.</dd> 
<dt><code>vi-next-big-word</code> (vi command: W)</dt> 
<dd>Move the cursor to the right to the beginning of the next space delimited word. Can be used as a movement command after <code>vi_change_meta</code>, <code>vi_delete_meta</code>, or <code>vi_yank</code>. It is an error if the cursor is already at the end of the edit buffer or on its last character.</dd> 
<dt><code>vi-next-char</code> (vi command: f)</dt> 
<dd>Read one character from the terminal bypassing the normal line editing functionality and move the cursor to the right to the next instance of that character in the edit buffer. Can be used as a movement command after <code>vi_change_meta</code>, <code>vi_delete_meta</code>, or <code>vi_yank</code>. If trying to read the character results in end of file or an error, call <code>ed-end-of-file</code> instead. It is an error if the character is not found searching to the right in the edit buffer.</dd> 
<dt><code>vi-next-word</code> (vi command: w)</dt> 
<dd>Move the cursor to the right to the beginning of the next word. Can be used as a movement command after <code>vi_change_meta</code>, <code>vi_delete_meta</code>, or <code>vi_yank</code>. It is an error if the cursor is already at the end of the edit buffer or on its last character.</dd> 
<dt><code>vi-paste-next</code> (vi command: p)</dt> 
<dd>Insert a copy of the cut buffer to the right of the cursor. It is an error if the cut buffer is empty.</dd> 
<dt><code>vi-paste-prev</code> (vi command: P)</dt> 
<dd>Insert a copy of the cut buffer to the left of the cursor. It is an error if the cut buffer is empty.</dd> 
<dt><code>vi-prev-big-word</code> (vi command: B)</dt> 
<dd>Move the cursor to the left to the next beginning of a space delimited word. Can be used as a movement command after <code>vi_change_meta</code>, <code>vi_delete_meta</code>, or <code>vi_yank</code>. It is an error if the cursor is already at the beginning of the edit buffer.</dd> 
<dt><code>vi-prev-char</code> (vi command: F)</dt> 
<dd>Read one character from the terminal bypassing the normal line editing functionality and move the cursor to the left to the next instance of that character in the edit buffer. Can be used as a movement command after <code>vi_change_meta</code>, <code>vi_delete_meta</code>, or <code>vi_yank</code>. If trying to read the character results in end of file or an error, call <code>ed-end-of-file</code> instead. It is an error if the character is not found searching to the left in the edit buffer.</dd> 
<dt><code>vi-prev-word</code> (vi command: b)</dt> 
<dd>Move the cursor to the left to the next beginning of a word. Can be used as a movement command after <code>vi_change_meta</code>, <code>vi_delete_meta</code>, or <code>vi_yank</code>. It is an error if the cursor is already at the beginning of the edit buffer.</dd> 
<dt><code>vi-redo</code> (vi command: ‘.’)</dt> 
<dd>Redo the last non-motion command.</dd> 
<dt><code>vi-repeat-next-char</code> (vi command: ‘;’)</dt> 
<dd>Repeat the most recent character search in the same search direction. Can be used as a movement command after <code>vi_change_meta</code>, <code>vi_delete_meta</code>, or <code>vi_yank</code>.</dd> 
<dt><code>vi-repeat-prev-char</code> (vi command: ‘,’)</dt> 
<dd>Repeat the most recent character search in the opposite search direction. Can be used as a movement command after <code>vi_change_meta</code>, <code>vi_delete_meta</code>, or <code>vi_yank</code>.</dd> 
<dt><code>vi-repeat-search-next</code> (vi command: n)</dt> 
<dd>Repeat the most recent history search in the same search direction.</dd> 
<dt><code>vi-repeat-search-prev</code> (vi command: N)</dt> 
<dd>Repeat the most recent history search in the opposite search direction.</dd> 
<dt><code>vi-replace-char</code> (vi command: r)</dt> 
<dd>Switch to vi replace mode, and automatically switch back to vi command mode after the next character typed. See <code>ed-insert</code> for a description of replace mode. It is an error if the cursor is at the end of the edit buffer.</dd> 
<dt><code>vi-replace-mode</code> (vi command: R)</dt> 
<dd>Switch to vi replace mode. This is a variant of vi insert mode; see <code>ed-insert</code> for the difference.</dd> 
<dt><code>vi-search-next</code> (vi command: ?)</dt> 
<dd>Replace the edit buffer with the next matching history entry.</dd> 
<dt><code>vi-search-prev</code> (vi command: /)</dt> 
<dd>Replace the edit buffer with the previous matching history entry.</dd> 
<dt><code>vi-substitute-char</code> (vi command: s)</dt> 
<dd>Delete the character at the cursor and switch to vi insert mode.</dd> 
<dt><code>vi-substitute-line</code> (vi command: S)</dt> 
<dd>Delete the entire contents of the edit buffer, save a copy of it in the cut buffer, and enter vi insert mode.</dd> 
<dt><code>vi-to-column</code> (vi command: |)</dt> 
<dd>Move the cursor to the column specified as the argument. Can be used as a movement command after <code>vi_change_meta</code>, <code>vi_delete_meta</code>, or <code>vi_yank</code>.</dd> 
<dt><code>vi-to-history-line</code> (vi command: G)</dt> 
<dd>Replace the edit buffer with the specified history entry.</dd> 
<dt><code>vi-to-next-char</code> (vi command: t)</dt> 
<dd>Read one character from the terminal bypassing the normal line editing functionality and move the cursor to the right to the character before the next instance of that character in the edit buffer. Can be used as a movement command after <code>vi_change_meta</code>, <code>vi_delete_meta</code>, or <code>vi_yank</code>. If trying to read the character results in end of file or an error, call <code>ed-end-of-file</code> instead. It is an error if the character is not found searching to the right in the edit buffer.</dd> 
<dt><code>vi-to-prev-char</code> (vi command: T)</dt> 
<dd>Read one character from the terminal bypassing the normal line editing functionality and move the cursor to the left to the character after the next instance of that character in the edit buffer. Can be used as a movement command after <code>vi_change_meta</code>, <code>vi_delete_meta</code>, or <code>vi_yank</code>. If trying to read the character results in end of file or an error, call <code>ed-end-of-file</code> instead. It is an error if the character is not found searching to the left in the edit buffer.</dd> 
<dt><code>vi-undo</code> (vi command: u)</dt> 
<dd>Undo the last change.</dd> 
<dt><code>vi-undo-line</code> (vi command: U)</dt> 
<dd>Undo all changes to the edit buffer.</dd> 
<dt><code>vi-yank</code> (vi command: y)</dt> 
<dd>Copy the string from the cursor to the position specified by the following movement command to the cut buffer. When given twice in a row, instead copy the whole contents of the edit buffer to the cut buffer.</dd> 
<dt><code>vi-yank-end</code> (vi command: Y)</dt> 
<dd>Copy the string from the cursor to the end of the edit buffer to the cut buffer.</dd> 
<dt><code>vi-zero</code> (vi command: 0)</dt> 
<dd>If in argument input mode, multiply the argument by ten. Otherwise, move the cursor to the beginning of the edit buffer. Can be used as a movement command after <code>vi_change_meta</code>, <code>vi_delete_meta</code>, or <code>vi_yank</code>.</dd>
</dl> <h3>Macros</h3>
<p>If an input character is bound to the editor command <code>ed-sequence-lead-in</code>, <code>editline</code> attempts to call a macro. If the input character by itself forms the name of a macro, that macro is executed. Otherwise, additional input characters are read until the string read forms the name of a macro, in which case that macro is executed, or until the string read matches the beginning of none of the existing macro names, in which case the string including the final, mismatching character is discarded and the terminal bell is rung.</p>
<p>There are two kinds of macros. Command macros execute a single editor command. Keyboard macros return a string of characters that is appended as a new line to the Input Queue.</p>
<p>The following command macros are defined by default in vi command mode and in emacs mode:</p>
<table> <tr> <td>Esc [ A, Esc O A</td> <td><code>ed-prev-history</code></td> </tr> <tr> <td>Esc [ B, Esc O B</td> <td><code>ed-next-history</code></td> </tr> <tr> <td>Esc [ C, Esc O C</td> <td><code>ed-next-char</code></td> </tr> <tr> <td>Esc [ D, Esc O D</td> <td><code>ed-prev-char</code></td> </tr> <tr> <td>Esc [ F, Esc O F</td> <td><code>ed-move-to-end</code></td> </tr> <tr> <td>Esc [ H, Esc O H</td> <td><code>ed-move-to-beg</code></td> </tr>
</table>
<p>In vi command mode, they are also defined by default without the initial escape character.</p>
<p>In addition, the <code>editline</code> library tries to bind the strings generated by the arrow keys as reported by the <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5) database to these editor commands, unless that would clobber user settings.</p>
<p>In emacs mode, the two-character string “Ctrl-X Ctrl-X” is bound to the <code>em-exchange-mark</code> editor command.</p> <h3>Input Queue</h3>
<p>The <code>editline</code> library maintains an input queue operated in FIFO mode. Whenever it needs an input character, it takes the first character from the first line of the input queue. When the queue is empty, it reads from the terminal.</p>
<p>A line can be appended to the end of the input queue in several ways:</p>
<ul> <li>By calling one of the keyboard Macros.</li> <li>By calling the editor command <code>vi-redo</code>.</li> <li>By calling the editor command <code>vi-alias</code>.</li> <li>By pressing a key in emacs incremental search mode that doesn't have a special meaning in that mode but returns to normal emacs mode.</li> <li>If an application program directly calls the functions <a href="/docs/linux/man/3-el_push/">el_push</a>(3) or el_wpush(3), it can provide additional, program-specific ways of appending to the input queue.</li>
</ul> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mg/">mg</a>(1), <a href="/docs/linux/man/1-vi/">vi</a>(1), <a href="/docs/linux/man/3-editline/">editline</a>(3edit), el_wgets(3), el_wpush(3), el_wset(3), <a href="/docs/linux/man/5-editrc/">editrc</a>(5edit)</p> <h2>HISTORY</h2>
<p>This manual page first appeared in OpenBSD 6.0 and NetBSD 8.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Ingo Schwarze &lt;<a href="mailto:schwarze@openbsd.org">schwarze@openbsd.org</a>&gt;.</p>
