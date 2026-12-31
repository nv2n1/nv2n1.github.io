---

title: "mg(1)"
name: "mg"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mg/"
description: "mg – emacs-like text editor"
---

<p><code>mg</code> – emacs-like text editor</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mg</code></td> <td>[<code>-nR</code>] [<code>-b</code> <var>file</var>] [<code>-f</code> <var>mode</var>] [<code>-u</code> <var>file</var>] [+<var>number</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mg</code> is intended to be a small, fast, and portable editor for people who can't (or don't want to) run emacs for one reason or another, or are not familiar with the <a href="/docs/linux/man/1-vi/">vi</a>(1) editor. It is compatible with emacs because there shouldn't be any reason to learn more editor types than emacs or <a href="/docs/linux/man/1-vi/">vi</a>(1).</p>
<p>The options are as follows:</p>
<dl> 
<dt>+<var>number</var></dt> 
<dd>Go to the line specified by number (do not insert a space between the ‘+’ sign and the number). If a negative number is specified, the line number counts backwards from the end of the file i.e. +-1 will be the last line of the file, +-2 will be second last, and so on.</dd> 
<dt><code>-b</code> <var>file</var></dt> 
<dd>Turn on batch mode and execute the <code>mg</code> commands found in the specified <var>file</var> and then terminate.</dd> 
<dt><code>-f</code> <var>mode</var></dt> 
<dd>Run the <var>mode</var> command for all buffers created from arguments on the command line, including the scratch buffer and all files.</dd> 
<dt><code>-n</code></dt> 
<dd>Turn off backup file generation.</dd> 
<dt><code>-R</code></dt> 
<dd>Files specified on the command line will be opened read-only.</dd> 
<dt><code>-u</code> <var>file</var></dt> 
<dd>Use <var>file</var> as the startup file, instead of the default ~/.mg.</dd>
</dl> <h2>WINDOWS AND BUFFERS</h2>
<p>When a file is loaded into <code>mg</code>, it is stored in a <i>buffer</i>. This buffer may be displayed on the screen in more than one window. At present, windows may only be split horizontally, so each window is delineated by a modeline at the bottom. If changes are made to a buffer, it will be reflected in all open windows.</p>
<p>If a file is changed outside <code>mg</code> and its buffer is about to be changed, <code>mg</code> prompts if the change should go ahead (y), not go ahead (n) or if the buffer should be reverted (r) to the latest file on disk.</p>
<p>If a buffer name begins and ends with an asterisk, the buffer is considered throwaway; i.e. the user will not be prompted to save changes when the buffer is killed.</p> <h2>POINT AND MARK</h2>
<p>The current cursor location in <code>mg</code> is called the <i>point</i> (or <i>dot</i>). It is possible to define a window-specific region of text by setting a second location, called the <i>mark</i>. The <i>region</i> is the text between point and mark inclusive. Deleting the character at the mark position leaves the mark at the point of deletion.</p>
<p>Note: The point and mark are window-specific in <code>mg</code>, not buffer-specific, as in other emacs flavours.</p> <h2>BACKUP FILES</h2>
<p>Backup files have a ‘~’ character appended to the file name and are created in the current working directory by default. Whether to create backup files or not can be toggled with the <code>make-backup-files</code> command. The backup file location can either be in the current working directory, or all backups can be moved to a ~/.mg.d directory where files retain their path name to retain uniqueness. Use the <code>backup-to-home-directory</code> command to alternate between these two locations. Further, if any application creates backup files in /tmp, these can be left with the <code>leave-tmpdir-backups</code> command.</p> <h2>TAGS</h2>
<p><code>mg</code> supports tag files created by <a href="/docs/linux/man/1-ctags/">ctags</a>(1), allowing the user to quickly locate various object definitions. Note though that emacs uses etags, not ctags.</p> <h2>CSCOPE</h2>
<p><code>mg</code> supports navigating source code using cscope. However, <code>mg</code> requires cscope and cscope-indexer executables to be present in <code>PATH</code> for it to work.</p> <h2>DEFAULT KEY BINDINGS</h2>
<p>Normal editing commands are very similar to GNU Emacs. In the following examples, C-x means Control-x, and M-x means Meta-x, where the Meta key may be either a special key on the keyboard or the ALT key; otherwise ESC followed by the key X works as well.</p>
 <dl> 
<dt>C-SPC</dt> 
<dd>set-mark-command</dd> 
<dt>C-a</dt> 
<dd>beginning-of-line</dd> 
<dt>C-b</dt> 
<dd>backward-char</dd> 
<dt>C-c s c</dt> 
<dd>cscope-find-functions-calling-this-function</dd> 
<dt>C-c s d</dt> 
<dd>cscope-find-global-definition</dd> 
<dt>C-c s e</dt> 
<dd>cscope-find-egrep-pattern</dd> 
<dt>C-c s f</dt> 
<dd>cscope-find-this-file</dd> 
<dt>C-c s i</dt> 
<dd>cscope-find-files-including-file</dd> 
<dt>C-c s n</dt> 
<dd>cscope-next-symbol</dd> 
<dt>C-c s p</dt> 
<dd>cscope-prev-symbol</dd> 
<dt>C-c s s</dt> 
<dd>cscope-find-this-symbol</dd> 
<dt>C-c s t</dt> 
<dd>cscope-find-this-text-string</dd> 
<dt>C-d</dt> 
<dd>delete-char</dd> 
<dt>C-e</dt> 
<dd>end-of-line</dd> 
<dt>C-f</dt> 
<dd>forward-char</dd> 
<dt>C-g</dt> 
<dd>keyboard-quit</dd> 
<dt>C-h C-h</dt> 
<dd>help-help</dd> 
<dt>C-h a</dt> 
<dd>apropos</dd> 
<dt>C-h b</dt> 
<dd>describe-bindings</dd> 
<dt>C-h c</dt> 
<dd>describe-key-briefly</dd> 
<dt>C-j</dt> 
<dd>newline-and-indent</dd> 
<dt>C-k</dt> 
<dd>kill-line</dd> 
<dt>C-l</dt> 
<dd>recenter</dd> 
<dt>RET</dt> 
<dd>newline</dd> 
<dt>C-n</dt> 
<dd>next-line</dd> 
<dt>C-o</dt> 
<dd>open-line</dd> 
<dt>C-p</dt> 
<dd>previous-line</dd> 
<dt>C-q</dt> 
<dd>quoted-insert</dd> 
<dt>C-r</dt> 
<dd>isearch-backward</dd> 
<dt>C-s</dt> 
<dd>isearch-forward</dd> 
<dt>C-t</dt> 
<dd>transpose-chars</dd> 
<dt>C-u</dt> 
<dd>universal-argument</dd> 
<dt>C-v</dt> 
<dd>scroll-up</dd> 
<dt>C-w</dt> 
<dd>kill-region</dd> 
<dt>C-x C-b</dt> 
<dd>list-buffers</dd> 
<dt>C-x C-c</dt> 
<dd>save-buffers-kill-emacs</dd> 
<dt>C-x C-f</dt> 
<dd>find-file</dd> 
<dt>C-x C-j</dt> 
<dd>dired-jump</dd> 
<dt>C-x C-g</dt> 
<dd>keyboard-quit</dd> 
<dt>C-x C-l</dt> 
<dd>downcase-region</dd> 
<dt>C-x C-o</dt> 
<dd>delete-blank-lines</dd> 
<dt>C-x C-q</dt> 
<dd>toggle-read-only</dd> 
<dt>C-x C-r</dt> 
<dd>find-file-read-only</dd> 
<dt>C-x C-s</dt> 
<dd>save-buffer</dd> 
<dt>C-x C-u</dt> 
<dd>upcase-region</dd> 
<dt>C-x C-v</dt> 
<dd>find-alternate-file</dd> 
<dt>C-x C-w</dt> 
<dd>write-file</dd> 
<dt>C-x C-x</dt> 
<dd>exchange-point-and-mark</dd> 
<dt>C-x (</dt> 
<dd>start-kbd-macro</dd> 
<dt>C-x )</dt> 
<dd>end-kbd-macro</dd> 
<dt>C-x 0</dt> 
<dd>delete-window</dd> 
<dt>C-x 1</dt> 
<dd>delete-other-windows</dd> 
<dt>C-x 2</dt> 
<dd>split-window-vertically</dd> 
<dt>C-x 4 C-f</dt> 
<dd>find-file-other-window</dd> 
<dt>C-x 4 C-g</dt> 
<dd>keyboard-quit</dd> 
<dt>C-x 4 b</dt> 
<dd>switch-to-buffer-other-window</dd> 
<dt>C-x 4 f</dt> 
<dd>find-file-other-window</dd> 
<dt>C-x =</dt> 
<dd>what-cursor-position</dd> 
<dt>C-x ^</dt> 
<dd>enlarge-window</dd> 
<dt>C-x `</dt> 
<dd>next-error</dd> 
<dt>C-x b</dt> 
<dd>switch-to-buffer</dd> 
<dt>C-x d</dt> 
<dd>dired</dd> 
<dt>C-x e</dt> 
<dd>call-last-kbd-macro</dd> 
<dt>C-x f</dt> 
<dd>set-fill-column</dd> 
<dt>C-x g</dt> 
<dd>goto-line</dd> 
<dt>C-x h</dt> 
<dd>mark-whole-buffer</dd> 
<dt>C-x i</dt> 
<dd>insert-file</dd> 
<dt>C-x k</dt> 
<dd>kill-buffer</dd> 
<dt>C-x n</dt> 
<dd>other-window</dd> 
<dt>C-x o</dt> 
<dd>other-window</dd> 
<dt>C-x p</dt> 
<dd>previous-window</dd> 
<dt>C-x s</dt> 
<dd>save-some-buffers</dd> 
<dt>C-x u</dt> 
<dd>undo</dd> 
<dt>C-y</dt> 
<dd>yank</dd> 
<dt>C-z</dt> 
<dd>suspend-emacs</dd> 
<dt>M-C-v</dt> 
<dd>scroll-other-window</dd> 
<dt>M-SPC</dt> 
<dd>just-one-space</dd> 
<dt>M-!</dt> 
<dd>shell-command</dd> 
<dt>M-.</dt> 
<dd>find-tag</dd> 
<dt>M-*</dt> 
<dd>pop-tag-mark</dd> 
<dt>M-%</dt> 
<dd>query-replace</dd> 
<dt>M-&lt;</dt> 
<dd>beginning-of-buffer</dd> 
<dt>M-&gt;</dt> 
<dd>end-of-buffer</dd> 
<dt>M-\</dt> 
<dd>delete-horizontal-space</dd> 
<dt>M-^</dt> 
<dd>join-line</dd> 
<dt>M-b</dt> 
<dd>backward-word</dd> 
<dt>M-c</dt> 
<dd>capitalize-word</dd> 
<dt>M-d</dt> 
<dd>kill-word</dd> 
<dt>M-f</dt> 
<dd>forward-word</dd> 
<dt>M-h</dt> 
<dd>mark-paragraph</dd> 
<dt>M-l</dt> 
<dd>downcase-word</dd> 
<dt>M-m</dt> 
<dd>back-to-indentation</dd> 
<dt>M-q</dt> 
<dd>fill-paragraph</dd> 
<dt>M-r</dt> 
<dd>search-backward</dd> 
<dt>M-s</dt> 
<dd>search-forward</dd> 
<dt>M-t</dt> 
<dd>transpose-words</dd> 
<dt>M-u</dt> 
<dd>upcase-word</dd> 
<dt>M-v</dt> 
<dd>scroll-down</dd> 
<dt>M-w</dt> 
<dd>copy-region-as-kill</dd> 
<dt>M-x</dt> 
<dd>execute-extended-command</dd> 
<dt>M-z</dt> 
<dd>zap-to-char</dd> 
<dt>M-{</dt> 
<dd>backward-paragraph</dd> 
<dt>M-|</dt> 
<dd>shell-command-on-region</dd> 
<dt>M-}</dt> 
<dd>forward-paragraph</dd> 
<dt>M-~</dt> 
<dd>not-modified</dd> 
<dt>M-DEL</dt> 
<dd>backward-kill-word</dd> 
<dt>C-_</dt> 
<dd>undo</dd> 
<dt>)</dt> 
<dd>blink-and-insert</dd> 
<dt>DEL</dt> 
<dd>delete-backward-char</dd>
</dl> <p>For a complete description of <code>mg</code> commands, see MG COMMANDS. To see the active keybindings at any time, type “M-x describe-bindings”.</p> <h2>MG COMMANDS</h2>
<p>Commands are invoked by “M-x”, or by binding to a key. Many commands take an optional numerical parameter, <var>n</var>. This parameter is set either by M-&lt;n&gt; (where <var>n</var> is the numerical argument) before the command, or by one or more invocations of the universal argument, usually bound to C-u. When invoked in this manner, the value of the numeric parameter to be passed is displayed in the minibuffer before the M-x. One common use of the parameter is in mode toggles (e.g. make-backup-files). If no parameter is supplied, the mode is toggled to its alternate state. If a positive parameter is supplied, the mode is forced to on. Otherwise, it is forced to off.</p>
<dl> 
<dt><code>apropos</code></dt> 
<dd>Help Apropos. Prompt the user for a string, open the *help* buffer, and list all <code>mg</code> commands that contain that string.</dd> 
<dt><code>audible-bell</code></dt> 
<dd>Toggle the audible system bell.</dd> 
<dt><code>auto-execute</code></dt> 
<dd>Register an auto-execute hook; that is, specify a filename pattern (conforming to the shell's filename globbing rules) and an associated function to execute when a file matching the specified pattern is read into a buffer.</dd> 
<dt><code>auto-fill-mode</code></dt> 
<dd>Toggle auto-fill mode (sometimes called mail-mode) in the current buffer, where text inserted past the fill column is automatically wrapped to a new line. Can be set globally with <code>set-default-mode</code>.</dd> 
<dt><code>auto-indent-mode</code></dt> 
<dd>Toggle indent mode in the current buffer, where indentation is preserved after a newline. Can be set globally with <code>set-default-mode</code>.</dd> 
<dt><code>back-to-indentation</code></dt> 
<dd>Move the dot to the first non-whitespace character on the current line.</dd> 
<dt><code>backup-to-home-directory</code></dt> 
<dd>Save backup copies to a ~/.mg.d directory instead of working directory. Requires <code>make-backup-files</code> to be on.</dd> 
<dt><code>backward-char</code></dt> 
<dd>Move cursor backwards one character.</dd> 
<dt><code>backward-kill-word</code></dt> 
<dd>Kill text backwards by <var>n</var> words.</dd> 
<dt><code>backward-paragraph</code></dt> 
<dd>Move cursor backwards <var>n</var> paragraphs. Paragraphs are delimited by &lt;NL&gt;&lt;NL&gt; or &lt;NL&gt;&lt;TAB&gt; or &lt;NL&gt;&lt;SPACE&gt;.</dd> 
<dt><code>backward-word</code></dt> 
<dd>Move cursor backwards by the specified number of words.</dd> 
<dt><code>beginning-of-buffer</code></dt> 
<dd>Move cursor to the top of the buffer. If set, keep mark's position, otherwise set at current position. A numeric argument <var>n</var> will move n/10th of the way from the top.</dd> 
<dt><code>beginning-of-line</code></dt> 
<dd>Move cursor to the beginning of the line.</dd> 
<dt><code>blink-and-insert</code></dt> 
<dd>Self-insert a character, then search backwards and blink its matching delimiter. For delimiters other than parenthesis, brackets, and braces, the character itself is used as its own match. Can be used in the startup file with the <code>global-set-key</code> command.</dd> 
<dt><code>bsmap-mode</code></dt> 
<dd>Toggle bsmap mode, where DEL and C-h are swapped.</dd> 
<dt><code>c-mode</code></dt> 
<dd>Toggle a KNF-compliant mode for editing C program files.</dd> 
<dt><code>call-last-kbd-macro</code></dt> 
<dd>Invoke the keyboard macro.</dd> 
<dt><code>capitalize-word</code></dt> 
<dd>Capitalize <var>n</var> words; i.e. convert the first character of the word to upper case, and subsequent letters to lower case.</dd> 
<dt><code>cd</code></dt> 
<dd>Change the global working directory. See also <code>global-wd-mode</code>.</dd> 
<dt><code>column-number-mode</code></dt> 
<dd>Toggle whether the column number is displayed in the modeline.</dd> 
<dt><code>copy-region-as-kill</code></dt> 
<dd>Copy all of the characters in the region to the kill buffer, clearing the mark afterwards. This is a bit like a <code>kill-region</code> followed by a <code>yank</code>.</dd> 
<dt><code>count-matches</code></dt> 
<dd>Count the number of lines matching the supplied regular expression.</dd> 
<dt><code>count-non-matches</code></dt> 
<dd>Count the number of lines not matching the supplied regular expression.</dd> 
<dt><code>cscope-find-this-symbol</code></dt> 
<dd>List the matches for the given symbol.</dd> 
<dt><code>cscope-find-global-definition</code></dt> 
<dd>List global definitions for the given literal.</dd> 
<dt><code>cscope-find-called-functions</code></dt> 
<dd>List functions called from the given function.</dd> 
<dt><code>cscope-find-functions-calling-this-function</code></dt> 
<dd>List functions calling the given function.</dd> 
<dt><code>cscope-find-this-text-string</code></dt> 
<dd>List locations matching the given text string.</dd> 
<dt><code>cscope-find-egrep-pattern</code></dt> 
<dd>List locations matching the given extended regular expression pattern.</dd> 
<dt><code>cscope-find-this-file</code></dt> 
<dd>List filenames matching the given filename.</dd> 
<dt><code>cscope-find-files-including-file</code></dt> 
<dd>List files that #include the given filename.</dd> 
<dt><code>cscope-next-symbol</code></dt> 
<dd>Navigate to the next match.</dd> 
<dt><code>cscope-prev-symbol</code></dt> 
<dd>Navigate to the previous match.</dd> 
<dt><code>cscope-next-file</code></dt> 
<dd>Navigate to the next file.</dd> 
<dt><code>cscope-prev-file</code></dt> 
<dd>Navigate to the previous file.</dd> 
<dt><code>cscope-create-list-of-files-to-index</code></dt> 
<dd>Create cscope's List and Index in the given directory.</dd> 
<dt><code>define-key</code></dt> 
<dd>Prompts the user for a named keymap (mode), a key, and an <code>mg</code> command, then creates a keybinding in the appropriate map.</dd> 
<dt><code>delete-backward-char</code></dt> 
<dd>Delete backwards <var>n</var> characters. Like <code>delete-char</code>, this actually does a kill if presented with an argument.</dd> 
<dt><code>delete-blank-lines</code></dt> 
<dd>Delete blank lines around dot. If dot is sitting on a blank line, this command deletes all the blank lines above and below the current line. Otherwise, it deletes all of the blank lines after the current line.</dd> 
<dt><code>delete-char</code></dt> 
<dd>Delete <var>n</var> characters forward. If any argument is present, it kills rather than deletes, saving the result in the kill buffer.</dd> 
<dt><code>delete-horizontal-space</code></dt> 
<dd>Delete any whitespace around the dot.</dd> 
<dt><code>delete-leading-space</code></dt> 
<dd>Delete leading whitespace on the current line.</dd> 
<dt><code>delete-trailing-space</code></dt> 
<dd>Delete trailing whitespace on the current line.</dd> 
<dt><code>delete-matching-lines</code></dt> 
<dd>Delete all lines after dot that contain a string matching the supplied regular expression.</dd> 
<dt><code>delete-non-matching-lines</code></dt> 
<dd>Delete all lines after dot that don't contain a string matching the supplied regular expression.</dd> 
<dt><code>delete-other-windows</code></dt> 
<dd>Make the current window the only window visible on the screen.</dd> 
<dt><code>delete-window</code></dt> 
<dd>Delete current window.</dd> 
<dt><code>describe-bindings</code></dt> 
<dd>List all global and local keybindings, putting the result in the *help* buffer.</dd> 
<dt><code>describe-key-briefly</code></dt> 
<dd>Read a key from the keyboard, and look it up in the keymap. Display the name of the function currently bound to the key.</dd> 
<dt><code>diff-buffer-with-file</code></dt> 
<dd>View the differences between buffer and its associated file.</dd> 
<dt><code>digit-argument</code></dt> 
<dd>Process a numerical argument for keyboard-invoked functions.</dd> 
<dt><code>dired-jump</code></dt> 
<dd>Open a dired buffer containing the current buffer's directory location.</dd> 
<dt><code>downcase-region</code></dt> 
<dd>Set all characters in the region to lower case.</dd> 
<dt><code>downcase-word</code></dt> 
<dd>Set characters to lower case, starting at the dot, and ending <var>n</var> words away.</dd> 
<dt><code>emacs-version</code></dt> 
<dd>Return an <code>mg</code> version string.</dd> 
<dt><code>end-kbd-macro</code></dt> 
<dd>Stop defining a keyboard macro.</dd> 
<dt><code>end-of-buffer</code></dt> 
<dd>Move cursor to the end of the buffer. If set, keep mark's position, otherwise set at current position. A numeric argument <var>n</var> will move n/10th of the way from the end.</dd> 
<dt><code>end-of-line</code></dt> 
<dd>Move cursor to the end of the line.</dd> 
<dt><code>enlarge-window</code></dt> 
<dd>Enlarge the current window by shrinking either the window above or below it.</dd> 
<dt><code>eval-current-buffer</code></dt> 
<dd>Evaluate the current buffer as a series of <code>mg</code> commands. Useful for testing <code>mg</code> startup files.</dd> 
<dt><code>eval-expression</code></dt> 
<dd>Get one line from the user, and run it. Useful for testing expressions in <code>mg</code> startup files.</dd> 
<dt><code>exchange-point-and-mark</code></dt> 
<dd>Swap the values of &quot;dot&quot; and &quot;mark&quot; in the current window. Return an error if no mark is set.</dd> 
<dt><code>execute-extended-command</code></dt> 
<dd>Invoke an extended command; i.e. M-x. Call the message line routine to read in the command name and apply autocompletion to it. When it comes back, look the name up in the symbol table and run the command if it is found, passing arguments as necessary. Print an error if there is anything wrong.</dd> 
<dt><code>fill-paragraph</code></dt> 
<dd>Justify a paragraph, wrapping text at the current fill column.</dd> 
<dt><code>find-file</code></dt> 
<dd>Select a file for editing. First check if the file can be found in another buffer; if it is there, just switch to that buffer. If the file cannot be found, create a new buffer, read in the file from disk, and switch to the new buffer.</dd> 
<dt><code>find-file-read-only</code></dt> 
<dd>Same as <code>find-file</code>, except the new buffer is set to read-only.</dd> 
<dt><code>find-alternate-file</code></dt> 
<dd>Replace the current file with an alternate one. Semantics for finding the replacement file are the same as <code>find-file</code>, except the current buffer is killed before the switch. If the kill fails, or is aborted, revert to the original file.</dd> 
<dt><code>find-file-other-window</code></dt> 
<dd>Opens the specified file in a second buffer. Splits the current window if necessary.</dd> 
<dt><code>find-tag</code></dt> 
<dd>Jump to definition of tag at dot.</dd> 
<dt><code>forward-char</code></dt> 
<dd>Move cursor forwards (or backwards, if <var>n</var> is negative) <var>n</var> characters. Returns an error if the end of buffer is reached.</dd> 
<dt><code>forward-paragraph</code></dt> 
<dd>Move forward <var>n</var> paragraphs. Paragraphs are delimited by &lt;NL&gt;&lt;NL&gt; or &lt;NL&gt;&lt;TAB&gt; or &lt;NL&gt;&lt;SPACE&gt;.</dd> 
<dt><code>forward-word</code></dt> 
<dd>Move the cursor forward by the specified number of words.</dd> 
<dt><code>global-set-key</code></dt> 
<dd>Bind a key in the global (fundamental) key map.</dd> 
<dt><code>global-unset-key</code></dt> 
<dd>Unbind a key from the global (fundamental) key map; i.e. set it to 'rescan'.</dd> 
<dt><code>global-wd-mode</code></dt> 
<dd>Toggle global working-directory mode. When enabled, <code>mg</code> defaults to opening files (and executing commands like <code>compile</code> and <code>grep</code>) relative to the global working directory. When disabled, a working directory is set for each buffer.</dd> 
<dt><code>goto-line</code></dt> 
<dd>Go to a specific line. If an argument is present, then it is the line number, else prompt for a line number to use.</dd> 
<dt><code>help-help</code></dt> 
<dd>Prompts for one of (a)propos, (b)indings, des(c)ribe key briefly.</dd> 
<dt><code>insert</code></dt> 
<dd>Insert a string, mainly for use from macros.</dd> 
<dt><code>insert-buffer</code></dt> 
<dd>Insert the contents of another buffer at dot.</dd> 
<dt><code>insert-file</code></dt> 
<dd>Insert a file into the current buffer at dot.</dd> 
<dt><code>insert-with-wrap</code></dt> 
<dd>Insert the bound character with word wrap. Check to see if we're past the fill column, and if so, justify this line.</dd> 
<dt><code>isearch-backward</code></dt> 
<dd>Use incremental searching, initially in the reverse direction. isearch ignores any explicit arguments. If invoked during macro definition or evaluation, the non-incremental <code>search-backward</code> is invoked instead.</dd> 
<dt><code>isearch-forward</code></dt> 
<dd>Use incremental searching, initially in the forward direction. isearch ignores any explicit arguments. If invoked during macro definition or evaluation, the non-incremental <code>search-forward</code> is invoked instead.</dd> 
<dt><code>join-line</code></dt> 
<dd>Join the current line to the previous. If called with an argument, join the next line to the current one.</dd> 
<dt><code>just-one-space</code></dt> 
<dd>Delete any whitespace around dot, then insert a space.</dd> 
<dt><code>keyboard-quit</code></dt> 
<dd>Abort the current action.</dd> 
<dt><code>kill-buffer</code></dt> 
<dd>Dispose of a buffer, by name. If the buffer name does not start and end with an asterisk, prompt the user if the buffer has been changed.</dd> 
<dt><code>kill-line</code></dt> 
<dd>Kill line. If called without an argument, it kills from dot to the end of the line, unless it is at the end of the line, when it kills the newline. If called with an argument of 0, it kills from the start of the line to dot. If called with a positive argument, it kills from dot forward over that number of newlines. If called with a negative argument it kills any text before dot on the current line, then it kills back abs(n) lines.</dd> 
<dt><code>kill-paragraph</code></dt> 
<dd>Delete <var>n</var> paragraphs starting with the current one.</dd> 
<dt><code>kill-region</code></dt> 
<dd>Kill the currently defined region.</dd> 
<dt><code>kill-word</code></dt> 
<dd>Delete forward <var>n</var> words.</dd> 
<dt><code>leave-tmpdir-backups</code></dt> 
<dd>Modifies the behaviour of <code>backup-to-home-directory</code>. Backup files that would normally reside in /tmp are left there and not moved to the ~/.mg.d directory.</dd> 
<dt><code>line-number-mode</code></dt> 
<dd>Toggle whether the line number is displayed in the modeline.</dd> 
<dt><code>list-buffers</code></dt> 
<dd>Display the list of available buffers. The first column in the output indicates which buffer is active with a '&gt;' character. The second column indicates which buffers are modified. The third column indicates which buffers are read-only. The remaining columns are self-explanatory.</dd> 
<dt><code>load</code></dt> 
<dd>Prompt the user for a filename, and then execute commands from that file.</dd> 
<dt><code>local-set-key</code></dt> 
<dd>Bind a key mapping in the local (topmost) mode.</dd> 
<dt><code>local-unset-key</code></dt> 
<dd>Unbind a key mapping in the local (topmost) mode.</dd> 
<dt><code>make-backup-files</code></dt> 
<dd>Toggle generation of backup files. Enabled by default.</dd> 
<dt><code>make-directory</code></dt> 
<dd>Prompt the user for a path or directory name which is then created.</dd> 
<dt><code>mark-paragraph</code></dt> 
<dd>Mark <var>n</var> paragraphs.</dd> 
<dt><code>mark-whole-buffer</code></dt> 
<dd>Marks whole buffer as a region by putting dot at the beginning and mark at the end of buffer.</dd> 
<dt><code>meta-key-mode</code></dt> 
<dd>When disabled, the meta key can be used to insert extended-ascii (8-bit) characters. When enabled, the meta key acts as usual.</dd> 
<dt><code>negative-argument</code></dt> 
<dd>Process a negative argument for keyboard-invoked functions.</dd> 
<dt><code>newline</code></dt> 
<dd>Insert a newline into the current buffer.</dd> 
<dt><code>newline-and-indent</code></dt> 
<dd>Insert a newline, then enough tabs and spaces to duplicate the indentation of the previous line, respecting <code>no-tab-mode</code> and the buffer tab width.</dd> 
<dt><code>next-line</code></dt> 
<dd>Move forward <var>n</var> lines.</dd> 
<dt><code>no-tab-mode</code></dt> 
<dd>Toggle notab mode. In this mode, spaces are inserted rather than tabs. Can be set globally with <code>set-default-mode</code>.</dd> 
<dt><code>not-modified</code></dt> 
<dd>Turn off the modified flag in the current buffer.</dd> 
<dt><code>open-line</code></dt> 
<dd>Open up some blank space. Essentially, insert <var>n</var> newlines, then back up over them.</dd> 
<dt><code>other-window</code></dt> 
<dd>The command to make the next (down the screen) window the current window. There are no real errors, although the command does nothing if there is only 1 window on the screen.</dd> 
<dt><code>overwrite-mode</code></dt> 
<dd>Toggle overwrite mode in the current buffer, where typing overwrites existing characters rather than inserting them. Can be set globally with <code>set-default-mode</code>.</dd> 
<dt><code>prefix-region</code></dt> 
<dd>Inserts a prefix string before each line of a region. The prefix string is settable by using <code>set-prefix-string</code> or by invoking this command with a prefix argument.</dd> 
<dt><code>previous-line</code></dt> 
<dd>Move backwards <var>n</var> lines.</dd> 
<dt><code>previous-window</code></dt> 
<dd>This command makes the previous (up the screen) window the current window. There are no errors, although the command does not do a lot if there is only 1 window.</dd> 
<dt><code>pop-tag-mark</code></dt> 
<dd>Return to position where find-tag was previously invoked.</dd> 
<dt><code>push-shell</code></dt> 
<dd>Suspend <code>mg</code> and switch to alternate screen, if available.</dd> 
<dt><code>pwd</code></dt> 
<dd>Display current (global) working directory in the status area.</dd> 
<dt><code>query-replace</code></dt> 
<dd>Query Replace. Search and replace strings selectively, prompting after each match.</dd> 
<dt><code>replace-regexp</code></dt> 
<dd>Replace regular expression globally without individual prompting.</dd> 
<dt><code>replace-string</code></dt> 
<dd>Replace string globally without individual prompting.</dd> 
<dt><code>query-replace-regexp</code></dt> 
<dd>Replace strings selectively. Does a search and replace operation using regular expressions for both patterns.</dd> 
<dt><code>quoted-insert</code></dt> 
<dd>Insert the next character verbatim into the current buffer; i.e. ignore any function bound to that key.</dd> 
<dt><code>re-search-again</code></dt> 
<dd>Perform a regular expression search again, using the same search string and direction as the last search command.</dd> 
<dt><code>re-search-backward</code></dt> 
<dd>Search backwards using a regular expression. Get a search string from the user, and search, starting at dot and proceeding toward the front of the buffer. If found, dot is left pointing at the first character of the pattern [the last character that was matched].</dd> 
<dt><code>re-search-forward</code></dt> 
<dd>Search forward using a regular expression. Get a search string from the user and search for it starting at dot. If found, move dot to just after the matched characters. display does all the hard stuff. If not found, it just prints a message.</dd> 
<dt><code>recenter</code></dt> 
<dd>Reposition dot in the current window. By default, the dot is centered. If given a positive argument (n), the display is repositioned to line n. If <var>n</var> is negative, it is that line from the bottom.</dd> 
<dt><code>redraw-display</code></dt> 
<dd>Refresh the display. Recomputes all window sizes in case something has changed.</dd> 
<dt><code>revert-buffer</code></dt> 
<dd>Revert the current buffer to the latest file on disk.</dd> 
<dt><code>save-buffer</code></dt> 
<dd>Save the contents of the current buffer if it has been changed, optionally creating a backup copy.</dd> 
<dt><code>save-buffers-kill-emacs</code></dt> 
<dd>Offer to save modified buffers and quit <code>mg</code>.</dd> 
<dt><code>save-some-buffers</code></dt> 
<dd>Look through the list of buffers, offering to save any buffer that has been changed. Buffers that are not associated with files (such as *scratch*, *grep*, *compile*) are ignored.</dd> 
<dt><code>scroll-down</code></dt> 
<dd>Scroll backwards <var>n</var> pages. A two-line overlap between pages is assumed. If given a repeat argument, scrolls back lines, not pages.</dd> 
<dt><code>scroll-one-line-down</code></dt> 
<dd>Scroll the display down <var>n</var> lines without changing the cursor position.</dd> 
<dt><code>scroll-one-line-up</code></dt> 
<dd>Scroll the display <var>n</var> lines up without moving the cursor position.</dd> 
<dt><code>scroll-other-window</code></dt> 
<dd>Scroll the next window in the window list window forward <var>n</var> pages.</dd> 
<dt><code>scroll-up</code></dt> 
<dd>Scroll forward one page. A two-line overlap between pages is assumed. If given a repeat argument, scrolls back lines, not pages.</dd> 
<dt><code>search-again</code></dt> 
<dd>Search again, using the same search string and direction as the last search command.</dd> 
<dt><code>search-backward</code></dt> 
<dd>Reverse search. Get a search string from the user, and search, starting at dot and proceeding toward the front of the buffer. If found, dot is left pointing at the first character of the pattern (the last character that was matched).</dd> 
<dt><code>search-forward</code></dt> 
<dd>Search forward. Get a search string from the user, and search for it starting at dot. If found, dot gets moved to just after the matched characters, if not found, print a message.</dd> 
<dt><code>self-insert-command</code></dt> 
<dd>Insert a character.</dd> 
<dt><code>sentence-end-double-space</code></dt> 
<dd>Toggle double or single spaces for end of sentences. Double is the default. Currently only affects fill-paragraph.</dd> 
<dt><code>set-case-fold-search</code></dt> 
<dd>Set case-fold searching, causing case not to matter in regular expression searches. This is the default.</dd> 
<dt><code>set-case-replace</code></dt> 
<dd>Preserve the case of the replaced string. This is the default.</dd> 
<dt><code>set-default-mode</code></dt> 
<dd>Append the supplied mode to the list of default modes used by subsequent buffer creation. Built in modes include: fill, indent, notab and overwrite.</dd> 
<dt><code>set-fill-column</code></dt> 
<dd>Prompt the user for a fill column. Used by <code>auto-fill-mode</code>.</dd> 
<dt><code>set-mark-command</code></dt> 
<dd>Sets the mark in the current window to the current dot location.</dd> 
<dt><code>set-prefix-string</code></dt> 
<dd>Sets the prefix string to be used by the <code>prefix-region</code> command.</dd> 
<dt><code>set-tab-width</code></dt> 
<dd>Set the tab width for the current buffer, or the default for new buffers if called with a prefix argument or from the startup file.</dd> 
<dt><code>shell-command</code></dt> 
<dd>Execute external command from mini-buffer. With a universal argument it inserts the command output into the current buffer.</dd> 
<dt><code>shell-command-on-region</code></dt> 
<dd>Provide the text in region to the shell command as input. With a universal argument it replaces the region with the command output.</dd> 
<dt><code>shrink-window</code></dt> 
<dd>Shrink current window by one line. The window immediately below is expanded to pick up the slack. If only one window is present, this command has no effect.</dd> 
<dt><code>space-to-tabstop</code></dt> 
<dd>Insert enough spaces to reach the next tab-stop position. By default, tab-stops occur every 8 characters.</dd> 
<dt><code>split-window-vertically</code></dt> 
<dd>Split the current window. A window smaller than 3 lines cannot be split.</dd> 
<dt><code>start-kbd-macro</code></dt> 
<dd>Start defining a keyboard macro. Macro definition is ended by invoking end-kbd-macro.</dd> 
<dt><code>suspend-emacs</code></dt> 
<dd>Suspend <code>mg</code> and switch back to alternate screen, if in use.</dd> 
<dt><code>switch-to-buffer</code></dt> 
<dd>Prompt and switch to a new buffer in the current window.</dd> 
<dt><code>switch-to-buffer-other-window</code></dt> 
<dd>Switch to buffer in another window.</dd> 
<dt><code>toggle-read-only</code></dt> 
<dd>Toggle the read-only flag on the current buffer.</dd> 
<dt><code>toggle-read-only-all</code></dt> 
<dd>Toggle the read-only flag on all non-ephemeral buffers. A simple toggle that switches a global read-only flag either on or off.</dd> 
<dt><code>transpose-chars</code></dt> 
<dd>Transpose the two characters in front of and under dot, then move forward one character. Treat newline characters the same as any other.</dd> 
<dt><code>transpose-paragraphs</code></dt> 
<dd>Transpose adjacent paragraphs. If multiple iterations are requested, the current paragraph will be moved <var>n</var> paragraphs forward.</dd> 
<dt><code>transpose-words</code></dt> 
<dd>Transpose adjacent words.</dd> 
<dt><code>undo</code></dt> 
<dd>Undo the most recent action. If invoked again without an intervening command, move the undo pointer to the previous action and undo it.</dd> 
<dt><code>undo-boundary</code></dt> 
<dd>Add an undo boundary. This is not usually done interactively.</dd> 
<dt><code>undo-boundary-toggle</code></dt> 
<dd>Toggle whether undo boundaries are generated. Undo boundaries are often disabled before operations that should be considered atomically undoable.</dd> 
<dt><code>undo-enable</code></dt> 
<dd>Toggle whether undo information is kept.</dd> 
<dt><code>undo-list</code></dt> 
<dd>Show the undo records for the current buffer in a new buffer.</dd> 
<dt><code>universal-argument</code></dt> 
<dd>Repeat the next command 4 times. Usually bound to C-u. This command may be stacked; e.g. C-u C-u C-f moves the cursor forward 16 characters.</dd> 
<dt><code>upcase-region</code></dt> 
<dd>Upper case region. Change all of the lower case characters in the region to upper case.</dd> 
<dt><code>upcase-word</code></dt> 
<dd>Move the cursor forward by the specified number of words. As it moves, convert any characters to upper case.</dd> 
<dt><code>visible-bell</code></dt> 
<dd>Toggle the visible bell. If this toggle is on, the modeline will flash.</dd> 
<dt><code>visit-tags-table</code></dt> 
<dd>Load tags file to be used for subsequent <code>find-tag</code>.</dd> 
<dt><code>what-cursor-position</code></dt> 
<dd>Display a bunch of useful information about the current location of dot. The character under the cursor (in octal), the current line, row, and column, and approximate position of the cursor in the file (as a percentage) is displayed. The column position assumes an infinite position display; it does not truncate just because the screen does.</dd> 
<dt><code>write-file</code></dt> 
<dd>Ask for a file name and write the contents of the current buffer to that file. Update the remembered file name and clear the buffer changed flag.</dd> 
<dt><code>yank</code></dt> 
<dd>Yank text from <code>kill-buffer</code>. Unlike emacs, the <code>mg</code> kill buffer consists only of the most recent kill. It is not a ring.</dd> 
<dt><code>zap-to-char</code></dt> 
<dd>Ask for a character and delete text from the current cursor position until the next instance of that character, including it.</dd> 
<dt><code>zap-up-to-char</code></dt> 
<dd>Like <code>zap-to-char</code> but doesn't delete the target character.</dd>
</dl> <h2>MG DIRED KEY BINDINGS</h2>
<p>Specific key bindings are available in dired mode.</p>
 <dl> 
<dt>DEL</dt> 
<dd>dired-unmark-backward</dd> 
<dt>RET, e, f and C-m</dt> 
<dd>dired-find-file</dd> 
<dt>SPC, n</dt> 
<dd>dired-next-line</dd> 
<dt>!</dt> 
<dd>dired-shell-command</dd> 
<dt>+</dt> 
<dd>dired-create-directory</dd> 
<dt>^</dt> 
<dd>dired-up-directory</dd> 
<dt>a</dt> 
<dd>dired-find-alternate-file</dd> 
<dt>c</dt> 
<dd>dired-do-copy</dd> 
<dt>d and C-d</dt> 
<dd>dired-flag-file-deletion</dd> 
<dt>g</dt> 
<dd>dired-revert</dd> 
<dt>j</dt> 
<dd>dired-goto-file</dd> 
<dt>o</dt> 
<dd>dired-find-file-other-window</dd> 
<dt>p</dt> 
<dd>dired-previous-line</dd> 
<dt>q</dt> 
<dd>quit-window</dd> 
<dt>r</dt> 
<dd>dired-do-rename</dd> 
<dt>u</dt> 
<dd>dired-unmark</dd> 
<dt>x</dt> 
<dd>dired-do-flagged-delete</dd> 
<dt>C-v</dt> 
<dd>dired-scroll-down</dd> 
<dt>M-v</dt> 
<dd>dired-scroll-up</dd>
</dl> <h2>MG DIRED COMMANDS</h2>
<p>The following are a list of the commands specific to dired mode:</p>
<dl> 
<dt><code>dired-create-directory</code></dt> 
<dd>Create a directory.</dd> 
<dt><code>dired-do-copy</code></dt> 
<dd>Copy the file listed on the current line of the dired buffer.</dd> 
<dt><code>dired-do-flagged-delete</code></dt> 
<dd>Delete the files that have been flagged for deletion.</dd> 
<dt><code>dired-do-rename</code></dt> 
<dd>Rename the file listed on the current line of the dired buffer.</dd> 
<dt><code>dired-find-alternate-file</code></dt> 
<dd>Replace the current dired buffer with an alternate one as specified by the position of the cursor in the dired buffer.</dd> 
<dt><code>dired-find-file</code></dt> 
<dd>Open the file on the current line of the dired buffer. If the cursor is on a directory, it will be opened in dired mode.</dd> 
<dt><code>dired-flag-file-deletion</code></dt> 
<dd>Flag the file listed on the current line for deletion. This is indicated in the buffer by putting a D at the left margin. No files are actually deleted until the function <code>dired-do-flagged-delete</code> is executed.</dd> 
<dt><code>dired-find-file-other-window</code></dt> 
<dd>Open the file on the current line of the dired buffer in a different window.</dd> 
<dt><code>dired-goto-file</code></dt> 
<dd>Move the cursor to a file name in the dired buffer.</dd> 
<dt><code>dired-next-line</code></dt> 
<dd>Move the cursor to the next line.</dd> 
<dt><code>dired-other-window</code></dt> 
<dd>This function works just like dired, except that it puts the dired buffer in another window.</dd> 
<dt><code>dired-previous-line</code></dt> 
<dd>Move the cursor to the previous line.</dd> 
<dt><code>dired-revert</code></dt> 
<dd>Refresh the dired buffer while retaining any flags.</dd> 
<dt><code>dired-scroll-down</code></dt> 
<dd>Scroll down the dired buffer.</dd> 
<dt><code>dired-scroll-up</code></dt> 
<dd>Scroll up the dired buffer.</dd> 
<dt><code>dired-shell-command</code></dt> 
<dd>Pipe the file under the current cursor position through a shell command.</dd> 
<dt><code>dired-unmark</code></dt> 
<dd>Remove the deletion flag for the file on the current line.</dd> 
<dt><code>dired-unmark-backward</code></dt> 
<dd>Remove the deletion flag from the file listed on the previous line of the dired buffer, then move up to that line.</dd> 
<dt><code>dired-up-directory</code></dt> 
<dd>Open a dired buffer in the parent directory.</dd> 
<dt><code>quit-window</code></dt> 
<dd>Close the current dired buffer.</dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p>There are two configuration files, .mg and .mg-TERM. Here, <code>TERM</code> represents the name of the terminal type; e.g. if the terminal type is set to “vt100”, <code>mg</code> will use .mg-vt100 as a startup file. The terminal type startup file is used first.</p>
<p>The startup file format is a list of commands, one per line, as used for interactive evaluation. Strings that are normally entered by the user at any subsequent prompts may be specified after the command name; e.g.:</p> <pre>global-set-key &quot;)&quot; self-insert-command
global-set-key &quot;\^x\^f&quot; find-file
global-set-key &quot;\e[Z&quot; backward-char
set-default-mode fill
set-fill-column 72
auto-execute *.c c-mode</pre> <p>Comments can be added to the startup files by placing ‘;’ or ‘#’ as the first character of a line.</p> <h2>FILES</h2>
<dl> 
<dt>~/.mg</dt> 
<dd>normal startup file</dd> 
<dt>~/.mg-TERM</dt> 
<dd>terminal-specific startup file</dd> 
<dt>~/.mg.d</dt> 
<dd>alternative backup file location</dd> 
<dt>/usr/share/doc/mg/tutorial</dt> 
<dd>concise tutorial</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ctags/">ctags</a>(1), <a href="/docs/linux/man/1-vi/">vi</a>(1)</p> <h2>CAVEATS</h2>
<p>Since it is written completely in C, there is currently no language in which extensions can be written; however, keys can be rebound and certain parameters can be changed in startup files.</p>
<p>In order to use 8-bit characters (such as German umlauts), the Meta key needs to be disabled via the <code>meta-key-mode</code> command.</p>
<p>Multi-byte character sets, such as UTF-8, are not supported.</p>
