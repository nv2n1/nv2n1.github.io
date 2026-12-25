---
title: "nanorc(5)"
name: "nanorc"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nanorc/"
description: "nanorc – GNU nano's configuration file"
---

<p>nanorc – GNU nano's configuration file</p>
 <h2>DESCRIPTION</h2>
<p>The <i>nanorc</i> files contain the default settings for <b>nano</b>, a small and friendly text editor. During startup, if <b>--rcfile</b> is not given, <b>nano</b> reads two files: first the system-wide settings, from <i>/etc/nanorc</i> (the exact path might be different on your system), and then the user-specific settings, either from <i>~/.nanorc</i> or from <i>$XDG_CONFIG_HOME/nano/nanorc</i> or from <i>~/.config/nano/nanorc</i>, whichever is encountered first. If <b>--rcfile</b> is given, <b>nano</b> reads just the specified settings file.</p>
 <h2>NOTICES</h2>
<p>Since version 9.0, all lines are scrolled horizontally together (when the cursor approaches the edge), by just the amount needed, instead of scrolling only the current line by a large step. If you prefer the old behavior, you can use <b>--solo</b> on the command line or <b>set solosidescroll</b> in your <i>nanorc</i>.</p>
<p>Also since version 9.0, keystrokes <b>M-&lt;</b> and <b>M-&gt;</b> have been reassigned to the <b>scrollleft</b> and <b>scrollright</b> functions. If you want those keystrokes to do what they did before version 9.0, add these two lines at the end of your <i>nanorc</i> file:</p>

<p><b>bind M-&lt; prevbuf main</b>
<br/>
<b>bind M-&gt; nextbuf main</b></p>
<p>Since version 8.0, to be newcomer friendly, <b>^F</b> starts a forward search, <b>^B</b> starts a backward search, <b>M-F</b> searches the next occurrence forward, and <b>M-B</b> searches the next occurrence backward. If you want those keystrokes to do what they did before version 8.0, add the following four lines at the end of your <i>nanorc</i> file:</p>

<p><b>bind ^F forward main</b>
<br/>
<b>bind ^B back main</b>
<br/>
<b>bind M-F formatter main</b>
<br/>
<b>bind M-B linter main</b></p>

 <h2>OPTIONS</h2>
<p>The configuration file accepts a series of <b>set</b> and <b>unset</b> commands, which can be used to configure <b>nano</b> on startup without using command-line options. Additionally, there are some commands to define syntax highlighting and to rebind keys — see the two separate sections on those. <b>nano</b> reads one command per line. All commands and keywords should be written in lowercase.</p>
<p>Options in <i>nanorc</i> files take precedence over <b>nano</b>'s defaults, and command-line options override <i>nanorc</i> settings. Also, options that do not take an argument are unset by default. So using the <b>unset</b> command is only needed when wanting to override a setting of the system's <i>nanorc</i> file in your own <i>nanorc</i>. Options that take an argument cannot be unset.</p>
<p>Quotes inside the <i>characters</i> parameters below should not be escaped. The last double quote on the line will be seen as the closing quote.</p>
<p>The supported commands and arguments are:</p>
<dl> 
<dt><b>set afterends</b></dt> 
<dd>Make Ctrl+Right and Ctrl+Delete stop at word ends instead of beginnings.</dd> 
<dt><b>set allow_insecure_backup</b></dt> 
<dd>When backing up files, allow the backup to succeed even if its permissions can't be (re)set due to special OS considerations. You should NOT enable this option unless you are sure you need it.</dd> 
<dt><b>set atblanks</b></dt> 
<dd>When soft line wrapping is enabled, make it wrap lines at blank characters (tabs and spaces) instead of always at the edge of the screen.</dd> 
<dt><b>set autoindent</b></dt> 
<dd>Automatically indent a newly created line to the same number of tabs and/or spaces as the previous line (or as the next line if the previous line is the beginning of a paragraph).</dd> 
<dt><b>set backup</b></dt> 
<dd>When saving a file, create a backup file by adding a tilde (<b>~</b>) to the file's name.</dd> 
<dt><b>set backupdir <i>directory</i></b></dt> 
<dd>Make and keep not just one backup file, but make and keep a uniquely numbered one every time a file is saved — when backups are enabled with <b>set backup</b> or <b>--backup</b> or <b>-B</b>. The uniquely numbered files are stored in the specified <i>directory</i>.</dd> 
<dt><b>set boldtext</b></dt> 
<dd>Use bold instead of reverse video for the title bar, status bar, prompt bar, mini bar, key combos, line numbers, and selected text. This can be overridden by setting the options <b>titlecolor</b>, <b>statuscolor</b>, <b>promptcolor</b>, <b>minicolor</b>, <b>keycolor</b>, <b>numbercolor</b>, and/or <b>selectedcolor</b>.</dd> 
<dt><b>set bookstyle</b></dt> 
<dd>When justifying, treat any line that starts with whitespace as the beginning of a paragraph (unless auto-indenting is on).</dd> 
<dt><b>set brackets &quot;</b><i>characters</i><b>&quot;</b></dt> 
<dd>Set the characters treated as closing brackets when justifying paragraphs. This may not include blank characters. Only closing punctuation (see <b>set punct</b>), optionally followed by the specified closing brackets, can end sentences. The default value is &quot;<b>&quot;')&gt;]}</b>&quot;.</dd> 
<dt><b>set breaklonglines</b></dt> 
<dd>Automatically hard-wrap the current line when it becomes overlong — that is: when it becomes wider than the value given with <b>set fill</b> (which defaults to the width of the terminal minus eight).</dd> 
<dt><b>set casesensitive</b></dt> 
<dd>Do case-sensitive searches by default.</dd> 
<dt><b>set colonparsing</b></dt> 
<dd>When a filename given on the command line ends in a colon plus digits and this filename does not exist, then snip the colon plus digits and understand the digits as a line number. If the trimmed filename does not exist either, then repeat the process and understand the obtained two numbers as line and column number. But if the doubly trimmed filename does not exist either, then forget the trimming and accept the original filename as is. To disable this colon parsing for some file, use <b>+1</b> or similar before the relevant filename.</dd> 
<dt><b>set constantshow</b></dt> 
<dd>Constantly report the cursor position on the status bar. This overrides the option <b>quickblank</b>.</dd> 
<dt><b>set cutfromcursor</b></dt> 
<dd>Use cut-from-cursor-to-end-of-line by default, instead of cutting the whole line.</dd> 
<dt><b>set emptyline</b></dt> 
<dd>Do not use the line below the title bar, leaving it entirely blank.</dd> 
<dt><b>set errorcolor [<b>bold,</b>][<b>italic,</b>]<i>fgcolor</i><b>,</b><i>bgcolor</i></b></dt> 
<dd>Use this color combination for the status bar when an error message is displayed. The default value is <b>bold,white,red</b>. See <b>set titlecolor</b> for valid color names.</dd> 
<dt><b>set fill <i>number</i></b></dt> 
<dd>Set the target width for justifying and automatic hard-wrapping at this <i>number</i> of columns. If the value is 0 or less, wrapping occurs at the width of the screen minus <i>number</i> columns, allowing the wrap point to vary along with the width of the screen if the screen is resized. The default value is <b>-8</b>.</dd> 
<dt><b>set functioncolor [<b>bold,</b>][<b>italic,</b>]<i>fgcolor</i><b>,</b><i>bgcolor</i></b></dt> 
<dd>Use this color combination for the concise function descriptions in the two help lines at the bottom of the screen. See <b>set titlecolor</b> for more details.</dd> 
<dt><b>set guidestripe <i>number</i></b></dt> 
<dd>Draw a vertical stripe at the given column, to help judge the width of the text. (The color of the stripe can be changed with <b>set stripecolor</b>.)</dd> 
<dt><b>set historylog</b></dt> 
<dd>Save the last hundred search strings and replacement strings and executed commands, so they can be easily reused in later sessions.</dd> 
<dt><b>set indicator</b></dt> 
<dd>Display a “scrollbar” on the righthand side of the edit window. It shows the position of the viewport in the buffer and how much of the buffer is covered by the viewport.</dd> 
<dt><b>set jumpyscrolling</b></dt> 
<dd>Scroll the buffer contents per half-screen instead of per line.</dd> 
<dt><b>set keycolor [<b>bold,</b>][<b>italic,</b>]<i>fgcolor</i><b>,</b><i>bgcolor</i></b></dt> 
<dd>Use this color combination for the shortcut key combos in the two help lines at the bottom of the screen. See <b>set titlecolor</b> for more details.</dd> 
<dt><b>set linenumbers</b></dt> 
<dd>Display line numbers to the left of the text area. (Any line with an anchor additionally gets a mark in the margin.)</dd> 
<dt><b>set locking</b></dt> 
<dd>Use vim-style lock-files when editing files.</dd> 
<dt><b>set magic</b></dt> 
<dd>When neither the file's name nor its first line give a clue, try using <i>libmagic</i> to determine the applicable syntax. (Calling <i>libmagic</i> can be relatively time consuming. It is therefore not done by default.)</dd> 
<dt><b>set matchbrackets &quot;</b><i>characters</i><b>&quot;</b></dt> 
<dd>Specify the opening and closing brackets that can be found by bracket searches. This may not include blank characters. The opening set must come before the closing set, and the two sets must be in the same order. The default value is &quot;<b>(&lt;[{)&gt;]}</b>&quot;.</dd> 
<dt><b>set minibar</b></dt> 
<dd>Suppress the title bar and instead show information about the current buffer at the bottom of the screen, in the space for the status bar. In this “mini bar” the filename is shown on the left, followed by an asterisk if the buffer has been modified. On the right are displayed the current line and column number, the code of the character under the cursor (in Unicode format: U+xxxx), the same flags as are shown by <b>set stateflags</b>, and a percentage that expresses how far the cursor is into the file (linewise). When a file is loaded or saved, and also when switching between buffers, the number of lines in the buffer is displayed after the filename. This number is cleared upon the next keystroke, or replaced with an [i/n] counter when multiple buffers are open. The line plus column numbers and the character code are displayed only when <b>set constantshow</b> is used, and can be toggled on and off with <b>M-C</b>. The state flags are displayed only when <b>set stateflags</b> is used.</dd> 
<dt><b>set minicolor [<b>bold,</b>][<b>italic,</b>]<i>fgcolor</i><b>,</b><i>bgcolor</i></b></dt> 
<dd>Use this color combination for the mini bar. (When this option is not specified, the colors of the title bar are used.) See <b>set titlecolor</b> for more details.</dd> 
<dt><b>set mouse</b></dt> 
<dd>Enable mouse support, if available for your system. When enabled, mouse clicks can be used to place the cursor, set the mark (with two clicks), and execute shortcuts. The mouse works in the X Window System, and on the console when gpm is running. Text can still be selected through dragging by holding down the Shift key.</dd> 
<dt><b>set newbuffer</b></dt> 
<dd>When reading in a file with <b>^R</b>, insert it into a new buffer by default. (The old form of this option, <b>set multibuffer</b>, is deprecated.)</dd> 
<dt><b>set noconvert</b></dt> 
<dd>Don't convert files from DOS format.</dd> 
<dt><b>set nohelp</b></dt> 
<dd>Don't display the two help lines at the bottom of the screen.</dd> 
<dt><b>set nonewlines</b></dt> 
<dd>Don't automatically add a newline when a text does not end with one. (This can cause you to save non-POSIX text files.)</dd> 
<dt><b>set nowrap</b></dt> 
<dd>Deprecated option since it has become the default setting. When needed, use <b>unset breaklonglines</b> instead.</dd> 
<dt><b>set numbercolor [<b>bold,</b>][<b>italic,</b>]<i>fgcolor</i><b>,</b><i>bgcolor</i></b></dt> 
<dd>Use this color combination for line numbers. See <b>set titlecolor</b> for more details.</dd> 
<dt><b>set operatingdir <i>directory</i></b></dt> 
<dd>At startup, make <b>nano</b> change to the given <i>directory</i>, and allow reading and writing files only in this directory and its subdirectories.</dd> 
<dt><b>set positionlog</b></dt> 
<dd>Save the positions of cursor and anchors between editing sessions. These positions are remembered for the 200 most-recently edited files.</dd> 
<dt><b>set preserve</b></dt> 
<dd>Preserve the XOFF and XON sequences (<b>^S</b> and <b>^Q</b>) so that they are caught by the terminal (stopping and resuming the output).</dd> 
<dt><b>set promptcolor [<b>bold,</b>][<b>italic,</b>]<i>fgcolor</i><b>,</b><i>bgcolor</i></b></dt> 
<dd>Use this color combination for the prompt bar. (When this option is not specified, the colors of the title bar are used.) See <b>set titlecolor</b> for more details.</dd> 
<dt><b>set punct &quot;</b><i>characters</i><b>&quot;</b></dt> 
<dd>Set the characters treated as closing punctuation when justifying paragraphs. This may not include blank characters. Only the specified closing punctuation, optionally followed by closing brackets (see <b>set brackets</b>), can end sentences. The default value is &quot;<b>!.?</b>&quot;.</dd> 
<dt><b>set quickblank</b></dt> 
<dd>Make status-bar messages disappear after 1 keystroke instead of after 20. Note that option <b>constantshow</b> overrides this. When option <b>minibar</b> or <b>zero</b> is in effect, <b>quickblank</b> makes a message disappear after 0.8 seconds instead of after the default 1.5 seconds.</dd> 
<dt><b>set quotestr &quot;</b><i>regex</i><b>&quot;</b></dt> 
<dd>Set the regular expression for matching the quoting part of a line. The default value is &quot;<b>^([ \t]*([!#%:;&gt;|}]|//))+</b>&quot;. (Note that <b>\t</b> stands for an actual Tab character.) This makes it possible to rejustify blocks of quoted text when composing email, and to rewrap blocks of line comments when writing source code.</dd> 
<dt><b>set rawsequences</b></dt> 
<dd>Interpret escape sequences directly, instead of asking <i>ncurses</i> to translate them. (If you need this option to get some keys to work properly, it means that the <i>terminfo</i> terminal description that is used does not fully match the actual behavior of your terminal. This can happen when you ssh into a BSD machine, for example.) Using this option disables <b>nano</b>'s mouse support.</dd> 
<dt><b>set rebinddelete</b></dt> 
<dd>Interpret the Delete and Backspace keys differently so that both Backspace and Delete work properly. You should only use this option when on your system either Backspace acts like Delete or Delete acts like Backspace.</dd> 
<dt><b>set regexp</b></dt> 
<dd>Do regular-expression searches by default. Regular expressions in <b>nano</b> are of the extended type (ERE).</dd> 
<dt><b>set saveonexit</b></dt> 
<dd>Save a changed buffer automatically on exit (<b>^X</b>); don't prompt.</dd> 
<dt><b>set scrollercolor <i>fgcolor</i><b>,</b><i>bgcolor</i></b></dt> 
<dd>Use this color combination for the indicator alias “scrollbar”. See <b>set titlecolor</b> for more details.</dd> 
<dt><b>set selectedcolor [<b>bold,</b>][<b>italic,</b>]<i>fgcolor</i><b>,</b><i>bgcolor</i></b></dt> 
<dd>Use this color combination for selected text. See <b>set titlecolor</b> for more details.</dd> 
<dt><b>set showcursor</b></dt> 
<dd>Put the cursor on the highlighted item in the file browser, and show the cursor in the help viewer, to aid braille users and people with poor vision.</dd> 
<dt><b>set smarthome</b></dt> 
<dd>Make the Home key smarter. When Home is pressed anywhere but at the very beginning of non-whitespace characters on a line, the cursor jumps to that beginning (either forwards or backwards). If the cursor is already at that position, it jumps to the true beginning of the line.</dd> 
<dt><b>set softwrap</b></dt> 
<dd>Display lines that exceed the screen's width over multiple screen lines. (You can make this soft-wrapping occur at whitespace instead of rudely at the screen's edge, by using also <b>set atblanks</b>.)</dd> 
<dt><b>set solosidescroll</b></dt> 
<dd>When the cursor approaches the right edge of the edit window, scroll only the current line sideways by a large amount, instead of scrolling all visible lines sideways by just the amount needed to keep the cursor in view. This latter whole-window smooth sideways scrolling is the new default behavior. The single-line jerky sideways scrolling enabled by this option was the old behavior — the only behavior that <b>nano</b> knew.</dd> 
<dt><b>set speller &quot;<i>program</i> [<i>argument </i>...]<b>&quot;</b></b></dt> 
<dd>Use the given <i>program</i> to do spell checking and correcting, instead of using the built-in corrector that calls <b><a href="/docs/linux/man/1-hunspell/">hunspell</a></b>(1) or <b>spell</b>(1).</dd> 
<dt><b>set spotlightcolor [<b>bold,</b>][<b>italic,</b>]<i>fgcolor</i><b>,</b><i>bgcolor</i></b></dt> 
<dd>Use this color combination for highlighting a search match. The default value is <b>black,lightyellow</b>. See <b>set titlecolor</b> for valid color names.</dd> 
<dt><b>set stateflags</b></dt> 
<dd>Use the top-right corner of the screen for showing some state flags: <b>I</b> when auto-indenting, <b>M</b> when the mark is on, <b>L</b> when hard-wrapping (breaking long lines), <b>R</b> when recording a macro, and <b>S</b> when soft-wrapping. When the buffer is modified, a star (<b>*</b>) is shown after the filename in the center of the title bar.</dd> 
<dt><b>set statuscolor [<b>bold,</b>][<b>italic,</b>]<i>fgcolor</i><b>,</b><i>bgcolor</i></b></dt> 
<dd>Use this color combination for the status bar. See <b>set titlecolor</b> for more details.</dd> 
<dt><b>set stripecolor [<b>bold,</b>][<b>italic,</b>]<i>fgcolor</i><b>,</b><i>bgcolor</i></b></dt> 
<dd>Use this color combination for the vertical guiding stripe. See <b>set titlecolor</b> for more details.</dd> 
<dt><b>set tabsize <i>number</i></b></dt> 
<dd>Use a tab size of <i>number</i> columns. The value of <i>number</i> must be greater than 0. The default value is <b>8</b>.</dd> 
<dt><b>set tabstospaces</b></dt> 
<dd>Convert each typed tab to spaces — to the number of spaces that a tab at that position would take up. (Note: pasted tabs are not converted.)</dd> 
<dt><b>set titlecolor [<b>bold,</b>][<b>italic,</b>]<i>fgcolor</i><b>,</b><i>bgcolor</i></b></dt> 
<dd>Use this color combination for the title bar. Valid names for the foreground and background colors are: <b>red</b>, <b>green</b>, <b>blue</b>, <b>magenta</b>, <b>yellow</b>, <b>cyan</b>, <b>white</b>, and <b>black</b>. Each of these eight names may be prefixed with the word <b>light</b> to get a brighter version of that color. The word <b>grey</b> or <b>gray</b> may be used as a synonym for <b>lightblack</b>. On a Linux console, <b>light</b> does not have any effect for a background color. On terminal emulators that can do at least 256 colors, other valid (but unprefixable) color names are: <b>pink</b>, <b>purple</b>, <b>mauve</b>, <b>lagoon</b>, <b>mint</b>, <b>lime</b>, <b>peach</b>, <b>orange</b>, <b>latte</b>, <b>rosy</b>, <b>beet</b>, <b>plum</b>, <b>sea</b>, <b>sky</b>, <b>slate</b>, <b>teal</b>, <b>sage</b>, <b>brown</b>, <b>ocher</b>, <b>sand</b>, <b>tawny</b>, <b>brick</b>, <b>crimson</b>, and <b>normal</b> — where <b>normal</b> means the default foreground or background color. On such emulators, the color may also be specified as a three-digit hexadecimal number prefixed with <b>#</b>, with the digits representing the amounts of red, green, and blue, respectively. This tells <b>nano</b> to select from the available palette the color that approximates the given values. <p>Either &quot;<i>fgcolor</i>&quot; or &quot;<b>,</b><i>bgcolor</i>&quot; may be left out, and the pair may be preceded by <b>bold</b> and/or <b>italic</b> (separated by commas) to get a bold and/or slanting typeface, if your terminal can do those.</p> </dd> 
<dt><b>set trimblanks</b></dt> 
<dd>Remove trailing whitespace from wrapped lines when automatic hard-wrapping occurs or when text is justified.</dd> 
<dt><b>set unix</b></dt> 
<dd>Save a file by default in Unix format. This overrides <b>nano</b>'s default behavior of saving a file in the format that it had. (This option has no effect when you also use <b>set noconvert</b>.)</dd> 
<dt><b>set whitespace &quot;</b><i>characters</i><b>&quot;</b></dt> 
<dd>Set the two characters used to indicate the presence of tabs and spaces. They must be single-column characters. The default pair for a UTF-8 locale is &quot;<b>»⋅</b>&quot;, and for other locales &quot;<b>&gt;.</b>&quot;.</dd> 
<dt><b>set wordbounds</b></dt> 
<dd>Detect word boundaries differently by treating punctuation characters as parts of words.</dd> 
<dt><b>set wordchars &quot;</b><i>characters</i><b>&quot;</b></dt> 
<dd>Specify which other characters (besides the normal alphanumeric ones) should be considered as parts of words. When using this option, you probably want to unset <b>wordbounds</b>.</dd> 
<dt><b>set zap</b></dt> 
<dd>Let an unmodified Backspace or Delete erase the marked region (instead of a single character, and without affecting the cutbuffer).</dd> 
<dt><b>set zero</b></dt> 
<dd>Hide all elements of the interface (title bar, status bar, and help lines) and use all rows of the terminal for showing the contents of the buffer. The status bar appears only when there is a significant message, and disappears after 1.5 seconds or upon the next keystroke. With <b>M-Z</b> the title bar plus status bar can be toggled. With <b>M-X</b> the help lines.  </dd>
</dl> <h2>SYNTAX HIGHLIGHTING</h2>
<p>Coloring the different syntactic elements of a file is done via regular expressions (see the <b>color</b> command below). This is inherently imperfect, because regular expressions are not powerful enough to fully parse a file. Nevertheless, regular expressions can do a lot and are easy to make, so they are a good fit for a small editor like <b>nano</b>.</p>
<p>All regular expressions in <b>nano</b> are POSIX extended regular expressions. This means that <b>.</b>, <b>?</b>, <b>*</b>, <b>+</b>, <b>^</b>, <b>$</b>, and several other characters are special. The period <b>.</b> matches any single character, <b>?</b> means the preceding item is optional, <b>*</b> means the preceding item may be matched zero or more times, <b>+</b> means the preceding item must be matched one or more times, <b>^</b> matches the beginning of a line, and <b>$</b> the end, <b>\&lt;</b> matches the start of a word, and <b>\&gt;</b> the end, and <b>\s</b> matches a blank. It also means that lookahead and lookbehind are not possible. A complete explanation can be found in the manual page of GNU grep: <b>man grep</b>.</p>
<p>Each regular expression in a <i>nanorc</i> file should be wrapped in double quotes (<b>&quot;&quot;</b>). Multiple regular expressions can follow each other on a line by separating them with blanks. This means that a regular expression cannot contain a double quote followed by a blank. When you need this combination inside a regular expression, then either the double quote or the blank should be put between square brackets (<b>[]</b>).</p>
<p>For each kind of file a separate syntax can be defined via the following commands:</p>
<dl> 
<dt><b>syntax</b><i> name [</i><b>&quot;</b><i>fileregex</i><b>&quot; </b><i>...]</i></dt> 
<dd>Start the definition of a syntax with this <i>name</i>. All subsequent <b>color</b> and other such commands are added to this syntax, until a new <b>syntax</b> command is encountered. <p>When <b>nano</b> is run, this syntax is automatically activated (for the relevant buffer) if the absolute filename matches the extended regular expression <i>fileregex</i>. Or the syntax can be explicitly activated (for all buffers) by using the <b>-Y</b> or <b>--syntax</b> command-line option followed by the <i>name</i>.</p> <p>The syntax <b>default</b> is special: it takes no <i>fileregex</i>, and applies to files that don't match any syntax's regexes. The syntax <b>none</b> is reserved; specifying it on the command line is the same as not having a syntax at all.</p> </dd> 
<dt><b>header &quot;</b><i>regex</i><b>&quot; </b><i>...</i></dt> 
<dd>If from all defined syntaxes no <i>fileregex</i> matched, then compare this <i>regex</i> (or regexes) against the first line of the current file, to determine whether this syntax should be used for it.</dd> 
<dt><b>magic &quot;</b><i>regex</i><b>&quot; </b><i>...</i></dt> 
<dd>If no <i>fileregex</i> matched and no <b>header</b> regex matched either, then compare this <i>regex</i> (or regexes) against the result of querying the <i>magic</i> database about the current file, to determine whether this syntax should be used for it. (This querying is done only when <i>libmagic</i> is actually installed on the system and <b>--magic</b> or <b>set magic</b> was given.)</dd> 
<dt><b>formatter</b><i> program </i><b>[</b><i>argument </i><b>...]</b></dt> 
<dd>Run the given <i>program</i> on the full contents of the current buffer.</dd> 
<dt><b>linter</b><i> program </i><b>[</b><i>argument </i><b>...]</b></dt> 
<dd>Use the given <i>program</i> to run a syntax check on the current buffer.</dd> 
<dt><b>comment &quot;</b><i>string</i><b>&quot;</b></dt> 
<dd>Use the given <i>string</i> for commenting and uncommenting lines. If the string contains a vertical bar or pipe character (<b>|</b>), this designates bracket-style comments; for example, &quot;<b>/*|*/</b>&quot; for CSS files. The characters before the pipe are prepended to the line and the characters after the pipe are appended at the end of the line. If no pipe character is present, the full string is prepended; for example, &quot;<b>#</b>&quot; for Python files. If nothing is specified between the double quotes, then the comment/uncomment function is disabled; for example, &quot;&quot; for JSON. The default value is &quot;<b>#</b>&quot;.</dd> 
<dt><b>tabgives &quot;</b><i>string</i><b>&quot;</b></dt> 
<dd>Make the &lt;Tab&gt; key produce the given <i>string</i>. Useful for languages like Python that want to see only spaces for indentation. This overrides the setting of the <b>tabstospaces</b> option.</dd> 
<dt><b>color [<b>bold,</b>][<b>italic,</b>]</b><i>fgcolor</i><b>,</b><i>bgcolor</i><b> &quot;</b><i>regex</i><b>&quot; </b><i>...</i></dt> 
<dd>Paint all pieces of text that match the extended regular expression <i>regex</i> with the given foreground and background colors, at least one of which must be specified. Valid color names are: <b>red</b>, <b>green</b>, <b>blue</b>, <b>magenta</b>, <b>yellow</b>, <b>cyan</b>, <b>white</b>, and <b>black</b>. Each of these eight names may be prefixed with the word <b>light</b> to get a brighter version of that color. The word <b>grey</b> or <b>gray</b> may be used as a synonym for <b>lightblack</b>. On a Linux console, <b>light</b> does not have any effect for a background color. On terminal emulators that can do at least 256 colors, other valid (but unprefixable) color names are: <b>pink</b>, <b>purple</b>, <b>mauve</b>, <b>lagoon</b>, <b>mint</b>, <b>lime</b>, <b>peach</b>, <b>orange</b>, <b>latte</b>, <b>rosy</b>, <b>beet</b>, <b>plum</b>, <b>sea</b>, <b>sky</b>, <b>slate</b>, <b>teal</b>, <b>sage</b>, <b>brown</b>, <b>ocher</b>, <b>sand</b>, <b>tawny</b>, <b>brick</b>, <b>crimson</b>, and <b>normal</b> — where <b>normal</b> means the default foreground or background color. On such emulators, the color may also be specified as a three-digit hexadecimal number prefixed with <b>#</b>, with the digits representing the amounts of red, green, and blue, respectively. This tells <b>nano</b> to select from the available palette the color that approximates the given values. <p>The color pair may be preceded by <b>bold</b> and/or <b>italic</b> (separated by commas) to get a bold and/or slanting typeface, if your terminal can do those.</p> <p>All coloring commands are applied in the order in which they are specified, which means that later commands can recolor stuff that was colored earlier.</p> </dd> 
<dt><b>icolor [<b>bold,</b>][<b>italic,</b>]</b><i>fgcolor</i><b>,</b><i>bgcolor</i><b> &quot;</b><i>regex</i><b>&quot; </b><i>...</i></dt> 
<dd>Same as above, except that the matching is case insensitive.</dd> 
<dt><b>color [<b>bold,</b>][<b>italic,</b>]</b><i>fgcolor</i><b>,</b><i>bgcolor</i><b> start=&quot;</b><i>fromrx</i><b>&quot; end=&quot;</b><i>torx</i><b>&quot;</b></dt> 
<dd>Paint all pieces of text whose start matches extended regular expression <i>fromrx</i> and whose end matches extended regular expression <i>torx</i> with the given foreground and background colors, at least one of which must be specified. This means that, after an initial instance of <i>fromrx</i>, all text until the first instance of <i>torx</i> is colored. This allows syntax highlighting to span multiple lines.</dd> 
<dt><b>icolor [<b>bold,</b>][<b>italic,</b>]</b><i>fgcolor</i><b>,</b><i>bgcolor</i><b> start=&quot;</b><i>fromrx</i><b>&quot; end=&quot;</b><i>torx</i><b>&quot;</b></dt> 
<dd>Same as above, except that the matching is case insensitive.</dd> 
<dt><b>include &quot;</b><i>syntaxfile</i><b>&quot;</b></dt> 
<dd>Read in self-contained color syntaxes from <i>syntaxfile</i>. Note that <i>syntaxfile</i> may contain only the above commands, from <b>syntax</b> to <b>icolor</b>.</dd> 
<dt><b>extendsyntax</b><i> name command argument </i><b>...</b></dt> 
<dd>Extend the syntax previously defined as <i>name</i> with another <i>command</i>. This allows adding a new <b>color</b>, <b>icolor</b>, <b>header</b>, <b>magic</b>, <b>formatter</b>, <b>linter</b>, <b>comment</b>, or <b>tabgives</b> command to an already defined syntax — useful when you want to slightly improve a syntax defined in one of the system-installed files (which normally are not writable).  </dd>
</dl> <h2>REBINDING KEYS</h2>
<p>Key bindings can be changed via the following three commands:</p> <dl> 
<dt><b>bind</b><i> key function menu</i></dt> 
<dd>Rebinds the given <i>key</i> to the given <i>function</i> in the given <i>menu</i> (or in all menus where the function exists when <b>all</b> is used).</dd> 
<dt><b>bind</b><i> key </i><b>&quot;</b><i>string</i><b>&quot;</b><i> menu</i></dt> 
<dd>Makes the given <i>key</i> produce the given <i>string</i> in the given <i>menu</i> (or in all menus where the key exists when <b>all</b> is used). Besides literal text and/or control codes, the <i>string</i> may contain function names between braces. These functions are invoked when the key is typed. To include a literal opening brace, use <b>{{}</b>.</dd> 
<dt><b>unbind</b><i> key menu</i></dt> 
<dd>Unbinds the given <i>key</i> from the given <i>menu</i> (or from all menus where the key exists when <b>all</b> is used).</dd>
</dl> <p>Note that <b>bind </b><i>key</i> <b>&quot;{</b><i>function</i><b>}&quot;</b> <i>menu</i> is equivalent to <b>bind </b><i>key</i> <i>function</i> <i>menu</i>, except that for the latter form <b>nano</b> checks the availability of the <i>function</i> in the given <i>menu</i> at startup time (and reports an error if it does not exist there), whereas for the first form <b>nano</b> checks at execution time that the <i>function</i> exists but not whether it makes any sense in the current menu. The user has to take care that a function name between braces (or any sequence of them) is appropriate. Strange behavior or even a crash can result when the braced name is unfitting.</p>

<dl> 
<dt>The format of <i>key</i> should be one of:</dt> 

</dl> <dl> 
<dt><b>^</b><i>X</i></dt> 
<dd>where <i>X</i> is a Latin letter, or one of several ASCII characters (@, ], \, ^, _), or the word &quot;Space&quot;. Example: ^C.</dd> 
<dt><b>M-</b><i>X</i></dt> 
<dd>where <i>X</i> is any ASCII character (except [), or the word &quot;Space&quot;, &quot;Left&quot;, &quot;Right&quot;, &quot;Up&quot;, &quot;Down&quot;, &quot;Ins&quot;, or &quot;Del&quot;. Example: M-8.</dd> 
<dt><b>Sh-M-</b><i>X</i></dt> 
<dd>where <i>X</i> is a Latin letter. Example: Sh-M-U. By default, each Shift+Meta+letter keystroke does the same as the corresponding Meta+letter. But when any Shift+Meta bind is made, that will no longer be the case, for all letters.</dd> 
<dt><b>F</b><i>N</i></dt> 
<dd>where <i>N</i> is a numeric value from 1 to 24. Example: F10. (Often, <b>F13</b> to <b>F24</b> can be typed as <b>F1</b> to <b>F12</b> with Shift.)</dd> 
<dt><b>Ins</b> or <b>Del</b>.</dt> 

</dl> <p>Rebinding <b>^M</b> (Enter) or <b>^I</b> (Tab) is probably not a good idea. Rebinding <b>^[</b> (Esc) is not possible, because its keycode is the starter byte of Meta keystrokes and escape sequences. Rebinding any of the dedicated cursor-moving keys (the arrows, Home, End, PageUp and PageDown) is not possible. On some terminals it's not possible to rebind <b>^H</b> (unless <b>--raw</b> is used) because its keycode is identical to that of the Backspace key.</p>

<dl> 
<dt>Valid <i>function</i> names to be bound are:</dt> 

</dl> <dl> 
<dt><b>help</b></dt> 
<dd>Invokes the help viewer.</dd> 
<dt><b>cancel</b></dt> 
<dd>Cancels the current command.</dd> 
<dt><b>exit</b></dt> 
<dd>Exits from the program (or from the help viewer or file browser).</dd> 
<dt><b>writeout</b></dt> 
<dd>Writes the current buffer to disk, asking for a name.</dd> 
<dt><b>savefile</b></dt> 
<dd>Writes the current file to disk without prompting.</dd> 
<dt><b>insert</b></dt> 
<dd>Inserts a file into the current buffer (at the current cursor position), or into a new buffer when option <b>newbuffer</b> is set.</dd> 
<dt><b>whereis</b></dt> 
<dd>Starts a forward search for text in the current buffer — or for filenames matching a string in the current list in the file browser.</dd> 
<dt><b>wherewas</b></dt> 
<dd>Starts a backward search for text in the current buffer — or for filenames matching a string in the current list in the file browser.</dd> 
<dt><b>findprevious</b></dt> 
<dd>Searches the next occurrence in the backward direction.</dd> 
<dt><b>findnext</b></dt> 
<dd>Searches the next occurrence in the forward direction.</dd> 
<dt><b>replace</b></dt> 
<dd>Interactively replaces text within the current buffer.</dd> 
<dt><b>cut</b></dt> 
<dd>Cuts and stores the current line (or the marked region).</dd> 
<dt><b>copy</b></dt> 
<dd>Copies the current line (or the marked region) without deleting it.</dd> 
<dt><b>paste</b></dt> 
<dd>Pastes the currently stored text into the current buffer at the current cursor position.</dd> 
<dt><b>zap</b></dt> 
<dd>Throws away the current line (or the marked region). (This function is bound by default to &lt;Meta+Delete&gt;.)</dd> 
<dt><b>chopwordleft</b></dt> 
<dd>Deletes from the cursor position to the beginning of the preceding word. (This function is bound by default to &lt;Shift+Ctrl+Delete&gt;. If your terminal produces <b>^H</b> for &lt;Ctrl+Backspace&gt;, you can make &lt;Ctrl+Backspace&gt; delete the word to the left of the cursor by rebinding <b>^H</b> to this function.)</dd> 
<dt><b>chopwordright</b></dt> 
<dd>Deletes from the cursor position to the beginning of the next word. (This function is bound by default to &lt;Ctrl+Delete&gt;.)</dd> 
<dt><b>cutrestoffile</b></dt> 
<dd>Cuts all text from the cursor position till the end of the buffer.</dd> 
<dt><b>mark</b></dt> 
<dd>Sets the mark at the current position, to start selecting text. Or, when it is set, unsets the mark.</dd> 
<dt><b>location</b></dt> 
<dd>Reports the current position of the cursor in the buffer: the line, column, and character positions.</dd> 
<dt><b>wordcount</b></dt> 
<dd>Counts and reports on the status bar the number of lines, words, and characters in the current buffer (or in the marked region).</dd> 
<dt><b>execute</b></dt> 
<dd>Prompts for a program to execute. The program's output is inserted into the current buffer — or into a new buffer when <b>M-F</b> is toggled. When the program's name is preceded by a pipe symbol (<b>|</b>), then the current buffer (or the marked region) is piped to the program, and the output of the program replaces the buffer (or the marked region).</dd> 
<dt><b>speller</b></dt> 
<dd>Invokes a spell-checking program, either the default <b><a href="/docs/linux/man/1-hunspell/">hunspell</a></b>(1) or GNU <b>spell</b>(1), or the one defined by <b>--speller</b> or <b>set speller</b>.</dd> 
<dt><b>formatter</b></dt> 
<dd>Invokes a full-buffer-processing program (if the active syntax defines one). (The current buffer is written out to a temporary file, the program is run on it, and then the temporary file is read back in, replacing the contents of the buffer.)</dd> 
<dt><b>linter</b></dt> 
<dd>Invokes a syntax-checking program (if the active syntax defines one). If this program produces lines of the form &quot;filename:linenum:charnum: some message&quot;, then the cursor is put at the indicated position in the mentioned file while showing &quot;some message&quot; on the status bar. You can move from message to message with &lt;PgUp&gt; and &lt;PgDn&gt;, and leave linting mode with <b>^C</b> or &lt;Enter&gt;.</dd> 
<dt><b>justify</b></dt> 
<dd>Justifies the current paragraph (or the marked region). A paragraph is a group of contiguous lines that, apart from possibly the first line, all have the same indentation. The beginning of a paragraph is detected by either this lone line with a differing indentation or by a preceding blank line.</dd> 
<dt><b>fulljustify</b></dt> 
<dd>Justifies the entire current buffer (or the marked region).</dd> 
<dt><b>indent</b></dt> 
<dd>Indents (shifts to the right) the current line or the marked lines.</dd> 
<dt><b>unindent</b></dt> 
<dd>Unindents (shifts to the left) the current line or the marked lines.</dd> 
<dt><b>comment</b></dt> 
<dd>Comments or uncomments the current line or the marked lines, using the comment style specified in the active syntax.</dd> 
<dt><b>complete</b></dt> 
<dd>Completes (when possible) the fragment before the cursor to a full word found elsewhere in the current buffer.</dd> 
<dt><b>left</b></dt> 
<dd>Goes left one position (in the editor or browser).</dd> 
<dt><b>right</b></dt> 
<dd>Goes right one position (in the editor or browser).</dd> 
<dt><b>up</b></dt> 
<dd>Goes one line up (in the editor or browser).</dd> 
<dt><b>down</b></dt> 
<dd>Goes one line down (in the editor or browser).</dd> 
<dt><b>scrollleft</b></dt> 
<dd>Scrolls the viewport a tabsize to the left, when possible. (This function is bound by default to <b>M-&lt;</b>.)</dd> 
<dt><b>scrollright</b></dt> 
<dd>Scrolls the viewport a tabsize to the right. When needed to keep the cursor visible, it is moved to a longer line in the viewport. If there is no sufficiently longer line, no scroll is made. (This function is bound by default to <b>M-&gt;</b>.)</dd> 
<dt><b>scrollup</b></dt> 
<dd>Scrolls the viewport up one row (meaning that the text slides down) while keeping the cursor in the same text position, if possible. (This function is bound by default to <b>M-Up</b>. If <b>M-Up</b> does nothing on your Linux console, see the FAQ: <a href="https://nano-editor.org/dist/latest/faq.html#4.1">https://nano-editor.org/dist/latest/faq.html#4.1</a>.)</dd> 
<dt><b>scrolldown</b></dt> 
<dd>Scrolls the viewport down one row (meaning that the text slides up) while keeping the cursor in the same text position, if possible. (This function is bound by default to <b>M-Down</b>.)</dd> 
<dt><b>center</b></dt> 
<dd>Scrolls the line with the cursor to the middle of the viewport.</dd> 
<dt><b>cycle</b></dt> 
<dd>Scrolls the line with the cursor first to the middle of the viewport, then to the top, then to the bottom.</dd> 
<dt><b>prevword</b></dt> 
<dd>Moves the cursor to the beginning of the previous word.</dd> 
<dt><b>nextword</b></dt> 
<dd>Moves the cursor to the beginning of the next word.</dd> 
<dt><b>home</b></dt> 
<dd>Moves the cursor to the beginning of the current line.</dd> 
<dt><b>end</b></dt> 
<dd>Moves the cursor to the end of the current line.</dd> 
<dt><b>beginpara</b></dt> 
<dd>Moves the cursor to the beginning of the current paragraph.</dd> 
<dt><b>endpara</b></dt> 
<dd>Moves the cursor to the end of the current paragraph.</dd> 
<dt><b>prevblock</b></dt> 
<dd>Moves the cursor to the beginning of the current or preceding block of text. (Blocks are separated by one or more blank lines.)</dd> 
<dt><b>nextblock</b></dt> 
<dd>Moves the cursor to the beginning of the next block of text.</dd> 
<dt><b>toprow</b></dt> 
<dd>Moves the cursor to the first row in the viewport.</dd> 
<dt><b>bottomrow</b></dt> 
<dd>Moves the cursor to the last row in the viewport.</dd> 
<dt><b>pageup</b></dt> 
<dd>Goes up one screenful.</dd> 
<dt><b>pagedown</b></dt> 
<dd>Goes down one screenful.</dd> 
<dt><b>firstline</b></dt> 
<dd>Goes to the first line of the file.</dd> 
<dt><b>lastline</b></dt> 
<dd>Goes to the last line of the file.</dd> 
<dt><b>gotoline</b></dt> 
<dd>Goes to a specific line (and column if given). A negative number counts from the end of the buffer (and end of the line). Putting <b>++</b> or <b>--</b> before the first number will jump the given number of lines forward or backward.</dd> 
<dt><b>findbracket</b></dt> 
<dd>Moves the cursor to the bracket (or brace or parenthesis, etc.) that matches (pairs) with the one under the cursor. See <b>set matchbrackets</b>.</dd> 
<dt><b>anchor</b></dt> 
<dd>Places an anchor at the current line, or removes it when already present. (An anchor is visible when line numbers are activated.)</dd> 
<dt><b>prevanchor</b></dt> 
<dd>Goes to the first anchor before the current line.</dd> 
<dt><b>nextanchor</b></dt> 
<dd>Goes to the first anchor after the current line.</dd> 
<dt><b>prevbuf</b></dt> 
<dd>Switches to editing/viewing the previous buffer when multiple buffers are open.</dd> 
<dt><b>nextbuf</b></dt> 
<dd>Switches to editing/viewing the next buffer when multiple buffers are open.</dd> 
<dt><b>verbatim</b></dt> 
<dd>Inserts the next keystroke verbatim into the file, or begins Unicode input when a hexadecimal digit is typed.</dd> 
<dt><b>tab</b></dt> 
<dd>Inserts a tab at the current cursor location.</dd> 
<dt><b>enter</b></dt> 
<dd>Inserts a new line below the current one.</dd> 
<dt><b>delete</b></dt> 
<dd>Deletes the character under the cursor.</dd> 
<dt><b>backspace</b></dt> 
<dd>Deletes the character before the cursor.</dd> 
<dt><b>recordmacro</b></dt> 
<dd>Starts the recording of keystrokes — the keystrokes are stored as a macro. When already recording, the recording is stopped.</dd> 
<dt><b>runmacro</b></dt> 
<dd>Replays the keystrokes of the last recorded macro.</dd> 
<dt><b>undo</b></dt> 
<dd>Undoes the last performed text action (add text, delete text, etc).</dd> 
<dt><b>redo</b></dt> 
<dd>Redoes the last undone action (that is: it undoes an undo).</dd> 
<dt><b>refresh</b></dt> 
<dd>Refreshes the screen.</dd> 
<dt><b>suspend</b></dt> 
<dd>Suspends the editor and returns control to the shell (until you tell the process to resume execution with <b>fg</b>).</dd> 
<dt><b>casesens</b></dt> 
<dd>Toggles whether searching/replacing ignores or respects the case of the given characters.</dd> 
<dt><b>regexp</b></dt> 
<dd>Toggles whether searching/replacing uses literal strings or regular expressions.</dd> 
<dt><b>backwards</b></dt> 
<dd>Toggles whether searching/replacing goes forward or backward.</dd> 
<dt><b>older</b></dt> 
<dd>Retrieves the previous (earlier) entry at a prompt.</dd> 
<dt><b>newer</b></dt> 
<dd>Retrieves the next (later) entry at a prompt.</dd> 
<dt><b>flipreplace</b></dt> 
<dd>Toggles between searching for something and replacing something.</dd> 
<dt><b>flipexecute</b></dt> 
<dd>Switches from inserting a file to executing a command.</dd> 
<dt><b>flippipe</b></dt> 
<dd>When executing a command, toggles whether the current buffer (or marked region) is piped to the command.</dd> 
<dt><b>flipnewbuffer</b></dt> 
<dd>When reading in a file or executing a command, toggles between inserting the result into the current buffer and into a new empty buffer.</dd> 
<dt><b>flipconvert</b></dt> 
<dd>When reading in a file, toggles between converting and not converting it from DOS format. Converting is the default.</dd> 
<dt><b>dosformat</b></dt> 
<dd>When writing a file, switches to writing DOS format (CR+LF line endings).</dd> 
<dt><b>append</b></dt> 
<dd>When writing a file, appends to the end instead of overwriting.</dd> 
<dt><b>prepend</b></dt> 
<dd>When writing a file, “prepends” (writes at the beginning) instead of overwriting.</dd> 
<dt><b>backup</b></dt> 
<dd>When writing a file, creates a backup of the current file.</dd> 
<dt><b>discardbuffer</b></dt> 
<dd>Discards the current buffer without saving (when in the Write Out menu). When it was the last buffer, then <b>nano</b> exits with error status 2.</dd> 
<dt><b>browser</b></dt> 
<dd>Starts the file browser (in the Read File and Write Out menus), allowing to select a file from a list.</dd> 
<dt><b>gotodir</b></dt> 
<dd>Goes to a directory to be specified, allowing to browse anywhere in the filesystem.</dd> 
<dt><b>firstfile</b></dt> 
<dd>Goes to the first file in the list when using the file browser.</dd> 
<dt><b>lastfile</b></dt> 
<dd>Goes to the last file in the list when using the file browser.</dd> 
<dt><b>nohelp</b></dt> 
<dd>Toggles the presence of the two-line list of key bindings at the bottom of the screen. (This toggle is special: it is available in all menus except the help viewer and the linter. All further toggles are available in the main menu only.)</dd> 
<dt><b>zero</b></dt> 
<dd>Toggles the presence of title bar and status bar.</dd> 
<dt><b>constantshow</b></dt> 
<dd>Toggles the constant reporting (on the status bar) of the current line, column, and character positions.</dd> 
<dt><b>softwrap</b></dt> 
<dd>Toggles the displaying of overlong lines on multiple screen lines.</dd> 
<dt><b>linenumbers</b></dt> 
<dd>Toggles the display of line numbers in front of the text.</dd> 
<dt><b>whitespacedisplay</b></dt> 
<dd>Toggles the showing of whitespace.</dd> 
<dt><b>nosyntax</b></dt> 
<dd>Toggles syntax highlighting.</dd> 
<dt><b>smarthome</b></dt> 
<dd>Toggles the smartness of the Home key.</dd> 
<dt><b>autoindent</b></dt> 
<dd>Toggles whether a newly created line will contain the same amount of leading whitespace as the preceding line — or as the next line if the preceding line is the beginning of a paragraph.</dd> 
<dt><b>cutfromcursor</b></dt> 
<dd>Toggles whether cutting text cuts the whole line or just from the current cursor position to the end of the line.</dd> 
<dt><b>breaklonglines</b></dt> 
<dd>Toggles whether the overlong part of a line is hard-wrapped to the next line.</dd> 
<dt><b>tabstospaces</b></dt> 
<dd>Toggles whether typed tabs are converted to spaces.</dd> 
<dt><b>mouse</b></dt> 
<dd>Toggles mouse support.</dd>
</dl> 
<dl> 
<dt>Valid <i>menu</i> sections are:</dt> 

</dl> <dl> 
<dt><b>main</b></dt> 
<dd>The main editor window where text is entered and edited.</dd> 
<dt><b>help</b></dt> 
<dd>The help-viewer menu.</dd> 
<dt><b>search</b></dt> 
<dd>The search menu (AKA whereis).</dd> 
<dt><b>replace</b></dt> 
<dd>The 'search to replace' menu.</dd> 
<dt><b>replacewith</b></dt> 
<dd>The 'replace with' menu, which comes up after 'search to replace'.</dd> 
<dt><b>yesno</b></dt> 
<dd>The 'yesno' menu, where the Yes/No/All/Cancel question is asked.</dd> 
<dt><b>gotoline</b></dt> 
<dd>The 'goto line (and column)' menu.</dd> 
<dt><b>writeout</b></dt> 
<dd>The 'write file' menu.</dd> 
<dt><b>insert</b></dt> 
<dd>The 'insert file' menu.</dd> 
<dt><b>browser</b></dt> 
<dd>The 'file browser' menu, for selecting a file to be opened or inserted or written to.</dd> 
<dt><b>whereisfile</b></dt> 
<dd>The 'search for a file' menu in the file browser.</dd> 
<dt><b>gotodir</b></dt> 
<dd>The 'go to directory' menu in the file browser.</dd> 
<dt><b>execute</b></dt> 
<dd>The menu for inserting the output from an external command, or for filtering the buffer (or the marked region) through an external command, or for executing one of several tools.</dd> 
<dt><b>spell</b></dt> 
<dd>The menu of the integrated spell checker where the user can edit a misspelled word.</dd> 
<dt><b>linter</b></dt> 
<dd>The linter menu, which allows jumping through the linting messages.</dd> 
<dt><b>all</b></dt> 
<dd>A special name that encompasses all menus. For <b>bind</b> it means all menus where the specified <i>function</i> exists; for <b>unbind</b> it means all menus where the specified <i>key</i> exists.</dd>
</dl>  <h2>EXAMPLES</h2>
<p>To make <b>Ctrl+Z</b> suspend nano:</p>

<p><b>bind ^Z suspend main</b></p>
<p>To make <b>Shift+Alt+C</b> copy the marked region to the system's clipboard:</p>

<p><b>bind Sh-M-C &quot;{execute}| xsel -ib {enter}{undo}&quot; main</b></p>

 <h2>FILES</h2>
<dl> 
<dt><i>/etc/nanorc</i></dt> 
<dd>System-wide configuration file.</dd> 
<dt><i>~/.nanorc</i> or <i>$XDG_CONFIG_HOME/nano/nanorc</i> or <i>~/.config/nano/nanorc</i></dt> 
<dd>Per-user configuration file.</dd> 
<dt><i>/usr/share/nano/*</i></dt> 
<dd>Syntax definitions for the syntax coloring of common file types (and for less common file types in the <i>extra/</i> subdirectory).  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nano/">nano</a></b>(1)</p>
<dl> 
<dt><i>https://nano-editor.org/cheatsheet.html</i></dt> 
<dd>An overview of the default key bindings.</dd>
</dl>
