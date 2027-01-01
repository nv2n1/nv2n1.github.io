---
title: "jstar(1)"
name: "jstar"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jstar/"
description: "JOE – Joe´s Own Editor"
---

<p><b>JOE</b> - Joe´s Own Editor</p> <h2>Syntax</h2>
<p><b>joe [global-options] [ [local-options] filename ]...</b> <br/> <b>jstar [global-options] [ [local-options] filename ]...</b> <br/> <b>jmacs [global-options] [ [local-options] filename ]...</b> <br/> <b>rjoe [global-options] [ [local-options] filename ]...</b> <br/> <b>jpico [global-options] [ [local-options] filename ]...</b></p> <h2>Description</h2>
<p>JOE is a powerful console screen editor. It has a &quot;mode-less&quot; user interface which is similar to many user-friendly PC editors. Users of Micro-Pro´s WordStar or Borland´s &quot;Turbo&quot; languages will feel at home. JOE is a full featured UNIX screen-editor though, and has many features for editing programs and text.</p>
<p>JOE also emulates several other editors. JSTAR is a close imitation of WordStar with many &quot;JOE&quot; extensions. JPICO is a close imitation of the Pine mailing system´s PICO editor, but with many extensions and improvements. JMACS is a GNU-EMACS imitation. RJOE is a restricted version of JOE, which allows you to edit only the files specified on the command line.</p>
<p>Although JOE is actually five different editors, it still requires only one executable, but one with five different names. The name of the editor with an &quot;rc&quot; appended gives the name of JOE´s initialization file, which determines the personality of the editor.</p>
<p>JOE is free software; you can distribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation. JOE is available over the Internet from <i>http://www.sourceforge.net/projects/joe-editor</i>.</p> <h2>Usage</h2>
<p>To start the editor, type <b>joe</b> followed by zero or more names of files you want to edit. Each file name may be preceded by a local option setting (see the local options table which follows). Other global options, which apply to the editor as a whole, may also be placed on the command line (see the global options table which follows). If you are editing a new file, you can either give the name of the new file when you invoke the editor, or in the editor when you save the new file. A modified syntax for file names is provided to allow you to edit program output, standard input/output, or sections of files or devices. See the section <i>Filenames</i> below for details.</p>
<p>Once you are in the editor, you can type in text and use special control-character sequences to perform other editing tasks. To find out what the control-character sequences are, read the rest of this man page or type <b>^K H</b> for help in the editor.</p>
<p>Now for some obscure computer-lore:</p>
<p>The <b>^</b> means that you hold down the <b>Control</b> key while pressing the following key (the same way the <b>Shift</b> key works for uppercase letters). A number of control-key sequences are duplicated on other keys, so that you don´t need to press the control key: <b>Esc</b> will work in place of <b>^[</b>, <b>Del</b> will work in place of <b>^?</b>, <b>Backspace</b> will work in place of <b>^H</b>, <b>Tab</b> will work in place of <b>^I</b>, <b>Return</b> or <b>Enter</b> will work in place of <b>^M</b> and <b>Linefeed</b> will work in place of <b>^J</b>. Some keyboards may give you trouble with some control keys. <b>^</b>_, <b>^^</b> and <b>^@</b> can usually be entered without pressing shift (i.e., try <b>^-</b>, <b>^6</b> and <b>^2</b>). Other keyboards may reassign these to other keys. Try: <b>^.</b>, <b>^,</b> and <b>^/</b>. <b>^Space</b> can usually be used in place of <b>^@</b>. <b>^\</b> and <b>^]</b> are interpreted by many communication programs, including telnet and kermit. Usually you just hit the key twice to get it to pass through the communication program.</p>
<p>On some keyboards, holding the <b>Alt</b> key down while pressing another key is the same as typing <b>Esc</b> before typing the other key.</p>
<p>Once you have typed <b>^K H</b>, the first help window appears at the top of the screen. You can continue to enter and edit text while the help window is on. To page through other topics, hit <b>Esc ,</b> and <b>Esc .</b> (that is, <b>Esc ,</b> and <b>Esc .</b>). Use <b>^K H</b> to dismiss the help window.</p>
<p>You can customize the keyboard layout, the help screens and a number of behavior defaults by copying JOE´s initialization file (usually <b>/etc/joe/joerc</b>) to <b>.joerc</b> in your home directory and then by modifying it. See the section <i>joerc</i> below.</p>
<p>To have JOE used as your default editor for e-mail and News, you need to set the <b>EDITOR</b> and <b>VISUAL</b> environment variables in your shell initialization file (<b>.cshrc</b> or <b>.profile</b>) to refer to JOE (JOE usually resides as <b>/usr/bin/joe</b>).</p>
<p>There are a number of other obscure invocation parameters which may have to be set, particularly if your terminal screen is not updating as you think it should. See the section <i>Environment variables</i> below.</p>
<p> <br/> <i></i></p> <h2>Command Line Options</h2>
<p>These options can also be specified in the joerc file. Local options can be set depending on the file-name extension. Programs (.c, .h or .p extension) usually have autoindent enabled. Wordwrap is enabled on other files, but rc files have it disabled.</p>
<p>An option is enabled when it´s given like this:</p>
<dl> 
 
<dd> <pre>-wordwrap</pre> </dd> 
 

</dl>
<p>An option is disabled when it´s given like this:</p>
<dl> 
 
<dd> <pre>--wordwrap</pre> </dd> 
 

</dl>
<p>Some options take arguments. Arguments are given like this:</p>
<dl> 
 
<dd> <pre>-lmargin 5</pre> </dd> 
 

</dl>
<p>The following global options may be specified on the command line:</p>
<ul> <li>asis <br/> Characters with codes above 127 will be sent to the terminal as-is, instead of as inverse of the corresponding character below 128. If this does not work, check your terminal server. This option has no effect if UTF-8 encoding is used.  </li> <li>assume_256color <br/> Assume ANSI-like terminal emulator supports 256 colors even if termcap entry says it doesn´t.  </li> <li>assume_color <br/> Assume ANSI-like terminal emulator supports color even if termcap entry says it doesn´t.  </li> <li>text_color <b>color</b> <br/> Set color for text.  </li> <li>status_color <b>color</b> <br/> Set color for status bar.  </li> <li>help_color <b>color</b> <br/> Set color for help.  </li> <li>menu_color <b>color</b> <br/> Set color for menus.  </li> <li>prompt_color <b>color</b> <br/> Set color for prompts.  </li> <li>msg_color <b>color</b> <br/> Set color for messages.  </li> <li>autoswap <br/> Automatically swap <b>^K B</b> with <b>^K K</b> if necessary to mark a legal block during block copy/move commands.  </li> <li>backpath path <br/> Sets path to a directory where all backup files are to be stored. If this is unset (the default) backup files are stored in the directory containing the file.  </li> <li>baud nnn <br/> Set the baud rate for the purposes of terminal screen optimization (overrides value reported by stty). JOE inserts delays for baud rates below 19200, which bypasses tty buffering so that typeahead will interrupt the screen output. Scrolling commands will not be used for 38400 baud and above. This is useful for X-terms and other console ttys which really aren´t going over a serial line.  </li> <li>beep <br/> Enable beeps when edit commands return errors, for example when the cursor goes past extremes.  </li> <li>break_links <br/> When enabled, JOE first deletes the file before writing it in order to break hard-links and symbolic-links.  </li> <li>break_hardlinks <br/> When enabled, and the file is not a symbolic links, JOE first deletes the file before writing it in order to break hard-links.  </li> <li>brpaste <br/> When JOE starts, send command to the terminal emulator that enables &quot;bracketed paste mode&quot; (but only if the terminal seems to have the ANSI command set). In this mode, text pasted into the window is bracketed with ESC [ 2 0 0 ~ and ESC [ 2 0 1 ~.  </li> <li>columns nnn <br/> Set number of columns in terminal emulator (in case termcap entry is wrong). This is only useful on old system which don´t have the &quot;get window size&quot; ioctl.  </li> <li>csmode <br/> Enable continued search mode: Successive <b>^K F</b>s repeat the current search instead of prompting for a new one.  </li> <li>dopadding <br/> Enable JOE to send padding NULs to the terminal (for very old terminals).  </li> <li>exask <br/> When set, <b>^K X</b> prompts for a new name before saving the file.  </li> <li>floatmouse <br/> When set, mouse clicks can position the cursor beyond the ends of lines.  </li> <li>guess_crlf <br/> When set, JOE tries to guess the file format MS-DOS or UNIX.  </li> <li>guess_indent <br/> When set, JOE tries to guess the indentation character and indentation step based on the contents of the file. The algorithm is to find the greatest common factor of the three most common indentations found in the file.  </li> <li>guess_non_utf8 <br/> When set, enable guessing of non-UTF-8 files in UTF-8 locales.  </li> <li>guess_utf8 <br/> When set, enable guessing of UTF-8 files in non-UTF-8 locales.  </li> <li>guess_utf16 <br/> When set, enable guessing of UTF-16 files. If a UTF-16BE or UTF-16LE file is detected, it is converted to UTF-8 during load, and converted back to UTF-16 during save.  </li> <li>helpon <br/> When set, start off with the on-line help enabled.  </li> <li>help_is_utf8 <br/> When set, the help text in the joerc file is assumed to be UTF-8.  </li> <li>icase <br/> Search is case insensitive by default when set.  </li> <li>joe_state <br/> Enable reading and writing of ~/.joe_state file  </li> <li>joexterm <br/> Set this if xterm was configured with --paste64 option for better mouse support.  </li> <li>keepup <br/> The column number on the status line is updated constantly when this is set, otherwise it is updated only once a second.  </li> <li>language <b>language</b> <br/> Sets language for aspell.  </li> <li>lightoff <br/> Automatically turn off <b>^K B</b> <b>^K K</b> highlighting after a block operation.  </li> <li>lines nnn <br/> Set number of lines in terminal emulator (in case termcap entry is wrong). This is only useful on old system which don´t have the &quot;get window size&quot; ioctl.  </li> <li>marking <br/> Enable marking mode: highlights between <b>^K B</b> and cursor.  </li> <li>menu_above <br/> Put menus above prompt instead of below them.  </li> <li>menu_explorer <br/> Stay in menu when a directory is selected (otherwise the directory is added to the path and the cursor jumps back to the prompt).  </li> <li>menu_jump <br/> Jump into the file selection menu when <b>Tab</b> <b>Tab</b> is hit.  </li> <li>mid <br/> If this option is set and the cursor moves off the window, the window will be scrolled so that the cursor is in the center. This option is forced on slow terminals which don´t have scrolling commands.  </li> <li>left nn <br/> This sets the number of columns the screen scrolls to the left when cursor moves past the left edge or when the crawll command is issued. If nn is negative, then it´s the fraction of the screen to scroll. For example, -2 means scroll 1/2 the screen.  </li> <li>right nn <br/> This sets the number of columns the screen scrolls to the right when cursor moves past the right edge or when the crawlr command is issued. If nn is negative, then it´s the fraction of the screen to scroll. For example, -3 means scroll 1/3 the screen.  </li> <li>mouse <br/> Enable xterm mouse support.  </li> <li>nobackups <br/> Disable backup files.  </li> <li>nocurdir <br/> Disable current-directory prefix in prompts.  </li> <li>noexmsg <br/> Disable exiting message (&quot;File not changed so no update needed&quot;)  </li> <li>nolinefeeds <br/> Disable sending linefeeds to preserve screen history in terminal emulator´s scroll-back buffer (only relevant when notite mode is enabled).  </li> <li>nolocks <br/> Disable EMACS compatible file locks.  </li> <li>nomodcheck <br/> Disable periodic file modification check.  </li> <li>nonotice <br/> This option prevents the copyright notice from being displayed when the editor starts.  </li> <li>nosta <br/> This option eliminates the top-most status line. It´s nice for when you only want to see your text on the screen or if you´re using a vt52.  </li> <li>notagsmenu <br/> Disable selection menu for tags search with multiple results.  </li> <li>notite <br/> Disable ti and te termcap sequences which are usually set up to save and restore the terminal screen contents when JOE starts and exits.  </li> <li>pastehack <br/> If keyboard input comes in as one block assume it´s a mouse paste and disable autoindent and wordwrap.  </li> <li>noxon <br/> Disable <b>^S</b> and <b>^Q</b> flow control, possibly allowing <b>^S</b> and <b>^Q</b> to be used as editor keys.  </li> <li>orphan <br/> Orphan extra files given on the command line instead of creating windows for them (the files are loaded, but you need to use switch-buffer commands to access them).  </li> <li>pg nnn <br/> Set number of lines to keep during Page Up and Page Down (use -1 for 1/2 window size).  </li> <li>regex <br/> Use standard regular expression syntax by default, instead of the JOE syntax (where special characters have their meaning only when preceded with backslash).  </li> <li>restore <br/> Set to have cursor positions restored to last positions of previously edited files.  </li> <li>rtbutton <br/> Swap left and right mouse buttons.  </li> <li>search_prompting <br/> Show previous search string in search command (like in PICO).  </li> <li>skiptop nnn <br/> When set to N, the first N lines of the terminal screen are not used by JOE and are instead left with their original contents. This is useful for programs which call JOE to leave a message for the user.  </li> <li>square <br/> Enable rectangular block mode.  </li> <li>transpose <br/> Transpose rows with columns in all menus.  </li> <li>title <br/> Display context (titles) in status line. When enabled this shows the first line of the function that the cursor is in on the status line. The syntax file context.jsf identifies which lines are title lines.  </li> <li>type <br/> Select file type, overriding the automatically determined type. The file types are defined in the <b>ftyperc</b> file.  </li> <li>undo_keep nnn <br/> Sets number of undo records to keep (0 means infinite).  </li> <li>usetabs <br/> Set to allow rectangular block operations to use tabs.  </li> <li>wrap <br/> Enable search to wrap to beginning of file.  </li>
</ul>
<dl> 
 

</dl>
<p>The following local options may be specified on the command line:</p>
<ul> <li>+nnn <br/> The cursor starts on the specified line.  </li> <li>autoindent <br/> Enable auto-indent mode. When you hit <b>Enter</b> on an indented line, the indentation is duplicated onto the new line.  </li> <li>c_comment <br/> Enable <b>^G</b> skipping of C-style comments /<i>...</i>/  </li> <li>cpara <b>characters</b> <br/> Sets list of characters which can indent paragraphs.  </li> <li>cnotpara <b>characters</b> <br/> Sets list of characters which begin lines which are definitely not part of paragraphs.  </li> <li>cpp_comment <br/> Enable <b>^G</b> skipping of C++-style comments // ...  </li> <li>crlf <br/> JOE uses CR-LF as the end of line sequence instead of just LF. This is for editing MS-DOS or VMS files.  </li> <li>encoding <b>encoding</b> <br/> Set file encoding (like utf-8 or 8859-1).  </li> <li>flowed <br/> Set to force an extra space after each line of a paragraph but the last.  </li> <li>force <br/> When set, a final newline is appended to the file if there isn´t one when the file is saved.  </li> <li>french <br/> When set, only one space is inserted after periods in paragraph reformats instead of two.  </li> <li>hex <br/> Enable hex-dump mode.  </li> <li>highlight <br/> Enable syntax highlighting.  </li> <li>highlighter_context <br/> Enable use of syntax file to identify comments and strings which should be skipped over during <b>^G</b> matching.  </li> <li>indentc nnn <br/> Sets the indentation character for shift left and shift right (<b>^K ,</b> and <b>^K .</b>). Use 32 for <b>Space</b>, 9 for <b>Tab</b>.  </li> <li>indentfirst <br/> When set, the smart home key jumps to the indentation point first, otherwise it jumps to column 1 first.  </li> <li>istep nnn <br/> Sets indentation step.  </li> <li>linums <br/> Enable line number display.  </li> <li>lmargin <br/> Set left margin.  </li> <li>lmsg <br/> Define left-side status bar message.  </li> <li>overwrite <br/> Enable overtype mode. Typing overwrites existing characters instead of inserting before them.  </li> <li>picture <br/> Enable &quot;picture&quot; mode- allows cursor to go past ends of lines.  </li> <li>pound_comment <br/> <b>^G</b> ignores # ... comments.  </li> <li>purify <br/> Fix indentation if necessary before shifting or smart backspace. For example, if indentation uses a mix of tabs and spaces, and indentc is space, then indentation will be converted to all spaces before the shifting operation.  </li> <li>rdonly <br/> Set read-only mode.  </li> <li>rmargin nnn <br/> Set right margin.  </li> <li>rmsg <b>string</b> <br/> Define right-side status bar message.  </li> <li>semi_comment <br/> <b>^G</b> ignores ; ... comments.  </li> <li>single_quoted <br/> <b>^G</b> ignores ´...´  </li> <li>smartbacks <br/> Enable smart backspace and tab. When this mode is set backspace and tab indent or unindent based on the values of the istep and indentc options.  </li> <li>smarthome <br/> Home key first moves cursor to beginning of line, then if hit again, to the first non-blank character.  </li> <li>smsg <b>string</b> <br/> Define status command format when cursor is on a character.  </li> <li>spaces <br/> Insert spaces when <b>Tab</b> key is hit.  </li> <li>syntax <b>syntax</b> <br/> Set syntax for syntax highlighting.  </li> <li>tab nnn <br/> Set tab stop width.  </li> <li>text_delimiters <b>word delimiter list</b> <br/> Give list of word delimiters which <b>^G</b> will step through.</li>
</ul>
<dl> 
 

</dl>
<p>For example, &quot;begin=end:if=elif=else=endif&quot; means that <b>^G</b> will jump between the matching if, elif, else and endif.</p>
<ul> <li>vhdl_comment <br/> <b>^G</b> ignores -- ... comments  </li> <li>wordwrap <br/> JOE wraps the previous word when you type past the right margin.  </li> <li>zmsg <b>string</b> <br/> Define status command format when cursor is at end of file.  </li> <li>xmsg <b>string</b> <br/> Define startup message (usually the copyright notice).  </li> <li>aborthint <b>string</b> <br/> Give the key sequence to show in prompts for abort (usually ^C).  </li> <li>helphint <b>string</b> <br/> Give the key sequence to show in prompts for help (usually ^K H).  </li>
</ul>
<dl> 
 

</dl> <h3>Colors and attributes</h3>
<p>Combine attributes and up to one foreground color and one background color to create arguments for color options like text_color. For example: bold+bg_green+blue</p>
<ul> <li>Attributes: bold, inverse, blink, dim, underline, and italic</li> <li>Foreground colors: white, cyan, magenta, blue, yellow, green, red, or black</li> <li>Background colors: bg_white, bg_cyan, bg_magenta, bg_blue, bg_yellow, bg_green, bg_red or bg_black</li>
</ul>
<dl> 
 

</dl>
<p>With a 16 color or 256 color terminal emulator (export TERM=xterm-16color), these brighter than normal colors become available:</p>
<ul> <li>Foreground: WHITE, CYAN, MAGENTA, BLUE, YELLOW, GREEN, RED or BLACK</li> <li>Background: bg_WHITE, bg_CYAN, bg_MAGENTA, bg_BLUE, bg_YELLOW, bg_GREEN, bg_RED or bg_BLACK</li>
</ul>
<dl> 
 

</dl>
<p>With a 256 color terminal emulator (export TERM=xterm-256color), these become available:</p>
<ul> <li>fg_RGB and bg_RGB, where R, G and B rand from 0 - 5. So: fg_500 is bright red.</li> <li>fg_NN and bg_NN give shades of grey, where the intensity, NN, ranges from 0 - 23.</li>
</ul>
<dl> 
 

</dl> <h3>Status line definition strings</h3>
<p>-lmsg defines the left-justified string and -rmsg defines the right-justified string. The first character of -rmsg is the background fill character.</p>
<p>-smsg defines the status command (<b>^K Space</b>). -zmsg defines it when the cursor is at the end of the file. The last character of smsg or zmsg is the fill character.</p>
<p>The following escape sequences can be used in these strings:</p>
<dl> 
 
<dd> <pre>%t  12 hour time
%u  24 hour time
%T  O for overtype mode, I for insert mode
%W  W if wordwrap is enabled
%I  A if autoindent is enabled
%X  Rectangle mode indicator
%n  File name
%m  ´(Modified)´ if file has been changed
%*  ´*´ if file has been changed
%R  Read-only indicator
%r  Row (line) number
%c  Column number
%o  Byte offset into file
%O  Byte offset into file in hex
%a  Ascii value of character under cursor
%A  Ascii value of character under cursor in hex
%w  Width of character under cursor
%p  Percent of file cursor is at
%l  No. lines in file
%k  Entered prefix keys
%S  ´*SHELL*´ if there is a shell running in window
%M  Macro recording message
%y  Syntax
%e  Encoding
%x  Context (first non-indented line going backwards)
%dd day
%dm month
%dY year
%Ename%  value of environment variable
%Tname%  value of option (ON or OFF for Boolean options)</pre> </dd> 
 

</dl>
<p>These formatting escape sequences may also be given:</p>
<dl> 
 
<dd> <pre>\i  Inverse
\u  Underline
\b  Bold
\d  Dim
\f  Blink
\l  Italic</pre> </dd> 
 

</dl> <h2>Basic Editing</h2>
<p>When you type characters into the editor, they are normally inserted into the file being edited (or appended to the file if the cursor is at the end of the file). This is the normal operating mode of the editor. If you want to replace some existing text, you have to delete the old text before or after you type in the replacement text. The <b>Backspace</b> key can be used for deleting text: move the cursor to right after the text you want to delete and hit <b>Backspace</b> a number of times.</p>
<p>Hit the <b>Enter</b> or <b>Return</b> key to insert a line-break. For example, if the cursor was in the middle of a line and you hit <b>Enter</b>, the line would be split into two lines with the cursor appearing at the beginning of the second line. Hit <b>Backspace</b> at the beginning of a line to eliminate a line-break.</p>
<p>Use the arrow keys to move around the file. If your keyboard doesn´t have arrow keys (or if they don´t work for some reason), use <b>^F</b> to move forwards (right), <b>^B</b> to move backwards (left), <b>^P</b> to move to the previous line (up), and <b>^N</b> to move to the next line (down). The right and left arrow keys simply move forwards or backwards one character at a time through the text: if you´re at the beginning of a line and you press left-arrow, you will end up at the end of the previous line. The up and down arrow keys move forwards and backwards by enough characters so that the cursor appears in the same column that it was in on the original line.</p>
<p>If you want to indent the text you enter, you can use the <b>Tab</b> key. This inserts a special control character which makes the characters which follow it begin at the next tab stop. Tab stops normally occur every 8 columns, but this can be changed with the <b>^T D</b> command. PASCAL and C programmers often set tab stops on every 4 columns.</p>
<p>If for some reason your terminal screen gets messed up (for example, if you receive a mail notice from biff), you can have the editor refresh the screen by hitting <b>^R</b>.</p>
<p>There are many other keys for deleting text and moving around the file. For example, hit <b>^D</b> to delete the character the cursor is on instead of deleting backwards like <b>Backspace</b>. <b>^D</b> will also delete a line-break if the cursor is at the end of a line. Type <b>^Y</b> to delete the entire line the cursor is on or <b>^J</b> to delete just from the cursor to the end of the line.</p>
<p>Hit <b>^A</b> to move the cursor to the beginning of the line it´s on. Hit <b>^E</b> to move the cursor to the end of the line. Hit <b>^U</b> or <b>^V</b> for scrolling the cursor up or down 1/2 a screen´s worth. <br/> &quot;Scrolling&quot; means that the text on the screen moves, but the cursor stays at the same place relative to the screen. Hit <b>^K U</b> or <b>^K V</b> to move the cursor to the beginning or the end of the file. Look at the help screens in the editor to find even more delete and movement commands.</p>
<p>If you make a mistake, you can hit <b>^_</b> to &quot;undo&quot; it. On most keyboards you hit just <b>^-</b> to get <b>^_</b>, but on some you might have to hold both the <b>Shift</b> and <b>Control</b> keys down at the same time to get it. If you &quot;undo&quot; too much, you can &quot;redo&quot; the changes back into existence by hitting <b>^^</b> (type this with just <b>^6</b> on most keyboards).</p> <h3>Cursor position history</h3>
<p>If you were editing in one place within the file, and you then temporarily had to look or edit some other place within the file, you can get back to the original place by hitting <b>^K -</b>. This command actually returns you to the last place you made a change in the file. You can step through a history of places with <b>^K -</b> and <b>^K =</b>, in the same way you can step through the history of changes with the &quot;undo&quot; and &quot;redo&quot; commands.</p> <h3>Save and exit</h3>
<p>When you are done editing the file, hit <b>^K X</b> to exit the editor. You will be prompted for a file name if you hadn´t already named the file you were editing.</p>
<p>When you edit a file, you actually edit only a copy of the file. So if you decide that you don´t want the changes you made to a file during a particular edit session, you can hit <b>^C</b> to exit the editor without saving them.</p>
<p>If you edit a file and save the changes, a backup copy of that file is created in the current directory, with a <b>~</b> appended to the name, which contains the original version of the file.</p> <h3>File operations</h3>
<p>You can hit <b>^K D</b> to save the current file (possibly under a different name from what the file was called originally). After the file is saved, you can hit <b>^K E</b> to edit a different file.</p>
<p>If you want to save only a selected section of the file, see the section on <i>Blocks</i> below.</p>
<p>If you want to include another file in the file you´re editing, use <b>^K R</b> to insert it.</p>
<p> <br/> <i></i></p> <h3>Filenames</h3>
<p>Wherever JOE expects you to enter a file name, whether on the command line or in prompts within the editor, you may also type:</p>
<dl> 
<dt>•</dt> 
<dd>!command</dd>
</dl>
<p>To read or write data to or from a shell command. For example, use <b>joe ´!ls´</b> to get a copy of your directory listing to edit or from within the editor use <b>^K D !mail jhallen@world.std.com</b> to send the file being edited to me.</p>
<dl> 
<dt>•</dt> 
<dd>&gt;&gt;filename</dd>
</dl>
<p>Use this to have JOE append the edited text to the end of the file &quot;filename.&quot;</p>
<dl> 
<dt>•</dt> 
<dd>filename,START,SIZE</dd>
</dl>
<p>Use this to access a fixed section of a file or device. <b>START</b> and <b>SIZE</b> may be entered in decimal (ex.: 123) octal (ex.: 0777) or hexadecimal (ex.: 0xFF). For example, use <b>joe /dev/fd0,508,2</b> to edit bytes 508 and 509 of the first floppy drive in Linux.</p>
<dl> 
<dt>•</dt> 
<dd>-</dd>
</dl>
<p>Use this to get input from the standard input or to write output to the standard output. For example, you can put JOE in a pipe of commands: <b>quota -v | joe | mail root</b>, if you want to complain about your low quota.</p> <h3>Using JOE in a shell script</h3>
<p>JOE used to use /dev/tty to access the terminal. This caused a problem with idle-session killers (they would kill JOE because the real tty device was not being accessed for a long time), so now JOE only uses /dev/tty if you need to pipe a file into JOE, as in:</p>
<dl> 
 
<dd> <pre>echo &quot;hi&quot; | joe</pre> </dd> 
 

</dl>
<p>If you want to use JOE in a shell script which has its stdin/stdout redirected, but you do not need to pipe to it, you should simply redirect JOE´s stdin/stdout to /dev/tty:</p>
<dl> 
 
<dd> <pre>joe filename  &lt;/dev/tty &gt;/dev/tty</pre> </dd> 
 

</dl> <h3>Word wrap and formatting</h3>
<p>If you type past the right edge of the screen in a C or PASCAL language file, the screen will scroll to the right to follow the cursor. If you type past the right edge of the screen in a normal file (one whose name doesn´t end in .c, .h or .p), JOE will automatically wrap the last word onto the next line so that you don´t have to hit <b>Enter</b>. This is called word-wrap mode. Word-wrap can be turned on or off with the <b>^T W</b> command. JOE´s initialization file is usually set up so that this mode is automatically turned on for all non-program files. See the section below on the <i>joerc</i> file to change this and other defaults.</p>
<p>Aside for Word-wrap mode, JOE does not automatically keep paragraphs formatted like some word-processors. Instead, if you need a paragraph to be reformatted, hit <b>^K J</b>. This command &quot;fills in&quot; the paragraph that the cursor is in, fitting as many words in a line as is possible. A paragraph, in this case, is a block of text separated above and below by a blank line.</p>
<p>The margins which JOE uses for paragraph formatting and word-wrap can be set with the <b>^T L</b> and <b>^T R</b> commands. If the left margin is set to a value other than 1, then when you start typing at the beginning of a line, the cursor will immediately jump to the left margin.</p>
<p>There are a number of options which control the paragraph reformatter and word wrapper:</p>
<ul> <li>The <b>cpara</b> option provides a list of characters which can indent a paragraph. For example, in e-mail quoted matter is indicated by <b>&gt;</b> at the beginnings of line, so this character should be in the cpara list.</li> <li>The <b>cnotpara</b> option provides a list of characters which, if they are the first non-whitespace character of a line, indicate that the line is not to be included as part of a paragraph for formatting. For example, lines beginning with ´.´ in nroff can not be paragraph lines.</li> <li>Autoindent mode affects the formatter. If autoindent is disabled, only the first line will be indented. If autoindent is enabled, the entire paragraph is indented.</li> <li><b>french</b> determines how many spaces are inserted after periods.</li> <li>When <b>flowed</b> is enabled, a space is inserted after each but the last line of the paragraph. This indicates that the lines belong together as a single paragraph in some programs.</li> <li>When <b>overtype</b> is enabled, the word wrapper will not insert lines.</li>
</ul>
<dl> 
 

</dl> <h3>Centering</h3>
<p>If you want to center a line within the margins, use the <b>^K A</b> command.</p> <h3>Spell checker</h3>
<p>Hit <b>Esc N</b> to check the spelling of the word the cursor is on using the aspell program (or ispell program if you modify the joerc file). Hit <b>Esc L</b> to check the highlighted block or the entire file if no block is highlighted.</p>
<p>JOE passes the language and character encoding to the spell checker. To change the language, hit <b>^T V</b>. For example, use en_US for English.</p> <h3>Overtype mode</h3>
<p>Sometimes it´s tiresome to have to delete old text before or after you insert new text. This happens, for example, when you are changing a table and you want to maintain the column position of the right side of the table. <br/> When this occurs, you can put the editor in overtype mode with <b>^T T</b>. <br/> When the editor is in this mode, the characters you type in replace existing characters, in the way an idealized typewriter would. Also, <b>Backspace</b> simply moves left instead of deleting the character to the left, when it´s not at the end or beginning of a line. Overtype mode is not the natural way of dealing with text electronically, so you should go back to insert-mode as soon as possible by typing <b>^T T</b> again.</p>
<p>If you need to insert while you´re in overtype mode, hit <b>^@</b>. This inserts a single <b>Space</b> into the text.</p> <h3>Control and Meta characters</h3>
<p>Each character is represented by a number. For example, the number for ´A´ is 65 and the number for ´1´ is 49. All of the characters which you normally see have numbers in the range of 32 - 126 (this particular arbitrary assignment between characters and numbers is called the ASCII character set). The numbers outside of this range, from 0 to 255, aren´t usually displayed, but sometimes have other special meanings. The number 10, for example, is used for the line-breaks. You can enter these special, non-displayed <b>control characters</b> by first hitting <b>^Q</b> and then hitting a character in the range <b>@ A B C ... X Y Z [ ^ ] \ _</b> to get the number 0 - 31, and ? to get 127. For example, if you hit <b>^Q J</b>, you´ll insert a line-break character, or if you hit <b>^Q I</b>, you´ll insert a <b>Tab</b> character (which does the same thing the <b>Tab</b> key does). A useful control character to enter is 12 (<b>^Q L</b>), which causes most printers to advance to the top of the page. You´ll notice that JOE displays this character as an underlined L. You can enter the characters above 127, the <b>meta characters</b>, by first hitting <b>^\</b>. This adds 128 to the next (possibly control) character entered. JOE displays characters above 128 in inverse-video. Some foreign languages, which have more letters than English, use the meta characters for the rest of their alphabet. You have to put the editor in <b>asis</b> mode to have these passed untranslated to the terminal.</p>
<p><b>Note:</b> JOE now normally passes all 8-bits to the terminal unless the locale is set to C or POSIX. If the locale is C or POSIX, then the <b>asis</b> flag determines if <b>meta characters</b> are shown in inverse video or passed directly to the terminal.</p>
<p><b>Note:</b> In older version of JOE, you had to use <b>Esc ´</b> to enter control characters.</p> <h2>Character sets and UTF-8</h2>
<p>JOE natively handles two classes of character sets: UTF-8 and byte coded (like ISO-8859-1). For these character sets, the file is loaded as-is into memory, and is exactly preserved during save, even if it contains UTF-8 coding errors.</p>
<p>It can not yet natively handle other major classes such as UTF-16 or GB2312. There are other restrictions: character sets must use LF (0x0A) or CR-LF (0x0D - 0x0A) as line terminators, space must be 0x20 and tab must be 0x09. Basically, the files must be UNIX or MS-DOS compatible text files.</p>
<p>This means EBCDIC will not work properly (but you would need to handle fixed record length lines anyway) and character sets which use CR terminated lines (MACs) will not yet work.</p>
<p>JOE now supports UTF-16 (both big endian and little endian). It supports UTF-16 by converting to UTF-8 during load, and converting back to UTF-16 during save.</p>
<p>The terminal and the file can have different encodings. JOE will translate between the two. Currently, one of the two must be UTF-8 for translation to work.</p>
<p>The character set for the terminal and the default character set assumed for files is determined by the ´LC_ALL´ environment variable (and if that´s not set, LC_CTYPE and LANG are also checked).</p>
<p>For example, if LC_ALL is set to:</p>
<dl> 
 
<dd> <pre>de_DE</pre> </dd> 
 

</dl>
<p>Then the character set will be ISO-8859-1.</p>
<p>If LC_ALL is set to:</p>
<dl> 
 
<dd> <pre>de_DE.UTF-8</pre> </dd> 
 

</dl>
<p>The character set will be UTF-8.</p>
<p>Hit <b>^T E</b> to change the coding for the file. Hit <b>Tab</b> <b>Tab</b> at this prompt to get a list of available codings. There are a number of built-in character sets, plus you can install character sets in the ~/.joe/charmaps and /usr/share/joe/charmaps directories.</p>
<p>Check: /usr/share/i18n/charmaps for example character set files. Only byte oriented character sets will work. Also, the file should not be gzipped (all of the charmap files in /usr/share/i18n/charmaps on my computer were compressed). The parser is very bad, so basically the file has to look exactly like the example one in /usr/share/joe/charmaps.</p>
<p>You can hit <b>^K Space</b> to see the current character set.</p>
<p>You can hit <b>^Q x</b> to enter a Unicode character if the file coding is UTF-8.</p> <h2>Prompts</h2>
<p>Most prompts record a history of the responses you give them. You can hit up and down arrow to step through these histories.</p>
<p>Prompts are actually single line windows with no status line, so you can use any editing command that you normally use on text within the prompts. The prompt history is actually just other lines of the same &quot;prompt file&quot;. Thus you can can search backwards though the prompt history with the normal <b>^K F</b> command if you want.</p>
<p>Since prompts are windows, you can also switch out of them with <b>^K P</b> and <b>^K N</b>.</p> <h3>Completion and selection menus</h3>
<p>You can hit <b>Tab</b> in just about any prompt to request JOE to complete the word you are typing. If JOE beeps, there are either no completions or many. As with the &quot;bash&quot; shell, hit <b>Tab</b> twice to bring up a list of all the possibilities. This list is actually a menu, but by default, the cursor does not jump into it since it is usually easier to just type in your selection. You can, however, jump into the menu window with <b>^K P</b> (move to previous window) and use the arrow keys and &lt;Enter&gt; to make your selection. Also in a menu, you can hit the first letter of any of the items to make the cursor jump directly to it. The <b>^T</b> option menu works like this.</p>
<p>If the menu is too large to fit in the window, you can hit Page Up and Page Down to scroll it (even if you have not jumped into it).</p>
<p><b>Tab</b> completion works in the search and replace prompts as well. In this case, JOE tries to complete the word based on the contents of the buffer. If you need search for the <b>Tab</b> character itself, you can enter it with <b>^Q Tab</b>.</p>
<p>Also, you can hit <b>Esc Enter</b> in a text window to request JOE to complete the word you are typing. As with the search prompt, JOE tries to complete the word based on the contents of the buffer. It will bring up a menu of possibilities if you hit <b>Esc Enter</b> twice.</p> <h2>Where am I?</h2>
<p>Hit <b>^K Space</b> to have JOE report the line number, column number, and byte number on the last line of the screen. The number associated with the character the cursor is on (its ASCII code) is also shown. You can have the line number and/or column number always displayed on the status line by placing the appropriate escape sequences in the status line setup strings. Edit the joerc file for details.</p> <h2>What if I hit &lt;strong&gt;^K&lt;/strong&gt; by accident?</h2>
<p>Hit the space bar. This runs an innocuous command (it shows the line number on the status bar).</p> <h2>Temporarily suspending the editor</h2>
<p>If you need to temporarily stop the editor and go back to the shell, hit <b>^K Z</b>. You might want to do this to stop whatever you´re editing and answer an e-mail message or read this man page, for example. You have to type <b>fg</b> or <b>exit</b> (you´ll be told which when you hit <b>^K Z</b>) to return to the editor.</p> <h2>Searching for text</h2>
<p>Hit <b>^K F</b> to have the editor search forwards or backwards for a text fragment (<b>string</b>) for you. You will be prompted for the text to search for. After you hit <b>Enter</b>, you are prompted to enter options. <br/> You can just hit <b>Enter</b> again to have the editor immediately search forwards for the text, or you can enter one or more of these options:</p>
<dl> 
<dt>•</dt> 
<dd><b>b</b>  </dd>
</dl>
<p>Search backwards instead of forwards.</p>
<dl> 
<dt>•</dt> 
<dd><b>i</b>  </dd>
</dl>
<p>Treat uppercase and lower case letters as the same when searching. Normally uppercase and lowercase letters are considered to be different.</p>
<dl> 
<dt>•</dt> 
<dd><b>nnn</b>  </dd>
</dl>
<p>(where <b>nnn</b> is a number) If you enter a number, JOE searches for the Nth occurrence of the text. This is useful for going to specific places in files structured in some regular manner.</p>
<dl> 
<dt>•</dt> 
<dd><b>r</b>  </dd>
</dl>
<p>Replace text. If you enter the <b>r</b> option, then you will be further prompted for replacement text. Each time the editor finds the search text, you will be prompted as to whether you want to replace the found search text with the replacement text. You hit: <b>y</b> to replace the text and then find the next occurrence, <b>n</b> to not replace this text, but to then find the next occurrence, <b>r</b> to replace all of the remaining occurrences of the search text in the remainder of the file without asking for confirmation (subject to the <b>nnn</b> option above), or <b>^C</b> to stop searching and replacing.</p>
<p>You can also hit <b>B</b> or <b>Backspace</b> to back up to the previously found text (if it had been replaced, the replacement is undone).</p>
<dl> 
<dt>•</dt> 
<dd><b>a</b>  </dd>
</dl>
<p>The search covers all loaded buffers. So to replace all instances of &quot;foo&quot; with &quot;bar&quot; in all .c files in the current directory:</p>
<dl> 
 
<dd> <pre>joe *.c
   ^K F
       foo &lt;Enter&gt;
       ra &lt;Enter&gt;
       bar &lt;Enter&gt;</pre> </dd> 
 

</dl>
<dl> 
<dt>•</dt> 
<dd><b>e</b>  </dd>
</dl>
<p>The search covers all files in the grep or make error list. You can use a UNIX command to generate a list of files and search and replace through the list. So to replace all instances of &quot;foo&quot; with &quot;bar&quot; in all .c files which begin with f. You can also use &quot;ls&quot; and &quot;find&quot; instead of grep to create the file list.</p>
<dl> 
 
<dd> <pre>Esc G
  grep -n foo f*.c &lt;Enter&gt;
^K F
       foo &lt;Enter&gt;
   re &lt;Enter&gt;
   bar &lt;Enter&gt;</pre> </dd> 
 

</dl>
<dl> 
<dt>•</dt> 
<dd><b>x</b>  </dd>
</dl>
<p>JOE will use the standard syntax for regular expressions if this option is given. In the standard syntax, these characters have their special meanings directly, and do not have to be escaped with backslash: ., *, +, ?, {, }, (, ), |, ^, $ and [.</p>
<dl> 
<dt>•</dt> 
<dd><b>y</b>  </dd>
</dl>
<p>JOE will use the JOE syntax for regular expressions instead of the standard syntax. This overrides the &quot;-regex&quot; option.</p>
<dl> 
<dt>•</dt> 
<dd><b>v</b>  </dd>
</dl>
<p>JOE will send debug information about the regular expression to the startup log. The log can be viewed with the showlog command.</p>
<p>You can hit <b>^L</b> to repeat the previous search.</p>
<p>You can hit <b>^K H</b> at the search and replace options prompt to bring up a list of all search and replace options.</p> <h3>Regular Expressions</h3>
<p>A number of special character sequences may be entered as search text:</p>
<dl> 
<dt>•</dt> 
<dd><b>\*</b>  </dd>
</dl>
<p>This finds zero or more of the item to the left. For example, if you give <b>AB\*C</b> as the search text, JOE will try to find an A followed by any number of Bs, and then a C.</p>
<dl> 
<dt>•</dt> 
<dd><b>\+</b>  </dd>
</dl>
<p>This finds one or more of the item to the left. For example, if you give <b>AB\+C</b> as the search text, JOE will try to find an A followed by one or more Bs, and then a C.</p>
<dl> 
<dt>•</dt> 
<dd><b>\?</b>  </dd>
</dl>
<p>This indicates that the item to the left is optional. For example, if you give <b>AB\?C</b> as the search text, JOE will find AC or ABC.</p>
<dl> 
<dt>•</dt> 
<dd><b>\{min,max}</b>  </dd>
</dl>
<p>This indicates that JOE should try to find a string with a specific number of occurrences of the item to the left. For example, <b>AX\{2,5}B</b> will match these strings: AXXB, AXXXB, AXXXXB, and AXXXXXB. Min can be left out to indicate 0 occurrences. Max (and the comma) can be left out to indicate any number of occurrences.</p>
<dl> 
<dt>•</dt> 
<dd><b>\.</b>  </dd>
</dl>
<p>This finds exactly one character. For example, if you give <b>A\.B</b> as the search text, JOE will find AXB, but not AB or AXXB.</p>
<dl> 
<dt>•</dt> 
<dd><b>\!</b>  </dd>
</dl>
<p>This works like <b>.</b>, but matches a balanced C-language expression. For example, if you search for <b>malloc(\!\*)</b>, then JOE will find all function calls to <b>malloc</b>, even if there was a <b>)</b> within the parenthesis.</p>
<dl> 
<dt>•</dt> 
<dd><b>\|</b>  </dd>
</dl>
<p>This finds the item on the left or the item on the right. For example, if you give <b>A\|B</b> as the search text, JOE will try to find either an A or a B.</p>
<dl> 
<dt>•</dt> 
<dd><b>\( \)</b>  </dd>
</dl>
<p>Use these to group characters together. For example, if you search for <b>\(foo\)\+</b>, then JOE will find strings like &quot;foo&quot;, and &quot;foofoofoo&quot;.</p>
<dl> 
<dt>•</dt> 
<dd><b>^ \$</b>  </dd>
</dl>
<p>These match the beginnings and endings of lines. For example, if you give <b>^test\$</b>, then JOE with find <b>test</b> on a line by itself.</p>
<dl> 
<dt>•</dt> 
<dd><b>\</b><i>\\</i>  </dd>
</dl>
<p>These match the beginnings and endings of words. For example, if you give <b>\</b><i>is\\</i>, then JOE will find the word &quot;is&quot; but will not find the &quot;is&quot; in &quot;this&quot;.</p>
<dl> 
<dt>•</dt> 
<dd><b>\[...]</b>  </dd>
</dl>
<p>This matches any single character which appears within the brackets. For example, if <b>\[Tt]his</b> is entered as the search string, then JOE finds both <b>This</b> and <b>this</b>. Ranges of characters can be entered within the brackets. For example, <b>\[A-Z]</b> finds any uppercase letter. If the first character given in the brackets is <b>^</b>, then JOE tries to find any character not given in the the brackets. To include <b>-</b> itself, include it as the last or first character (possibly after <b>^</b>).</p>
<dl> 
<dt>•</dt> 
<dd><b>\\</b>  </dd>
</dl>
<p>Matches a single \.</p>
<dl> 
<dt>•</dt> 
<dd><b>\n</b>  </dd>
</dl>
<p>This finds the special end-of-line or line-break character.</p>
<p>A number of special character sequences may also be given in the replacement string:</p>
<dl> 
<dt>•</dt> 
<dd><b>\&amp;</b>  </dd>
</dl>
<p>This gets replaced by the text which matched the search string. For example, if the search string was <b>\</b><i>\*\\</i>, which matches words, and you give <b>&quot;\&amp;&quot;</b>, then JOE will put quote marks around words.</p>
<dl> 
<dt>•</dt> 
<dd><b>\1 - \9</b>  </dd>
</dl>
<p>These get replaced with the text which matched the Nth grouping; the text within the Nth set of \( \).</p>
<dl> 
<dt>•</dt> 
<dd><b>\l, \u</b>  </dd>
</dl>
<p>Convert the next character of the replacement text to lowercase or uppercase.</p>
<dl> 
<dt>•</dt> 
<dd><b>\L, \U</b>  </dd>
</dl>
<p>Convert all following replacement text to lowercase or uppercase. Conversion stops when \E is encountered.</p>
<dl> 
<dt>•</dt> 
<dd><b>\\</b>  </dd>
</dl>
<p>Use this if you need to put a <b>\</b> in the replacement string.</p>
<dl> 
<dt>•</dt> 
<dd><b>\n</b>  </dd>
</dl>
<p>Use this if you need to put a line-break in the replacement string.</p>
<p>Some examples:</p>
<p>Suppose you have a list of addresses, each on a separate line, which starts with &quot;Address:&quot; and has each element separated by commas. Like so:</p>
<p>Address: S. Holmes, 221b Baker St., London, England</p>
<p>If you wanted to rearrange the list, to get the country first, then the city, then the person´s name, and then the address, you could do this:</p>
<p>Type <b>^K F</b> to start the search, and type:</p>
<p><b>Address:\(\.\*\),\(\.\*\),\(\.\*\),\(\.\*\)\$</b></p>
<p>to match &quot;Address:&quot;, the four comma-separated elements, and then the end of the line. When asked for options, you would type <b>r</b> to replace the string, and then type:</p>
<p><b>Address:\4,\3,\1,\2</b></p>
<p>To shuffle the information the way you want it. After hitting return, the search would begin, and the sample line would be changed to:</p>
<p>Address: England, London, S. Holmes, 221b Baker St.</p>
<p> <br/> <i></i></p> <h3>Escape sequences</h3>
<p>JOE understands the following escape sequences withing search and replacement strings:</p>
<dl> 
<dt>•</dt> 
<dd>\x{10ffff}  </dd>
</dl>
<p>This matches a specific Unicode code point given in hexadecimal.</p>
<dl> 
<dt>•</dt> 
<dd>\xFF  </dd>
</dl>
<p>This matches a specific character specified in hexadecimal.</p>
<dl> 
<dt>•</dt> 
<dd>\377  </dd>
</dl>
<p>This matches a specific character specified in octal.</p>
<dl> 
<dt>•</dt> 
<dd>\p{Ll}  </dd>
</dl>
<p>This matches any character in the named Unicode category or block.</p>
<p>The block names, such as &quot;Latin-1 Supplement&quot; or &quot;Arabic&quot; can be found here:</p>
<p>Unicode Blocks <i>ftp://ftp.unicode.org/Public/8.0.0/ucd/Blocks.txt</i></p>
<p>The category names such as &quot;Ll&quot; can be found here:</p>
<p>Unicode Categories <i>ftp://ftp.unicode.org/Public/5.1.0/ucd/UCD.html#General_Category_Values</i></p>
<p>Note that a single letter matches all of the category names which start with that letter. For example, \p{N} (any number) include \p{Nd} (decimal digit), \p{Nl} (letter number) and \p{No} (other number).</p>
<dl> 
<dt>•</dt> 
<dd>\d  </dd>
</dl>
<p>This matches any Unicode digit. This is the same as \p{Nd}.</p>
<dl> 
<dt>•</dt> 
<dd>\D  </dd>
</dl>
<p>This matches anything except for a Unicode digit. This is the same as \[^\p{Nd}].</p>
<dl> 
<dt>•</dt> 
<dd>\w  </dd>
</dl>
<p>This matches any word character. This is the same as \[^\p{C}\p{P}\p{Z}].</p>
<dl> 
<dt>•</dt> 
<dd>\W  </dd>
</dl>
<p>This matches anything except for a word character. This is the same as \[\p{C}\p{P}\p{Z}].</p>
<dl> 
<dt>•</dt> 
<dd>\s  </dd>
</dl>
<p>This matches any space character. This is the same as \[\t\r\f\n\p{Z}].</p>
<dl> 
<dt>•</dt> 
<dd>\S  </dd>
</dl>
<p>This matches anything except for a spacing character. This is the same as \[^\t\r\f\n\p{Z}].</p>
<dl> 
<dt>•</dt> 
<dd>\i  </dd>
</dl>
<p>This matches an identifier start character. This is the same as \[\p{L}\p{Pc}\p{Nl}].</p>
<dl> 
<dt>•</dt> 
<dd>\I  </dd>
</dl>
<p>This matches anything except for an identifier start character. This is the same as \[^\p{L}\p{Pc}\p{Nl}].</p>
<dl> 
<dt>•</dt> 
<dd>\c  </dd>
</dl>
<p>This matches an identifier continuation character. This is the same as \[\i\p{Mn}\p{Mc}\p{Nd}\x{200c}\x{200d}].</p>
<dl> 
<dt>•</dt> 
<dd>\C  </dd>
</dl>
<p>This matches anything except for an identifier continuation character. This is the same as \[^\i\p{Mn}\p{Mc}\p{Nd}\x{200c}\x{200d}].</p>
<ul> <li>\t Tab</li> <li>\n Newline</li> <li>\r Carriage return</li> <li>\b Backspace</li> <li>\a Alert</li> <li>\f Formfeed</li> <li>\e Escape</li> <li>\\ Backslash</li>
</ul>
<dl> 
 

</dl> <h2>Incremental search</h2>
<p>Use <b>Esc S</b> to start an increment search forwards, or <b>Esc R</b> to start an incremental search backwards. As you type the search string, the cursor will jump to the first text that matches the regular expression you have entered so far.</p>
<p>Hit <b>Esc S</b> or <b>Esc R</b> again to find the next occurrence of the text or to switch the direction of the search.</p>
<p><b>^S</b>, <b>^\</b> and <b>^L</b> have the same effect as <b>Esc S</b>. <b>^R</b> has the same effect as <b>Esc R</b>. These keys are to support JMACS.</p>
<p>Hit <b>Backspace</b> to undo the last incremental search action. The last action could be a repeat of a previous search or the entering of a new character.</p>
<p>Use <b>^Q</b> to insert control characters into the search text. Previously, ` could also be used for this.</p>
<p>Hit any other key to exit the increment search.</p> <h2>Goto matching delimiter</h2>
<p>Hit <b>^G</b> to jump between matching delimiters. This works on both character delimiters (like ´(´ and ´)´) and word delimiters for languages like Pascal and Verilog which use &quot;begin&quot; and &quot;end&quot; to delimit blocks. It also works for matching start and end tags in XML. If a word is not known, <b>^G</b> starts a search with the word moved into the search prompt.</p>
<p>For <b>^G</b> to work on word delimiters, the cursor must be positioned on the first letter of the word. So in XML, if the cursor is on the &lt; in &lt;foo&gt;, it will jump to the &gt;. But if it is one the ´f´, it will jump to the matching &lt;/foo&gt;. Likewise, in C, <b>^G</b> will jump between #if, #else and #endif, but you need to position the cursor on the letter, not the ´#´.</p>
<p><b>^G</b> is smart enough to skip delimiters found in quoted or commented-out matter. You need to tell JOE how your language indicates this: see the <b>ftyperc</b> file for examples of how this is done.</p>
<p>The are a number of options which control the behavior of <b>^G</b>. These options control which kinds of comments <b>^G</b> can skip over:</p>
<ul> <li>c_comment</li> <li>cpp_comment</li> <li>pount_comment</li> <li>semi_comment</li> <li>vhdl_comment</li>
</ul>
<dl> 
 

</dl>
<p>These options determine which kinds of strings <b>^G</b> can skip over:</p>
<ul> <li>single_quoted</li> <li>double_quoted</li>
</ul>
<dl> 
 

</dl>
<p>This option allows an annotated syntax file to determine which text can be counted as comments or strings which can be skipped over by <b>^G</b>:</p>
<dl> 
<dt>•</dt> 
<dd>highlighter_context</dd>
</dl>
<p>This option enables the use of syntax files to identify comments and strings which should be skipped over during <b>^G</b> matching. The syntax file states should be annotated with the <b>string</b> and <b>comment</b> keywords for this to work.</p>
<dl> 
<dt>•</dt> 
<dd>text_delimiters</dd>
</dl>
<p>This option provides a list of word delimiters to match. For example, &quot;begin=end:if=elif=else=endif&quot; means that <b>^G</b> will jump between the matching if, elif, else and endif. It will also jump between begin and end.</p>
<p><b>^G</b> has a built-in table for matching character delimiters- it knows that <b>(</b> goes with <b>)</b>.</p>
<p><b>^G</b> has a built-in parser to handle start/end tag matching for XML.</p>
<p> <br/> <i></i></p> <h2>Regions</h2>
<p>If you want to move, copy, save or delete a specific section of text, you can do it with highlighted blocks. First, move the cursor to the start of the section of text you want to work on, and press <b>^K B</b>. Then move the cursor to the character just after the end of the text you want to affect and press <b>^K K</b>. The text between the <b>^K B</b> and <b>^K K</b> should become highlighted. Now you can move your cursor to someplace else in your document and press <b>^K M</b> to move the highlighted text there. <br/> You can press <b>^K C</b> to make a copy of the highlighted text and insert it to where the cursor is positioned. <b>^K Y</b> to deletes the highlighted text. <b>^K W</b>, writes the highlighted text to a file.</p>
<p>A very useful command is <b>^K /</b>, which filters a block of text through a UNIX command. For example, if you select a list of words with <b>^K B</b> and <b>^K K</b>, and then type <b>^K / sort</b>, the list of words will be sorted. Another useful UNIX command for <b>^K /</b>, is <b>tr</b>. If you type <b>^K / tr a-z A-Z</b>, then all of the letters in the highlighted block will be converted to uppercase.</p> <h3>How do I deselect a highlighted region?</h3>
<p>After you are finished with some region operations, you can just leave the highlighting on if you don´t mind it (but don´t accidentally hit <b>^K Y</b>). If it really bothers you, however, just hit <b>^K B ^K K</b>, to turn the highlighting off.</p>
<p>Beginning with JOE 4.2, you can hit <b>^C</b> to cancel the region selection.</p> <h3>New ways of selecting regions</h3>
<p>The classic way is to hit <b>^K B</b> at the beginning and <b>^K K</b> at the end. These set pointers called markb and markk. Once these are set you can jump to markb with <b>Esc B</b> and jump to markk with <b>Esc K</b>.</p>
<p>New way: hit Ctrl-<b>Right Arrow</b> to start selecting rightward. Each time you hit Ctrl-<b>Right Arrow</b>, the block is extended one more to the right. This uses a simple macro: &quot;begin_marking,rtarw,toggle_marking&quot;.</p>
<p>Unfortunately, there is no standard way to get the keysequence given by the terminal emulator when you hit Ctrl-<b>Right Arrow</b>. Instead you have to determine this sequence yourself and enter it directly in the joerc file. Some examples are given for Xterm and gnome-terminal. Hit <b>^Q</b> Ctrl-<b>Right Arrow</b> within JOE to have the sequence shown on your screen. Note that Putty uses <b>Esc Esc [ C</b> which will not appear with <b>^Q Right Arrow</b> (also <b>Esc Esc</b> is the set bookmark command, so you need to unbind it to do this in Putty).</p>
<p>Also you can hit Ctrl-<b>Delete</b> to cut and Ctrl-<b>Insert</b> to paste if the sequence for these keys are known.</p>
<p>The mouse can also be used to select text if mouse support is enabled in JOE.</p> <h2>Indenting program blocks</h2>
<p>Auto-indent mode is toggled with the <b>^T I</b> command. The <b>joerc</b> file is normally set up so that files with names ending with .p, .c or .h have auto-indent mode enabled. When auto-indent mode is enabled and you hit <b>Enter</b>, the cursor will be placed in the same column that the first non-whitespace character was on in the original line.</p>
<p>You can use the <b>^K ,</b> and <b>^K .</b> commands to shift a block of text to the left or right. If no highlighting is set when you give these commands, the program block (as indicated by indentation) that the cursor is located in will be selected, and will be moved by subsequent <b>^K ,</b> and <b>^K .</b> commands.</p>
<p>The number of columns these commands shift by and the character used for shifting can be set through the istep and indentc options. These options are available in the <b>^T</b> menu. Also, <b>^T =</b> can be used to quickly select from a number of common values for indentation step and character.</p>
<p>JOE has a number of additional options related to indenting programs:</p>
<ul> <li>smartbacks <br/> Enable smart backspace and tab. When this mode is set <b>Backspace</b> and <b>Tab</b> indent or unindent based on the values of the istep and indentc options.  </li> <li>smarthome <br/> The <b>Home</b> and <b>^A</b> keys first move the cursor to the beginning of the line, then if hit again, to the first non-blank character.  </li> <li>indentfirst <br/> Smart home goes to first non-blank character first, instead of going to the beginning of the line first.  </li> <li>purify <br/> Fix indentation if necessary before shifting or smart backspace. For example, if indentation uses a mix of tabs and spaces, and indentc is space, then indentation will be converted to all spaces before the shifting operation.  </li> <li>guess_indent <br/> When set, JOE tries to guess the indentation character and indentation step based on the contents of the file. The algorithm is to find the greatest common factor of the three most common indentations found in the file.  </li>
</ul>
<dl> 
 

</dl> <h2>Rectangle mode</h2>
<p>Type <b>^T X</b> to have <b>^K B</b> and <b>^K K</b> select rectangular blocks instead of stream-of-text blocks. This is also known as columnar mode. This mode is useful for moving, copying, deleting or saving columns of text. You can also filter columns of text with the <b>^K /</b> command- if you want to sort a column, for example. The insert file command, <b>^K R</b> is also affected.</p>
<p>When rectangle mode is selected, overtype mode is also useful (<b>^T T</b>). When overtype mode is selected, rectangles will replace existing text instead of getting inserted before it. Also the delete block command (<b>^K Y</b>) will clear the selected rectangle with <b>Spaces</b> and <b>Tabs</b> instead of deleting it. Overtype mode is especially useful for the filter block command (<b>^K /</b>), since it will maintain the original width of the selected column.</p> <h2>Picture mode</h2>
<p>Use <b>^T P</b> to enter or exit picture mode. Picture mode helps with ASCII drawings.</p>
<p>Picture mode controls how JOE handles the case where the cursor is past the ends of lines. This happens when you use the up or down arrow keys to move the cursor from the end of a long line to a short line.</p>
<p>If you attempt to type a character in this case:</p>
<p>If picture mode is off, the cursor will jump to the end of the line and insert it there.</p>
<p>If picture mode is on, the line is filled with spaces so that the character can be inserted at the cursor position.</p> <h2>Windows</h2>
<p>You can edit more than one file at the same time or edit two or more different places of the same file. To do this, hit <b>^K O</b>, to split the screen into two windows. Use <b>^K P</b> or <b>^K N</b> to move the cursor into the top window or the lower window. Use <b>^K E</b> to edit a new file in one of the windows. A window will go away when you save the file with <b>^K X</b> or abort the file with <b>^C</b>. If you abort a file which exists in two windows, one of the window goes away, not the file.</p>
<p>You can hit <b>^K O</b> within a window to create even more windows. If you have too many windows on the screen, but you don´t want to eliminate them, you can hit <b>^K I</b>. This will show only the window the cursor is in, or if there was only one window on the screen to begin with, try to fit all hidden windows on the screen. If there are more windows than can fit on the screen, you can hit <b>^K N</b> on the bottom-most window or <b>^K P</b> on the top-most window to get to them.</p>
<p>If you gave more than one file name to JOE on the command line, each file will be placed in a different window.</p>
<p>You can change the height of the windows with the <b>^K G</b> and <b>^K T</b> commands.</p> <h3>Windowing system model</h3>
<p>JOE has an unusual model for its windowing system. Basically you have a ring of windows, but only a section of this ring may fit on the screen. The windows not on the screen still exist, they are just scrolled off. When you hit <b>^K N</b> on the bottom window of the screen, it scrolls further windows from the ring onto the screen, possibly letting the top window scroll out of view.</p>
<p>Native JOE tries to keep each loaded buffer in a window, so users can find all of the buffers by scrolling through the windows. The <b>explode</b> command (<b>^K I</b>) either expands all windows to the size of the screen so that only one window can fit on the screen, or shrinks them all as much as possible to fit many on the screen.</p>
<p>On the other hand, JOE supports &quot;orphan&quot; buffers- files loaded into the editor, but which are not in a window. <b>^C</b> normally closes a window and discards the buffer that was in it. If you hit <b>^C</b> on the last remaining window, it will normally exit the editor. However, if there are orphan buffers, <b>^C</b> will instead load them into this final window to give you a chance to explicitly discard them. If the <b>orphan</b> option is given on the command line, as in <b>joe -orphan *.c</b>, then JOE only loads the first file into a window and leaves all the rest as orphans.</p>
<p><b>orphan</b> also controls whether the edit command <b>^K E</b> creates a new window for a newly loaded file, or reuses the current window (orphaning its previous occupant).</p>
<p>The <b>bufed</b> command prompts for a name of a buffer to switch into a window. Its completion list will show all buffers, including orphans and buffers which appear in other windows. <b>Esc V</b> and <b>Esc U</b> (<b>nbuf</b> and <b>pbuf</b> commands) allow you to cycle through all buffers within a single window.</p>
<p>Windows maintain a stack of occupants to support the pop-up shell window feature. When a pop-up window is dismissed, the previous buffer is returned to the window.</p> <h2>Scratch buffers</h2>
<p>Scratch buffers are buffers which JOE does not worry about trying to preserve. JOE will not ask to save modified scratch buffers. Pop-up shell windows, the startup log and compile and grep message windows are scratch buffers. You can create your own scratch buffer with the <b>scratch</b> command.</p>
<p>The following commands load scratch buffers:</p>
<ul> <li><b>showlog</b> Show startup log</li> <li><b>mwind</b> Show message window (compile / grep messages from <b>Esc C</b> and <b>Esc G</b> commands).</li>
</ul>
<dl> 
 

</dl> <h2>Keyboard macros</h2>
<p>Macros allow you to record a series of keystrokes and replay them with the press of two keys. This is useful to automate repetitive tasks. To start a macro recording, hit <b>^K [</b> followed by a number from 0 to 9. The status line will display (Macro n recording...). Now, type in the series of keystrokes that you want to be able to repeat. The commands you type will have their usual effects. Hit <b>^K ]</b> to stop recording the macro. Hit <b>^K</b> followed by the number you recorded the macro in to execute one iteration of the key-strokes.</p>
<p>For example, if you want to put &quot;**&quot; in front of a number of lines, you can type:</p>
<p><b>^K [ 0 ^A **</b><i>down arrow\</i> <b>^K ]</b></p>
<p>Which starts the macro recording, moves the cursor to the beginning of the line, inserts &quot;**&quot;, moves the cursor down one line, and then ends the recording. Since we included the key-strokes needed to position the cursor on the next line, we can repeatedly use this macro without having to move the cursor ourselves, something you should always keep in mind when recording a macro.</p> <h3>Keyboard macro subroutines</h3>
<p>If you find that the macro you are recording itself has a repeated set of key-strokes in it, you can record a macro within the macro, as long as you use a different macro number. Also you can execute previously recorded macros from within new macros.</p> <h3>Query suspend</h3>
<p>If your macro includes a prompt for user input, and you want the user to fill in the prompt every time the macro is executed, hit <b>^K ?</b> at the point in the macro recording where the user action is required. Keyboard input will not be recorded at this point. When the user completes the prompt, macro recording will continue.</p>
<p>When the macro is executed, the macro player will pause at the point where <b>^K ?</b> was entered to allow user input. When the user completes the prompt, the player continues with the rest of the macro.</p> <h3>Repeat</h3>
<p>You can use the repeat command, <b>^K \</b>, to repeat a macro, or any other edit command or even a normal character, a specified number of times. Hit <b>^K \</b>, type in the number of times you want the command repeated and press <b>Enter</b>. The next edit command you now give will be repeated that many times. For example, to delete the next 20 lines of text, type:</p>
<p><b>^K \ 20</b><i>return</i><b>^Y</b></p> <h2>Macros and commands</h2>
<p>A macro is a comma separated list of commands. When the macro is executed, each command is executed until either the end of the list is reached, or one of the commands fails (non-zero return value from the command). Failed commands beep if you have beeps enabled (<b>^T B</b>).</p>
<p>Hit <b>Esc D</b> to insert the current set of keyboard macros as text into the current buffer. For example, the &quot;**&quot; insert macro above looks like this:</p>
<dl> 
 
<dd> <pre>home,&quot;**&quot;,dnarw ^K 0    Macro 0</pre> </dd> 
 

</dl>
<p>You could insert this into your .joerc file and change the key sequence (the <b>K 0</b>) to something more permanent.</p> <h3>Define your own</h3>
<p>You can bind macros to key sequences or define your own named macros in the joerc file. For example, this will define a macro called <b>foo</b>:</p>
<dl> 
 
<dd> <pre>:def foo eof,bol</pre> </dd> 
 

</dl>
<p><b>foo</b> will position the cursor at the beginning of the last line of the file. <b>eof</b> jumps to the end of the file. <b>bol</b> jumps to the beginning of a line. Once a macro has been named this way it will show up in the completion list of the <b>Esc X</b> command prompt.</p> <h3>Command prompt</h3>
<p>You can execute a macro directly by typing it into the command prompt. Hit <b>Esc X</b> to bring up the command prompt. Hit <b>Tab</b> at this prompt for a completion list of all available commands.</p>
<p>Here is a <i>complete list of commands</i>.</p> <h3>Macro don´t stop modifier</h3>
<p>Sometimes, you expect commands to sometimes fail, but want the rest of the commands in the list to be executed anyway. To mark a command which is allowed to fail, postfix it with ´!´. For example, here a macro which hits down page in the window above:</p>
<dl> 
 
<dd> <pre>prevw,pgdn!,nextw</pre> </dd> 
 

</dl>
<p>If prevw fails, the macro is aborted as usual. Even if pgdn fails (already at end of buffer), nextw will be executed so that the cursor is returned to the original window.</p> <h3>Macro repeat argument modifiers</h3>
<p>Repeat arguments can be specified with <b>^K \</b>. When a command is executed with a repeat argument, it is repeatedly executed the specified number of times. If the repeat argument is negative, an opposite command (if one exists) is executed instead. For example, if you repeat &quot;rtarw&quot; -3 times, &quot;ltarw&quot; will be repeated 3 times. If a negative argument is given for a command which does not have an opposite, the repeat argument is ignored.</p>
<p>Normally, if a repeat argument is specified for a macro, the macro is simply repeated the given number of times. If a negative argument is given, the argument is ignored.</p>
<p>Sometimes you want to allow negative arguments for macros and have their behavior modified. To do this, postfix each command within the macro which should be switched to its opposite for negative arguments with ´-´. For example, here is the page down other window macro:</p>
<dl> 
 
<dd> <pre>prevw,pgdn-!,nextw</pre> </dd> 
 

</dl>
<p>Now if you execute this with an argument of -2, it will be repeated twice, but pgup will be executed instead of pgdn. (note that several postfix modifiers can be placed after each command).</p>
<p>Sometimes when a repeat argument is given to macro, you want only one of the commands in the list to be repeated, not the entire macro. This can be indicated as follows:</p>
<dl> 
 
<dd> <pre>prevw,pgdn#!,nextw</pre> </dd> 
 

</dl>
<p>If this is executed with an argument of 2, prevw is executed once, pgdn is executed twice, and nextw is executed once.</p>
<p>Finally, even more complex semantics can be expressed with the &quot;if&quot; command:</p>
<dl> 
 
<dd> <pre>if~,&quot;arg&lt;0&quot;,then,
    ltarw,
else,
    rtarw,
endif</pre> </dd> 
 

</dl>
<p>When the macro is executed, the &quot;arg&quot; math variable is set to the given repeat argument. The &quot;argset&quot; variable is set to true if the user set an argument, even if it´s 1. If no argument was given, argset is false.</p>
<p>If any command in the list is postfixed with ~ (if above), the macro is not repeated, even if there is an argument. ´arg´ is still set to the given repeat count, however.</p> <h3>´psh´/´query´ interaction</h3>
<p>The ´psh´ command saves the <b>^K B</b> and <b>^K K</b> positions on a stack. When the macro completes, (or when the ´pop´ command is called) the positions are restored.</p>
<p>The ´query´ command suspends macro execution until the current dialog is complete. It also suspends the automatic ´pop´ which happens at the end of a macro- so if the macro ends in a dialog you often want to call ´query´ to prevent the <b>^K B</b> <b>^K K</b> positions from being restored too early.</p> <h2>Tags search</h2>
<p>If you are editing a large C program with many source files, you can use the <b>ctags</b> program to generate a <b>tags</b> file. This file contains a list of program symbols and the files and positions where the symbols are defined.</p>
<p>First, create the tags file with the &quot;ctags&quot; program. For example:</p>
<dl> 
 
<dd> <pre>ctags *.c *.h</pre> </dd> 
 

</dl>
<p>This will create a file called &quot;tags&quot; in the current directory.</p>
<p>JOE looks for the &quot;tags&quot; file in the current directory. If there is none, it will try to open the file specified by the TAGS environment variable.</p>
<p>Paths in the tags file are always relative to location of the tags file itself.</p>
<p>The tags file contains a list of identifier definition locations in one of these formats:</p>
<dl> 
 
<dd> <pre>identifier filename /search-expression/[;comments]
identifier filename ?search-expression?[;comments]
identifier filename line-number[;comments]</pre> </dd> 
 

</dl>
<p>Some versions of ctags include class-names in the identifiers:</p>
<dl> 
 
<dd> <pre>class::member</pre> </dd> 
 

</dl>
<p>In this case, JOE will match on any of these strings:</p>
<dl> 
 
<dd> <pre>member
::member
class::member</pre> </dd> 
 

</dl>
<p>Some versions of ctags include a filename in the identifier:</p>
<dl> 
 
<dd> <pre>filename:identifier</pre> </dd> 
 

</dl>
<p>In this case JOE will only find the identifier if the buffer name matches the filename.</p>
<p>The search-expression is a vi regular expression, but JOE only supports the following special characters:</p>
<dl> 
 
<dd> <pre>^ at the beginning means expression starts at beginning of line
$ at the end means expression ends at end of line
\x quote x (suppress meaning of /, ?, ^ or $)</pre> </dd> 
 

</dl>
<p>Type <b>^K ;</b> to bring up a tags search prompt. If the cursor had been on an identifier, the prompt is pre-loaded with it. Tab completion works in this prompt (it uses the tags file to find completions).</p>
<p>When you hit <b>Enter</b>, the tags search commences:</p>
<p>If there is one and only one match, JOE will jump directly to the definition.</p>
<p>If there are multiple matches, then the behavior is controlled by the notagsmenu option. If notagsmenu is enabled JOE jumps to the first definition. If you hit <b>^K ;</b> again before hitting any other keys, JOE jumps to the next definition, and so on. The &quot;tagjump&quot; command also performs this function.</p>
<p>If notagsmenu is disabled, JOE brings up a menu of all the matches. You select the one you want and JOE jumps to it. If you hit <b>^K ;</b> again before hitting any other keys, the same menu re-appears with the cursor left in the original location.</p>
<p>You can hit <b>^K -</b> to move the cursor back to the original location before the tags search (often <b>^C</b> will work as well).</p>
<p>Since <b>^K ;</b> loads the definition file into the current window, you probably want to split the window first with <b>^K O</b>, to have both the original file and the definition file loaded.</p> <h2>Calculator</h2>
<p>JOE has a built-in calculator which can be invoked with <b>Esc M</b>.</p> <h3>Math functions</h3>
<p>sin, cos, tan, exp, sqrt, cbrt, ln, log, asin, acos, atan, sinh, cosh, tanh, asinh, acosh, atanh, int, floor, ceil, abs, erf, erfc, j0, j1, y0, y1</p> <h3>Variables</h3>
<ul> <li>e <br/> Set to ´e´  </li> <li>pi <br/> Set to ´pi´  </li> <li>top <br/> Set to line number of top window line  </li> <li>lines <br/> Set to number of lines in file  </li> <li>line <br/> Set to current line number  </li> <li>col <br/> Set to current column number  </li> <li>byte <br/> Set to current byte number  </li> <li>size <br/> Set to buffer size  </li> <li>height <br/> Set to window height  </li> <li>width <br/> Set to window width  </li> <li>char <br/> Set to ASCII val of character under cursor  </li> <li>markv <br/> True if there is a valid block set (^KB ... ^KK)  </li> <li>rdonly <br/> True if file is read-only  </li> <li>arg <br/> Current repeat argument  </li> <li>argset <br/> True if a repeat argument was given  </li> <li>is_shell <br/> True if executed in an active shell window  </li> <li>no_windows <br/> No. buffer windows on the screen  </li> <li>ans <br/> Result of previous expression  </li>
</ul>
<dl> 
 

</dl> <h3>Commands</h3>
<ul> <li>hex <br/> Hex display mode  </li> <li>dec <br/> Decimal display mode  </li> <li>ins <br/> Insert ´ans´ into buffer  </li> <li>sum <br/> Sum of numbers in block  </li> <li>cnt <br/> Count numbers in block  </li> <li>avg <br/> Average value of numbers in block  </li> <li>dev <br/> Standard deviation of numbers in block  </li> <li>eval <br/> Evaluate math expressions in block (or whole file if no block set).  </li> <li>joe(...) <br/> Execute a JOE macro (argument in same format as joerc file macros). Return value of JOE macro is returned (for macro success, return true (non-zero)).  </li>
</ul>
<dl> 
 

</dl>
<p>For example:</p>
<dl> 
 
<dd> <pre>joe(sys,&quot;[ 1 == 1 ]&quot;,rtn)</pre> </dd> 
 

</dl>
<p>([ 1 == 1 ]) is a shell command. &quot;[&quot; is a synonym for the &quot;test&quot; UNIX command.</p>
<p>Returns true.</p>
<p>Remember: argument for JOE macro command &quot;if&quot; is a math expression. So for example, the macro:</p>
<dl> 
 
<dd> <pre>if,&quot;joe(sys,\&quot;[ 1 == 1 ]\&quot;,rtn)&quot;,then,&quot;TRUE&quot;,endif</pre> </dd> 
 

</dl>
<p>Types TRUE into the buffer.</p> <h3>Operators:</h3>
<ul> <li>!x <br/> Logical not of x.  </li> <li>x <br/> Raise x to power of y.  </li> <li>a*b <br/> Multiply.  </li> <li>a/b <br/> Divide.  </li> <li>a%b <br/> Modulus.  </li> <li>a+b <br/> Add.  </li> <li>a-b <br/> Subtract.  </li> <li>a&lt;b <br/> True if a is less than b.  </li> <li>a&lt;=b <br/> True if a is less than or equal to b.  </li> <li>a&gt;b <br/> True if a is greater than b.  </li> <li>a&gt;=b <br/> True if a is greater than or equal to b.  </li> <li>a==b <br/> True if a equals b.  </li> <li>a!=b <br/> True if a does not equal b.  </li> <li>a&amp;&amp;b <br/> True if both a and b are true.  </li> <li>a||b <br/> True if ether a or b are true.  </li> <li>a?b:c <br/> If a is true return b, otherwise return c.  </li> <li>a=b <br/> Assign b to a.  </li> <li>a:b <br/> Execute a, then execute b.  </li>
</ul>
<dl> 
 

</dl>
<dl> 
<dt>&amp;&amp;, || and ? : work as in C and sh as far as side effects: if the</dt> 
 
<dt>left side of &amp;&amp; is false, the right side is not evaluated.</dt> 
<dd>is expression separator.</dd>
</dl> <h2>Shell windows</h2>
<p>Hit <b>^K ´</b> to run a command shell in one of JOE´s windows. When the cursor is at the end of a shell window (use <b>^K V</b> if it´s not), whatever you type is passed to the shell instead of the buffer. Any output from the shell or from commands executed in the shell is appended to the shell window (the cursor will follow this output if it´s at the end of the shell window). This command is useful for recording the results of shell commands- for example the output of <b>make</b>, the result of <b>grep</b>ping a set of files for a string, or directory listings from <b>FTP</b> sessions. Besides typeable characters, the keys <b>^C</b>, <b>Backspace</b>, <b>Del</b>, <b>Return</b> and <b>^D</b> are passed to the shell. Type the shell <b>exit</b> command to stop recording shell output. If you press <b>^C</b> in a shell window, when the cursor is not at the end of the window, the shell is <b>kill</b>ed.</p>
<p>If you use Bash, you can hit: <b>^Q Up Arrow</b> and <b>^Q Down Arrow</b> to scroll through Bash´s history buffer. Other keys work as well: try <b>^Q ^A</b> to go to beginning of line or <b>^Q ^E</b> to go to end of line. Unfortunately JOE only emulates a dumb terminal, so you have to use a lot of imagination to do any editing beyond hitting backspace.</p>
<p>In general, any character quoted with <b>^Q</b> is sent to the shell.</p>
<p>Also sent to the shell: <b>Tab</b>, <b>Backspace</b>, <b>Enter</b>, <b>^C</b> and <b>^D</b>.</p>
<p> <br/> <i></i></p> <h2>Pop-up shell windows</h2>
<p>Hit F1 - F4 to open and switch between shell windows.</p>
<p>Pop-up shell windows use a full terminal emulator so that when you type &quot;man ls&quot; it´s formatted correctly (it works well enough so that some interactive programs can be used). Even so, the shell window is still an edit buffer.</p>
<p>The old shell window (with no terminal emulation) still exists: use <b>^K ´</b> to invoke it as usual. This is useful to see control sequences emitted by a program.</p>
<p>More of the keys get passed to the running program in pop-up shell windows compared with the older one. There is a :vtshell section of the joerc file to control which ones. In particular arrow keys and Ctrl-C are passed to the program. It means you can easily step through bash history with the arrow keys, or abort programs the normal way with Ctrl-C.</p>
<p>On the other hand, loss of Ctrl-C means it´s less obvious how to close the window. One way is to move the cursor off of the shell data entry point (with Ctrl-P), and then hit Ctrl-C. Another is to hit <b>^K Q</b>. Finally, you can type ´pop´ at the command prompt.</p>
<p>If you need to pass a key to the shell that JOE normally uses, quote it. For example, if you invoke &quot;emacs -nw&quot; in the shell window, you can exit it with:</p>
<dl> 
 
<dd> <pre>^Q ^X ^C</pre> </dd> 
 

</dl>
<p>To quickly position the cursor back to the point where data is entered into the shell, hit <b>^K V</b>.</p>
<p>When you open a shell window, a JOE-specific startup-script is sourced. It´s located in /etc/joe/shell.sh (also /etc/joe/shell.csh). It contains some aliases which allow you to control JOE with fake shell commands. I have these commands so far:</p>
<ul> <li>clear <br/> erase shell window (delete buffer contents)  </li> <li>joe file <br/> edit a file in JOE  </li> <li>math 1+2 <br/> evaluate equation using JOE´s calculator  </li> <li>cd xyz <br/> change directory, keep JOE up to date  </li> <li>markb <br/> same as ^KB  </li> <li>markk <br/> same as ^KK  </li> <li>mark command <br/> execute shell command, mark it´s output  </li> <li>parse command <br/> execute shell command, parse it´s output for file names and line numbers (for find or grep)  </li> <li>parser comman <br/> execute shell command, parse it´s output for errors (for gcc)  </li> <li>release <br/> release parsed errors  </li> <li>pop <br/> dismiss shell window (same as ^K Q)  </li>
</ul>
<dl> 
 

</dl>
<p>These work by emitting an escape sequence recognized by the terminal emulator: <b>Esc { joe_macro }</b>. When this is received, the macro is executed. For security, only macros defined in the joerc file which begin with &quot;shell_&quot; can be executed this way.</p> <h3>Use cases</h3>
<p>Pop-up shell windows have a number of nice use cases:</p>
<dl> 
<dt>•</dt> 
<dd>Use it to browse manual pages</dd>
<dd>Hit F1 and type &quot;man fopen&quot;. Use ´b´ (´u´) and space to control <i>more</i> (or <i>less</i>) while viewing the manual. You can leave the manual on the screen in one window while editing in another window.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>Use it to switch directories</dd>
<dd>Hit F1 and navigate to the directory while using <i>cd</i>. Once you are in the right place, hit <b>^K E</b> to load a file (or type &quot;edit file&quot; from the shell).</dd></dl>
<dl> 
<dt>•</dt> 
<dd>Use it in conjunction with the error parser to find files</dd>
<dd>Hit F1 and navigate to a directory. Use grep or find (or both) to generate a list of files):</dd> 
 
 
 
<dd> <pre>        parse grep -n FIXME *.c</pre> </dd></dl>
<p>Or:</p>
<dl> 
 
<dd> <pre>        markb; find . | xargs grep -n FIXME; markk; parse</pre> </dd> 
 

</dl>
<p>(Note that you can´t say this:</p>
<dl> 
 
<dd> <pre>        parse find . | xargs grep -n FIXME</pre> </dd> 
 

</dl>
<p>...the issue is that only the words to the left of the pipe symbol are passed as arguments to the parse command).</p>
<p>Now use <b>^P</b> to position the cursor on one of the lines of the list. Hit <b>Esc Space</b> to have JOE edit the file and jump to the specified line (also you can use <b>Esc -</b> and <b>Esc =</b> to step through the list).</p>
<dl> 
<dt>•</dt> 
<dd>Use it in conjunction with search and replace to edit many files</dd>
<dd>Once JOE has a list of files (from above), use search and replace with the ´e´ option to visit all of them:</dd> 
 
 
 
<dd> <pre>        ^K F
           Find: &lt;text&gt;
           Options: re
           Replace: &lt;replacement text&gt;</pre> </dd></dl>
<dl> 
<dt>•</dt> 
<dd>Build your project</dd>
</dl>
<p>Easily capture errors from a build with:</p>
<dl> 
 
<dd> <pre>        parserr make</pre> </dd> 
 

</dl>
<p>Hit <b>Esc =</b> and <b>Esc -</b> to step through the errors.</p> <h3>How it works..</h3>
<ul> <li>There is a new mode &quot;ansi&quot;. (<b>Esc X</b> mode ansi). When this mode is enabled, the screen updater hides escape sequences which are in the buffer. Otherwise you get a big mess from the sequences surrounding colored output from ´ls´.</li> <li>There is a new built-in syntax: &quot;ansi&quot;. (<b>^T Y</b> ansi). This syntax parses the ANSI color control sequences so that text gets colored.</li> <li>There is a terminal emulator to interpret control sequences from the shell program. It emulates a terminal by modifying the contents of an edit buffer.</li> <li>When the edit window is resized we tell the shell by issuing the TIOCSSIZE or TIOCSWINSZ ioctl. This way, the program running in the shell knows the window size.</li>
</ul>
<dl> 
 

</dl> <h2>Compiler and grep/find parsers</h2>
<p>JOE has two parsers which can be used to generate the error list (list of file names / line numbers).</p>
<p>The &quot;parserr&quot; command parses the entire buffer, or if the block is set, just the highighted block for compiler error messages. The messages should be in this format:</p>
<dl> 
 
<dd> <pre>&lt;junk&gt; file.name &lt;junk&gt; line-number &lt;junk&gt; : &lt;junk&gt;</pre> </dd> 
 

</dl>
<p>The file name needs to be made of numbers, letters, ´/´, ´.´ and ´-´. It must have at leat one ´.´ in it. There needs to be a colon somewhere after the line number. Lines not in this format are ignored.</p>
<p>The &quot;gparse´ command parses the entire buffer, or if the block is set, just the highlighted block for a list of filenames or filenames with line numbers from &quot;grep -n&quot;, &quot;find&quot; and similar programs.</p>
<dl> 
 
<dd> <pre>filename
filename:&lt;junk&gt;
filename:line-number:&lt;junk&gt;</pre> </dd> 
 

</dl>
<p>Once JOE has the error list, there are a number of things you can do with it:</p>
<ul> <li>Visit the files/locations in the list with <b>Esc -</b> and <b>Esc =</b></li> <li>Search and replace across all files in the list by using the ´e´ search and replace option.</li> <li>Clear the list by using the &quot;release&quot; command.</li>
</ul>
<dl> 
 

</dl>
<p>Also, you can use <b>Esc Space</b> (´jump´ command) to parse the line the cursor is on and jump to the parsed filename and line number. ´jump´ uses the grep/find parser unless ´parserr´ had been previously issued in the buffer.</p> <h3>Grep-find</h3>
<p>Hit <b>Esc G</b> to bring up the prompt. Enter a command which results in file names with line numbers, for example: ´grep -n fred *.c´. This will list all instances of ´fred´ in the *.c files. You need the ´-n´ to get the line numbers.</p>
<p>Now you can hit <b>Esc Space</b> on one of the lines to jump to the selected file. Also, you can use <b>Esc =</b> and <b>Esc -</b> to step through each line.</p> <h3>Compile</h3>
<p>Hit <b>Esc C</b> to save all modified files and then bring up the compile prompt. Enter the command you want to use for the compiler (typically &quot;make -w&quot;). The compiler will run in a shell window. When it´s complete, the results are parsed.</p>
<p>The ´-w´ flag should be given to &quot;make&quot; so that it prints messages whenever it changes directories. The message are in this format:</p>
<dl> 
 
<dd> <pre>make[1]: Entering directory `/home/jhallen/joe-editor-mercurial/joe´</pre> </dd> 
 

</dl>
<p>If there are any errors or warnings from the compiler you can hit <b>Esc Space</b> on one of the lines to jump to the selected file. Also, you can use <b>Esc =</b> and <b>Esc -</b> to step through each line.</p> <h2>Syntax highlighting</h2>
<p>To enable highlight use <b>^T H</b>.</p>
<p>To select the syntax, use <b>^T Y</b>. You can hit <b>Tab</b> <b>Tab</b> at the prompt for a completion list.</p>
<p>JOE tries to determine the syntax to use based on the name and contents of the file. The configuration file /etc/joe/ftyperc contains the definitions.</p>
<p>Each syntax is defined by a file located /usr/share/joe/syntax/.</p> <h2>How JOE syntax highlighting works</h2>
<p><i>from c.jsf </i><i>http://joe-editor.hg.sourceforge.net/hgweb/joe-editor/joe-editor/file/tip/syntax/c.jsf.in</i>, slightly modified</p>
<p>A deterministic state machine that performs lexical analysis of the target language is provided in a syntax file. (This is the &quot;assembly language&quot; of syntax highlighting. A separate program could in principal be used to convert a regular expression NFA syntax into this format).</p>
<p>Each state begins with:</p>
<dl> 
 
<dd> <pre>:&lt;name&gt; &lt;color-name&gt; &lt;context&gt;</pre> </dd> 
 

</dl>
<p><i>name\</i> is the state´s name.</p>
<p><i>color-name\</i> is the color used for characters eaten by the state (really a symbol for a user definable color).</p>
<p><i>context\</i> tells JOE if the current character is part of a comment or a string. This allows JOE to skip over comments and strings when matching characters such as parentheses. To use this feature, the highlighter_context option must be applied to the files highlighted by the corresponding syntax. To apply the option, add it to ftyperc for those file entries.</p>
<p>The valid contexts are:</p>
<ul> <li>comment This character is part of a comment. Example: /* comment */</li> <li>string This character is part of a string. Examples: &quot;string&quot; ´c´ ´string´</li>
</ul>
<dl> 
 

</dl>
<p>The comment and string delimiters themselves should be marked with the appropriate context. The context is considered to be part of the color, so the recolor=-N and recolormark options apply the context to previous characters.</p>
<p>The first state defined is the initial state.</p>
<p>Within a state, define transitions (jumps) to other states. Each jump has the form:</p>
<dl> 
 
<dd> <pre>    &lt;character-list&gt; &lt;target-state-name&gt; [&lt;option&gt;s]</pre> </dd> 
 

</dl>
<p>There are three ways to specify <i>character-list\</i>s, either <b>*</b> for any character not otherwise specified, <b>%</b> or <b>&amp;</b> to match the character in the delimiter match buffer (<b>%</b> matches the saved character exactly, while <b>&amp;</b> matches the opposite character, for example ( will match ) when <b>&amp;</b> is used) or a literal list of characters within quotes (ranges and escape sequences allowed: see <i>Escape Sequences</i>). When the next character matches any in the list, a jump to the target-state is taken and the character is eaten (we advance to the next character of the file to be colored).</p>
<p>The * transition should be the first transition specified in the state.</p>
<p>There are several options:</p>
<ul> <li><b>noeat</b> - Do not eat the character, instead feed it to the next state (this tends to make the states smaller, but be careful: you can make infinite loops). ´noeat´ implies ´recolor=-1´.</li> <li><b>recolor=-N</b> - Recolor the past N characters with the color of the target-state. For example once /* is recognized as the start of C comment, you want to color the /* with the C comment color with recolor=-2.</li> <li><b>mark</b> - Mark beginning of a region with current position.</li> <li><b>markend</b> - Mark end of region.</li> <li><b>recolormark</b> - Recolor all of the characters in the marked region with the color of the target-state. If markend is not given, all of the characters up to the current position are recolored. Note that the marked region can not cross line boundaries and must be on the same line as recolormark.</li> <li><b>buffer</b> - Start copying characters to a string buffer, beginning with this one (it´s OK to not terminate buffering with a matching ´strings´, ´istrings´ or ´hold´ option- the buffer is limited to leading 23 characters).</li> <li><b>save_c</b> - Save character in delimiter match buffer.</li> <li><b>save_s</b> - Copy string buffer to delimiter match buffer.</li> <li><b>strings</b> - A list of strings follows. If the buffer matches any of the given strings, a jump to the target-state in the string list is taken instead of the normal jump.</li> <li><b>istrings</b> - Same as strings, but case is ignored. Note: strings and istrings should be the last option on the line. They cause any options which follow them to be ignored.</li> <li><b>hold</b> - Stop buffering string- a future ´strings´ or ´istrings´ will look at contents of buffer at this point. Useful for distinguishing commands and function calls in some languages ´write 7´ is a command ´write (´ is a function call- hold lets us stop at the space and delay the string lookup until the ( or 7.</li>
</ul>
<dl> 
 

</dl>
<p>The format of the string list is:</p>
<dl> 
 
<dd> <pre>    &quot;string&quot;   &lt;target-state&gt; [&lt;options&gt;s]
    &quot;string&quot;   &lt;target-state&gt; [&lt;options&gt;s]
    &quot;&amp;&quot;        &lt;target-state&gt; [&lt;options&gt;s]   # matches contents of delimiter match buffer
    done</pre> </dd> 
 

</dl>
<p>(all of the options above are allowed except &quot;strings&quot;, &quot;istrings&quot; and &quot;noeat&quot;. noeat is always implied after a matched string).</p>
<p>Weirdness: only states have colors, not transitions. This means that you sometimes have to make dummy states with</p>
<dl> 
 
<dd> <pre>    *    &lt;next-state&gt;    noeat</pre> </dd> 
 

</dl>
<p>just to get a color specification.</p>
<p>Delimiter match buffer is for perl and shell: a regex in perl can be s&lt;..&gt;(...) and in shell you can say: &lt;&lt;EOS ....... EOS. The idea is that you capture the first delimiter into the match buffer (the &lt; or first &quot;EOS&quot;) and then match it to the second one with &quot;&amp;&quot; in a string or character list.</p> <h3>Subroutines</h3>
<p>Highlighter state machines can now make subroutine calls. This works by template instantiation: the called state machine is included in your current state machine, but is modified so that the return address points to the called. There is still no run-time stack (the state is represented as a single integer plus the saved delimiter string).</p>
<p>Recursion is allowed, but is self limited to 5 levels.</p>
<p><b>Note:</b> this recursion limit is obsolete. Subroutines now do use a stack so the call-depth is limitless.</p>
<p>To call a subroutine, use the ´call´ option:</p>
<dl> 
 
<dd> <pre>    &quot;\&quot;&quot;    fred    call=string(dquote)</pre> </dd> 
 

</dl>
<p>The subroutine called ´string´ is called and the jump to ´fred´ is ignored. The ´dquote´ option is passed to the subroutine.</p>
<p>If you use recolor along with call, the color used is that of the first state of the subroutine.</p>
<p>The subroutine itself returns to the caller like this:</p>
<dl> 
 
<dd> <pre>    &quot;\&quot;&quot;    whatever    return</pre> </dd> 
 

</dl>
<p>If we´re in a subroutine, it returns to the target state of the call (&quot;fred&quot; in the above example). If we´re not in a subroutine, it jumps to &quot;whatever&quot;.</p>
<p>If you use recolor along with return, the color used is from the returned state (&quot;fred&quot; in the example above).</p>
<p>There are several ways of delimiting subroutines which show up in how it is called. Here are the options:</p>
<ul> <li><b>call=string()</b> - A file called string.jsf is the subroutine. The entire file is the subroutine. The starting point is the first state in the file.</li> <li><b>call=library.string()</b> - A file called library.jsf has the subroutine. The subroutine within the file is called string.</li> <li><b>call=.string()</b> - There is a subroutine called string in the current file.</li>
</ul>
<dl> 
 

</dl>
<p>When a subroutine is within a file, but is not the whole file, it is delimited as follows:</p>
<dl> 
 
<dd> <pre>.subr string
    </pre> </dd> 
 

</dl>
<p>Option flags can be passed to subroutines which control preprocessor-like directives. For example:</p>
<dl> 
 
<dd> <pre>.ifdef dquote
    &quot;\&quot;&quot;    idle    return
    &quot;´&quot;     idle    return</pre> </dd> 
 

</dl>
<p>.else is also available. .ifdefs can be nested.</p>
<p> <br/> <i></i></p> <h2>The joerc file</h2>
<p><b>^T</b> options, the help screens and the key-sequence to editor command bindings are all defined in JOE´s initialization file. If you make a copy of this file (which normally resides in <b>/etc/joe/joerc</b>) to <b>$HOME/.joerc</b>, you can customize these setting to your liking. The syntax of the initialization file should be fairly obvious and there are further instructions in it.</p>
<p>The <b>joerc</b> file has a directive to include another file (:include). This facility is used to include a file called <b>ftyperc</b> (usually located in <b>/etc/joe/ftyperc</b>). <b>ftyperc</b> has the file type table which determines which local options (including syntax for the highlighter) are applied to each file type.</p> <h3>Initialization file loading sequence</h3>
<p>If the path for an initialization file begins with ´/´ (you can specify this with the include directive), JOE only tries to load it from the absolute path. Otherwise, JOE tries to load initialization files (the joerc file and any files included in it, typically ftyperc) from three places:</p>
<ul> <li>&quot;$HOME/.joerc&quot; - The user´s personalized joerc file.</li> <li>&quot;/etc/joe/joerc&quot; - The system´s joerc file. The exact path is fixed during the build, and is determined by the --sysconfdir configure script option.</li> <li>&quot;*joerc&quot; - Built-in file This means JOE searches for the file in a table of files linked in with the JOE binary (they are in the builtins.c file). A built-in joerc file is provided so that the editor will run in cases where system´s joerc is inaccessible.</li>
</ul>
<dl> 
 

</dl>
<p>If the system´s joerc file is newer than the user´s joerc file, JOE will print a warning in the startup log. Previous versions of JOE would prompt the user for this case- the idea was that JOE may be unusable with an out of date initialization file.</p> <h3>joerc file sections</h3>
<p>The <b>joerc</b> file is broken up into a number of sections:</p>
<ul> <li>Global options Options which are not file specific, like <b>noxon</b>.</li> <li>File name and content dependent options Options which depend on the file type, such as <b>autoindent</b>. The <b>ftyperc</b> file is included in this section.</li> <li><b>^T</b> menu system definition Use :defmenu to define a named menu of macros. The <b>menu</b> command brings up a specific named menu. <b>^T</b> is a macro which brings up the root menu: <b>menu,&quot;root&quot;,rtn</b>.</li> <li>Help screen contents Each help screen is named. The name is used to implement context dependent help.</li> <li>Key bindings Key binding tables are defined. You can define as many as you like (you can switch to a specific one with the <b>keymap</b> command), but the following must be provided:</li> <li><b>main</b> Editing windows</li> <li><b>prompt</b> Prompt windows</li> <li><b>query</b> Single-character query prompts</li> <li><b>querya</b> Single-character query for quote</li> <li><b>querysr</b> Single-character query for search and replace</li> <li><b>shell</b> Shell windows</li> <li><b>vtshell</b> Terminal emulator shell windows</li>
</ul>
<dl> 
 
 
 

</dl>
<p>Key binding tables can inherit bindings from already defined tables. This allows you to group common key bindings into a single table which is inherited by the others.</p> <h3>Mode command</h3>
<p>Many options can be controlled with the <b>^T</b> menu. This menu is defined in the joerc file. Each option in the <b>^T</b> menu just executes a macro. Usually the macro is the mode command. You can execute the mode command directly with:</p>
<dl> 
 
<dd> <pre>Esc X mode &lt;enter&gt;</pre> </dd> 
 

</dl>
<p>Hit <b>Tab</b> <b>Tab</b> for a completion list of all options.</p> <h3>Menu command</h3>
<p>This command calls up a named menu of macros which was defined in the <b>joerc</b> file.</p>
<dl> 
 
<dd> <pre>Esc X menu &lt;enter&gt;</pre> </dd> 
 

</dl>
<p>As usual, hit <b>Tab</b> <b>Tab</b> at the prompt for a completion list of the menus which exist.</p>
<p><b>^T</b> is bound to the simple macro <b>menu,&quot;root&quot;,rtn</b>- it brings up the root of the options menu system.</p> <h2>Xterm Mouse support</h2>
<p>There are two levels of mouse support. The -mouse option enables the first level, which will work with any stock Xterm. If -joexterm is also set, mouse support is enhanced, but you need a recent version of XTerm, and it needs to be ./configured with the --enable-paste64 option.</p>
<p>When -mouse is set, you can:</p>
<ul> <li>Left-click in a text window to set the cursor position. Left-click in a different window to move the cursor to a different window.</li> <li>Select text with the mouse. Left-click and drag to select some text- it will be as if you had used <b>^K B</b> and <b>^K K</b> to mark it. Left-click (but don´t drag) to position the cursor somewhere else. Middle click to copy the selected text to the cursor- it will be as if you had hit <b>^K C</b>. If you drag past the edge of the text window, the window will auto-scroll to select more text. Unfortunately, Xterm does not send any codes when the cursor is outside of the Xterm frame itself, so this only works if the mouse is still contained within the Xterm frame. I´ve sent a patch to the Xterm maintainer to improve this, but he has not taken it yet.</li> <li>Resize windows with the mouse: click and hold on a status line dividing two windows to move it.</li> <li>Select menu entries (such as any completion menu or the <b>^T</b> options menu): click on the menu item to position the cursor on it. Double-click on a menu item to select it (same as hitting return with cursor on it).</li> <li>If your mouse has a wheel, turning the wheel will scroll the window with the cursor.</li>
</ul>
<dl> 
 

</dl>
<p>Unfortunately, when -mouse is selected, cut and paste between X windows does not work as it normally does in a shell window (left-click and drag to select, middle click to paste). Instead, you have to hold the shift key down to do this: shift-left-click and drag to select, and shift-middle click to paste. Note that pasting text into JOE this way has problems: any ` characters will get messed up because ` means quote the following control character. Also if auto-indent is enabled, pasted text will not be indented properly.</p>
<p><b>Note:</b> these problems with pasting have been resolved in recent versions of JOE.</p>
<ul> <li>JOE enables &quot;bracketed paste&quot; mode in Xterm so that pasted text is bracketed with an escape sequence. This sequence causes JOE to disable the autoindent, wordwrap and spaces modes for the paste, and restores them when the paste is complete.</li> <li>Even if the terminal emulator does not have this bracketed paste mode, JOE detects pasted text by timing: If text arrives all at once (all in the same buffer), the text is assumed to be pasted text and autoindent and wordwrap are temporarily disabled.</li>
</ul>
<dl> 
 

</dl>
<p>When -joexterm is set (and you have ./configured Xterm with --enable-paste64):</p>
<dl> 
<dt>•</dt> 
<dd>Cut &amp; paste are properly integrated with X. Text selected with left-click-drag is available for pasting into other X windows (even if the selected text is larger than the text window). Text selected in other X windows can be pasted into JOE with middle-click. There are no problems pasting text containing ` or with auto-indent.</dd>
</dl>
<p>--enable-paste64 allows an application program to communicate Base-64 encoded selection data to and from the Xterm. The program has full control over what is in the selection data and when it is received or sent.</p> <h2>Color Xterm support</h2>
<p>JOE can make use of monochrome Xterm, 8-color Xterm, 16-color Xterm, 88-color Xterm and 256-color Xterm. The number of colors which Xterm supports is determined by which &quot;configure&quot; script options are set before the Xterm source code is compiled. The termcap or terminfo entry must support how your Xterm is configured. On my Slackware Linux distribution, you have to set the TERM environment variable to one of these:</p>
<ul> <li>xterm</li> <li>xterm-color</li> <li>xterm-16color</li> <li>xterm-88color</li> <li>xterm-256color</li>
</ul>
<dl> 
 

</dl>
<p>If the termcap/terminfo entry is missing, you can add the &quot;-assume_256color&quot; option to the joerc file. Note that this was broken for terminfo in versions of JOE below 3.4.</p>
<p>When it is working, the command: &quot;joe -assume_256color -text_color bg_222&quot; should have a gray background.</p> <h2>Hex edit mode</h2>
<p>When this mode is selected (either put -hex on the command line, or look for &quot;Hex edit mode&quot; after hitting <b>^T</b>), the buffer is displayed as a hex dump, but all of the editing commands operate the same way. It is most useful to select overtype mode in conjunction with hex dump (hit <b>^T T</b>). Then typing will not insert.</p>
<ul> <li>To enter the hex byte 0xF8 type <b>^Q x F 8</b></li> <li>You can use <b>^K C</b> to copy a block as usual. If overtype mode is selected, the block will overwrite the destination data without changing the size of the file. Otherwise it inserts.</li> <li>Hit <b>Esc X byte &lt;Enter&gt;</b>, to jump to a particular byte offset. Hex values can be entered into this prompt like this: 0x2000.</li> <li>Search, incremental search, and search &amp; replace all operate as usual.</li>
</ul>
<dl> 
 

</dl>
<p> <br/> <i></i></p> <h2>Environment variables</h2>
<p>For JOE to operate correctly, a number of other environment settings must be correct. The throughput (baud rate) of the connection between the computer and your terminal must be set correctly for JOE to update the screen smoothly and allow typeahead to defer the screen update. Use the <b>stty nnn</b> command to set this. You want to set it as close as possible to actual throughput of the connection. For example, if you are connected via a 1200 baud modem, you want to use this value for <b>stty</b>. If you are connected via 14.4k modem, but the terminal server you are connected to connects to the computer a 9600 baud, you want to set your speed as 9600 baud. The special baud rate of 38400 or <b>extb</b> is used to indicate that you have a very-high speed connection, such as a memory mapped console or an X-window terminal emulator. If you can´t use <b>stty</b> to set the actual throughput (perhaps because of a modem communicating with the computer at a different rate than it´s communicating over the phone line), you can put a numeric value in the <b>BAUD</b> environment variable instead (use <b>setenv BAUD 9600</b> for csh or <b>BAUD=9600; export BAUD</b> for sh).</p>
<p>The <b>TERM</b> environment variable must be set to the type of terminal you´re using. If the size (number of lines/columns) of your terminal is different from what is reported in the TERMCAP or TERMINFO entry, you can set this with the <b>stty rows nn cols nn</b> command, or by setting the <b>LINES</b> and <b>COLUMNS</b> environment variables. The terminal size is variable on modern systems and is determined by an ioctl, so these parameters often have no effect.</p>
<p>JOE normally expects that flow control between the computer and your terminal to use <b>^S</b>/<b>^Q</b> handshaking (i.e., if the computer is sending characters too fast for your terminal, your terminal sends <b>^S</b> to stop the output and <b>^Q</b> to restart it). If the flow control uses out-of-band or hardware handshaking or if your terminal is fast enough to always keep up with the computer output and you wish to map <b>^S</b>/<b>^Q</b> to edit commands, you can set the environment variable <b>NOXON</b> to have JOE attempt to turn off <b>^S</b>/<b>^Q</b> handshaking. If the connection between the computer and your terminal uses no handshaking and your terminal is not fast enough to keep up with the output of the computer, you can set the environment variable <b>DOPADDING</b> to have <b>JOE</b> slow down the output by interspersing PAD characters between the terminal screen update sequences.</p>
<p>Here is a complete list of the environment variables:</p>
<ul> <li>BAUD <br/> Tell JOE the baud rate of the terminal (overrides value reported by stty).  </li> <li>COLUMNS <br/> Set number of columns in terminal emulator (in case termcap entry is wrong). This is only useful on old system which don´t have the &quot;get window size&quot; ioctl.  </li> <li>DOPADDING <br/> Enable JOE to send padding NULs to the terminal when set (for very old terminals).  </li> <li>HOME <br/> Used to get path to home directory for ~ expansion and also to find ~/.joerc file ~/.joe directory.  </li> <li>HOSTNAME <br/> Used to get hostname to put in EMACS compatible locks.  </li> <li>JOETERM <br/> Gives terminal type: JOE will use this instead of TERM if it´s set.  </li> <li>LANG <br/> Sets locale (like en_US.utf-8). JOE uses the first of these which is set: LC_ALL, LC_CTYPE, LANG.  </li> <li>LC_ALL <br/> Sets locale (like en_US.utf-8). JOE uses the first of these which is set: LC_ALL, LC_CTYPE, LANG.  </li> <li>LC_CTYPE <br/> Sets locale (like en_US.utf-8). JOE uses the first of these which is set: LC_ALL, LC_CTYPE, LANG.  </li> <li>LINES <br/> Set number of lines in terminal emulator (in case termcap entry is wrong). This is only useful on old system which don´t have the &quot;get window size&quot; ioctl.  </li> <li>NOXON <br/> Disable <b>^S</b> and <b>^Q</b> flow control, possibly allowing <b>^S</b> and <b>^Q</b> to be used as editor keys.  </li> <li>SHELL <br/> Path to shell (like /bin/sh). This is used in several places: If you are on a system with no job control, this shell is invoked when you hit <b>^K Z</b>. Also this is the shell which is run in shell windows. If SHELL is not set (Cygwin) or if it´s set to /bin/sh, JOE invokes the first of these which exists: /bin/bash, /usr/bin/bash, /bin/sh.  </li> <li>SIMPLE_BACKUP_SUFFIX <br/> If this is set, it is appended to the file name instead of ~ to create the backup file name.  </li> <li>TAGS <br/> If set to a path to a file, JOE tries to use this as the &quot;tags&quot; file if there is no &quot;tags&quot; file in the current directory.  </li> <li>TEMP <br/> If set, gives path to directory to open swapfile instead of /tmp  </li> <li>TERMCAP <br/> Used by JOE´s built-in termcap file parser (not used for terminfo). A termcap entry can be placed directly in this variable (which will be used if it matches TERM), or if it begins with /, it gives a list of paths to termcap files to search.  </li> <li>TERMPATH <br/> Gives list of paths to termcap files to search when TERMCAP has a termcap entry (otherwise it´s ignored). The default list of paths to termcap files (when TERMCAP and TERMPATH do not have it) is: &quot;~/.termcap /etc/joe/termcap /etc/termcap&quot;  </li> <li>TERM <br/> Gives terminal type, like &quot;vt100&quot; or &quot;xterm&quot;.  </li> <li>USER <br/> Used to get user name for EMACS compatible file locks.  </li>
</ul>
<dl> 
 

</dl>
<p> <br/> <i></i></p> <h2>JOE commands grouped by function</h2>
<p>These commands can be entered at the <b>Esc X</b> prompt.</p> <h3>Background programs</h3>
<ul> <li>bknd <br/> Run a shell in a window  </li> <li>vtbknd <br/> Run a shell in a terminal emulator window  </li> <li>killproc <br/> Kill program in current window  </li> <li>run <br/> Run a UNIX command in a window  </li> <li>sys <br/> Run a UNIX command and return to editor when done (I/O does not go through editor, but we get the command´s return status).</li>
</ul>
<dl> 
 

</dl> <h3>Blocks</h3>
<ul> <li>blkcpy <br/> Copy marked block to cursor  </li> <li>blkdel <br/> Delete marked block  </li> <li>blkmove <br/> Move marked block to cursor  </li> <li>blksave <br/> Save marked block into a file  </li> <li>copy <br/> Copy block to kill-ring  </li> <li>drop <br/> Set markb. If it was already set, eliminate Ait.  </li> <li>dropon <br/> Set markb. If it was already set, eliminate it. Turn on marking mode.  </li> <li>toggle_marking <br/> If we´re in a block: clear markb and markk. If marking is off: set markb and turn on marking. If marking is on: set markk (swap if necessary with markb) and turn marking off.  </li> <li>begin_marking <br/> If we´re on an edge of a block: set markb to other edge and turn on marking mode. Otherwise set markb to cursor and turn on marking mode.  </li> <li>select <br/> Set markb. If it was already set, do nothing.  </li> <li>filt <br/> Filter block or file through a UNIX command  </li> <li>markb <br/> Set beginning of block mark  </li> <li>markk <br/> Set end of block mark  </li> <li>markl <br/> Mark current line  </li> <li>nmark <br/> Eliminate markb and markk  </li> <li>picokill <br/> Delete line or block  </li> <li>pop <br/> Restore markb and markk values from stack  </li> <li>psh <br/> Push markb and markk values onto a stack  </li> <li>swap <br/> Switch cursor with markb  </li> <li>tomarkb <br/> Move cursor to markb  </li> <li>tomarkbk <br/> Move cursor to markb or markk  </li> <li>tomarkk <br/> Move cursor to markk  </li> <li>yank <br/> Insert top of kill ring  </li> <li>yankpop <br/> Scroll through kill ring  </li> <li>yapp <br/> Append next kill to top of kill ring  </li> <li>upper <br/> Convert everything in block to uppercase  </li> <li>lower <br/> Convert everything in block to lowercase</li>
</ul>
<dl> 
 

</dl> <h3>Buffers</h3>
<ul> <li>bufed <br/> Buffer menu  </li> <li>edit <br/> Load file into window: asks to reload if buffer exists  </li> <li>switch <br/> Load file into window: always uses buffer if it exists  </li> <li>scratch <br/> Push a scratch buffer into current window  </li> <li>popabort <br/> Abort and pop window from stack (do nothing if stack empty)  </li> <li>nbuf <br/> Load next buffer into current window  </li> <li>pbuf <br/> Load previous buffer into current window  </li> <li>reload <br/> Re-read file into buffer (revert)  </li> <li>reloadall <br/> Re-read all unmodified buffers</li>
</ul>
<dl> 
 

</dl> <h3>Cursor Motion</h3>
<ul> <li>bof <br/> Move cursor to beginning of file  </li> <li>bol <br/> Move cursor to beginning of line (always)  </li> <li>bop <br/> Move to beginning of a paragraph  </li> <li>bos <br/> Move to beginning of screen  </li> <li>bkwdc <br/> Search backwards for a character  </li> <li>byte <br/> Move cursor to specific byte offset into the file.  </li> <li>col <br/> Move cursor to specific column number.  </li> <li>dnarw <br/> Move cursor down one line  </li> <li>eof <br/> Move cursor to end of file  </li> <li>eol <br/> Move cursor to end of line  </li> <li>eop <br/> Move cursor to end of paragraph  </li> <li>fwrdc <br/> Search forward for matching character  </li> <li>gomark <br/> Move cursor to a bookmark  </li> <li>home <br/> Move cursor to beginning of line  </li> <li>line <br/> Move cursor to specified line  </li> <li>ltarw <br/> Move cursor left  </li> <li>nedge <br/> Move cursor to next edge  </li> <li>nextpos <br/> Move cursor to next position in cursor position history  </li> <li>nextword <br/> Move cursor to end of next word  </li> <li>pedge <br/> Move cursor to previous edge  </li> <li>prevpos <br/> Move cursor to previous position in cursor position history  </li> <li>prevword <br/> Move cursor to beginning of previous word  </li> <li>rtarw <br/> Move cursor right  </li> <li>setmark <br/> Set a bookmark  </li> <li>tomatch <br/> Move cursor to matching delimiter  </li> <li>tos <br/> Move cursor to top of screen  </li> <li>uparw <br/> Move cursor up</li>
</ul>
<dl> 
 

</dl> <h3>Deletion</h3>
<ul> <li>backs <br/> Backspace  </li> <li>backw <br/> Backspace a word  </li> <li>delbol <br/> Delete to beginning of line  </li> <li>delch <br/> Delete character under cursor  </li> <li>deleol <br/> Delete to end of line  </li> <li>dellin <br/> Delete entire line  </li> <li>delw <br/> Delete word to right</li>
</ul>
<dl> 
 

</dl> <h3>Error parsing</h3>
<ul> <li>nxterr <br/> Goto next parsed error  </li> <li>parserr <br/> Parse errors in current file  </li> <li>gparse <br/> Parse grep list in current file  </li> <li>jump <br/> Parse current line and jump to it  </li> <li>prverr <br/> Go to previous parsed error  </li> <li>showerr <br/> Show current message  </li> <li>grep <br/> Execute grep command, parse when done  </li> <li>build <br/> Execute build command, parse when done  </li> <li>release <br/> Release error/grep records</li>
</ul>
<dl> 
 

</dl> <h3>Exit</h3>
<ul> <li>cancel <br/> Like abort, but doesn´t return failure: useful in macros to escape out of a prompt.  </li> <li>abort <br/> Abort current buffer/window. Prompt if it is changed.  </li> <li>abortbuf <br/> Like above, but just fail if it would have to prompt because it´s the last window on a modified buffer.  </li> <li>ask <br/> Prompt to save current file: user says yes return, user says no: run ´abort´. Use in a macro: &quot;ask,query,exsave&quot;  </li> <li>exsave <br/> Save file and exit  </li> <li>lose <br/> EMACS kill buffer. The buffer is deleted- any windows with it get a replacement scratch buffer.  </li> <li>querysave <br/> Prompt to save each modified buffer. Use in a macro: &quot;querysave,query,killjoe&quot;  </li> <li>killjoe <br/> Exit JOE immediately without checking for modified buffers</li>
</ul>
<dl> 
 

</dl> <h3>Files</h3>
<ul> <li>cd <br/> Set directory prefix  </li> <li>save <br/> Save file  </li> <li>savenow <br/> Save immediately, unless file name is not known  </li> <li>insf <br/> Insert a file</li>
</ul>
<dl> 
 

</dl> <h3>Formatting</h3>
<ul> <li>center <br/> Center line  </li> <li>fmtblk <br/> Format all paragraphs in a block  </li> <li>format <br/> Format current paragraph  </li> <li>lindent <br/> Indent to the left  </li> <li>rindent <br/> Indent to the right</li>
</ul>
<dl> 
 

</dl> <h3>Help</h3>
<ul> <li>help <br/> Turn help on or off  </li> <li>hnext <br/> Switch to next help screen  </li> <li>hprev <br/> Switch to previous help screen</li>
</ul>
<dl> 
 

</dl> <h3>Inserting</h3>
<ul> <li>ctrl <br/> Type next key  </li> <li>finish <br/> Complete word in text window  </li> <li>insc <br/> Insert a space  </li> <li>open <br/> Insert newline  </li> <li>quote <br/> Insert a control character  </li> <li>quote8 <br/> Insert a meta character  </li> <li>rtn <br/> <b>Return</b> / <b>Enter</b> key  </li> <li>type <br/> Insert typed character  </li> <li>secure_type <br/> Insert typed character, but only allowed in prompt windows (not allowed in shell windows)</li>
</ul>
<dl> 
 

</dl> <h3>Macros</h3>
<ul> <li>macros <br/> Insert keyboard macros into current file  </li> <li>play <br/> Execute a macro  </li> <li>query <br/> Suspend macro recording for user query  </li> <li>record <br/> Record a macro  </li> <li>stop <br/> Stop recording macro</li>
</ul>
<dl> 
 

</dl> <h3>Menu</h3>
<ul> <li>backsmenu <br/> Undo in file completion menu  </li> <li>bofmenu <br/> Move to beginning of menu  </li> <li>bolmenu <br/> Move to beginning of line in a menu  </li> <li>dnarwmenu <br/> Move down one line in a menu  </li> <li>eolmenu <br/> Move cursor to end of line in a menu  </li> <li>eofmenu <br/> Move cursor to end of menu  </li> <li>ltarwmenu <br/> Move cursor left in a menu  </li> <li>rtarwmenu <br/> Move cursor right in menu  </li> <li>uparwmenu <br/> Move cursor up in menu  </li> <li>dnslidemenu <br/> Scroll menu down one line  </li> <li>upslidemenu <br/> Scroll menu up one line  </li> <li>pgupmenu <br/> Scroll menu up  </li> <li>pgdnmenu <br/> Scroll menu down  </li> <li>tabmenu <br/> Tab through menu</li>
</ul>
<dl> 
 

</dl> <h3>Misc</h3>
<ul> <li>beep <br/> Beep  </li> <li>execmd <br/> Execute a JOE command  </li> <li>debug_joe <br/> Insert debug information into buffer  </li> <li>math <br/> Calculator  </li> <li>maths <br/> Secure Calculator (no way to run joe() macros)  </li> <li>mode <br/> Mode prompt  </li> <li>menu <br/> Menu prompt  </li> <li>msg <br/> Display a message  </li> <li>notmod <br/> Clear the modified flag  </li> <li>retype <br/> Refresh screen  </li> <li>shell <br/> Suspend process or execute a sub-shell  </li> <li>stat <br/> Display cursor position  </li> <li>tag <br/> Tags file search  </li> <li>tagjump <br/> Jump to next tags file search match (only if notagsmenu is set)  </li> <li>timer <br/> Execute a macro periodically  </li> <li>txt <br/> Insert text. If first character is `, then text is assumed to be a format string (that is, the string used to define the status line for the rmsg and lmsg options) and is formatted before the insertion.  </li> <li>name <br/> Insert current file name  </li> <li>language <br/> Insert current language  </li> <li>charset <br/> Insert current character set  </li> <li>keymap <br/> Switch to another keymap</li>
</ul>
<dl> 
 

</dl> <h3>Prompts</h3>
<ul> <li>complete <br/> Complete a file-name in a prompt  </li> <li>if <br/> Only run following cmds if expr is true (non-zero)  </li> <li>then <br/> Same as rtn but only works in prompt windows  </li> <li>elsif <br/> Try a new condition  </li> <li>else <br/> Toggle truth flag  </li> <li>endif <br/> Start running cmds again  </li>
</ul>
<dl> 
 

</dl>
<p>Here is an example ´if´ macro:</p>
<p>if,&quot;char==65&quot;,then,&quot;it´s an A&quot;,else,&quot;it´s not an A&quot;,endif __^[ q__</p>
<p>When you hit __^[ q__, if the character under the cursor is an ´A´: &quot;it´s a A&quot; is inserted into the buffer, otherwise &quot;it´s not an A&quot; is inserted.</p>
<p>&quot;if&quot; creates a math prompt (like __Esc M__). &quot;then&quot; is like &quot;rtn&quot;- it hits the return key for this prompt.</p>
<p>Within the math prompt, the following variables are available:</p>
<ul> <li>char <br/> ASCII value of character under cursor  </li> <li>width <br/> Width of screen  </li> <li>height <br/> Height of screen  </li> <li>byte <br/> byte number  </li> <li>col <br/> column number  </li> <li>line <br/> line number  </li> <li>lines <br/> no. lines in file  </li> <li>top <br/> line number of top line of window</li>
</ul>
<dl> 
 

</dl> <h3>Repeat</h3>
<ul> <li>arg <br/> Prompt for repeat argument  </li> <li>uarg <br/> Universal argument</li>
</ul>
<dl> 
 

</dl> <h3>Scrolling</h3>
<ul> <li>crawll <br/> Pan screen left  </li> <li>crawlr <br/> Pan screen right  </li> <li>dnslide <br/> Scroll screen down 1 line  </li> <li>pgdn <br/> Scroll screen down  </li> <li>pgup <br/> Scroll screen up  </li> <li>upslide <br/> Scroll up one line</li>
</ul>
<dl> 
 

</dl> <h3>Search and replace</h3>
<ul> <li>ffirst <br/> Find text  </li> <li>fnext <br/> Repeat previous search  </li> <li>isrch <br/> Incremental search forward  </li> <li>qrepl <br/> Search and replace  </li> <li>rfirst <br/> Search backwards for text  </li> <li>rsrch <br/> Reverse incremental search</li>
</ul>
<dl> 
 

</dl> <h3>Windows</h3>
<ul> <li>explode <br/> Display one window or display all windows  </li> <li>dupw <br/> Duplicate current window  </li> <li>groww <br/> Increase size of window  </li> <li>nextw <br/> Move cursor to next window  </li> <li>prevw <br/> Go to previous window  </li> <li>shrinkw <br/> Shrink window  </li> <li>splitw <br/> Split window into two  </li> <li>tw0 <br/> Eliminate this window  </li> <li>tw1 <br/> Show only one window  </li> <li>mwind <br/> Get error messages window on the screen and put cursor in it.  </li> <li>showlog <br/> Get startup log scratch buffer into window.  </li> <li>mfit <br/> Fit two windows on the screen: make current window 6 lines, and give rest of space to window above. The window above is either the existing previous window, a newly created one if there wasn´t one.</li>
</ul>
<dl> 
 

</dl> <h3>Undo</h3>
<ul> <li>redo <br/> Re-execute the latest undone change  </li> <li>undo <br/> Undo last change</li>
</ul>
<dl> 
 

</dl> <h3>Mouse</h3>
<ul> <li>tomouse <br/> Move the cursor to where the mouse was clicked/dragged  </li> <li>defmdown <br/> Default single-click handler, usually bound to MDOWN. Positions cursor to mouse and begins a region.  </li> <li>defmup <br/> Default single-click release handler, usually bound to MUP. Completes selection of a region.  </li> <li>defmdrag <br/> Default single-click drag handler, usually bound to MDRAG. Selects a region of text a character at a time.  </li> <li>defm2down <br/> Default double-click handler, usually bound to M2DOWN.  </li> <li>defm2up <br/> Default double-click release handler, usually bound to M2UP.  </li> <li>defm2drag <br/> Default double-click drag handler, usually bound to M2DRAG. Selects a region of text a word at a time.  </li> <li>defm3down <br/> Default triple-click handler, usually bound to M3DOWN.  </li> <li>defm3up <br/> Default triple-click release handler, usually bound to M3UP.  </li> <li>defm3drag <br/> Default triple-click drag handler, usually bound to M3DRAG. Selects a region of text a line at a time.  </li> <li>defmiddledown <br/> Default middle click handler, usually bound to MIDDLEDOWN. This inserts text.  </li> <li>defmiddleup <br/> Default middle click release handler, usually bound to MIDDLEUP.  </li> <li>xtmouse <br/> Handle xterm mouse events, usually bound to Esc [ M. It parses the rest of the sequence and generates fake &quot;keys&quot; that can be bound to macros in the joerc file. It uses a timer to detect double-click and triple-click. The keys are: MUP, MDOWN, MDRAG, M2UP, M2DOWN, M2DRAG, M3UP, M3DOWN, M3DRAG, MWUP and MWDOWN.  </li> <li>extmouse <br/> Handle extended xterm mouse events, usually bound to Esc [ &lt;.  </li> <li>paste <br/> Insert base64 encoded text (for XTerm --enable-base64 option).  </li> <li>brpaste <br/> Disable autoindent, wordwrap and spaces. The idea is to bind this to <b>Esc [ 2 0 0 ~</b> so that when the terminal emulator sends a mouse paste, the text is inserted as-is.  </li> <li>brpaste_done <br/> Restore autoindent, wordwrap and spaces modes to their original values before brpaste. The idea is to bind this to <b>Esc [ 2 0 1 ~</b> so that these modes are restored after a mouse paste.  </li>
</ul>
<dl> 
 

</dl>
