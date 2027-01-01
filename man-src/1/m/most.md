---

title: "most(1)"
name: "most"
section: "1"
letter: "m"
url: "/docs/linux/man/1-most/"
description: "most – browse or page through a text file"
---

<p>most – browse or page through a text file</p> <h2>SYNOPSIS</h2>
<pre><code>most [ -1 ] [ -b ] [ -C ] [ -c ] [ -d ] [ -M ] [ -r ] [ -s ] [ -t ] [ -u ] [ -v ] [ -w ] [ -z ] [ +/string ] [ +line-number ] [ +d ] [ +s ] [ +u ] [ file... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>most</b> is a paging program that displays, one windowful at a time, the contents of a file on a terminal. It pauses after each windowful and prints on the window status line the screen the file name, current line number, and the percentage of the file so far displayed.</p>
<p>Unlike other paging programs, <b>most</b> is capable of displaying an arbitrary number of windows as long as each window occupies at least two screen lines. Each window may contain the same file or a different file. In addition, each window has its own mode. For example, one window may display a file with its lines wrapped while another may be truncating the lines. Windows may be `locked' together in the sense that if one of the locked windows scrolls, all locked windows will scroll. <b>most</b> is also capable of ignoring lines that are indented beyond a user specified value. This is useful when viewing computer programs to pick out gross features of the code. See the `:o' command for a description of this feature.</p>
<p>In addition to displaying ordinary text files, <b>most</b> can also display binary files as well as files with arbitrary ascii characters. When a file is read into a buffer, <b>most</b> examines the first 32 bytes of the file to determine if the file is a binary file and then switches to the appropriate mode. However, this feature may be disabled with the -k option. See the description of the -b, -k, -v, and -t options for further details.</p>
<p>Text files may contain combinations of underscore and backspace characters causing a printer to underline or overstrike. When <b>most</b> recognizes this, it inserts the appropriate escape sequences to achieve the desired effect. In addition, some files cause the printer to overstrike some characters by embedding carriage return characters in the middle of a line. When this occurs, <b>most</b> displays the overstruck character with a bold attribute. This feature facilitates the reading of UNIX man pages or a document produced by runoff. In particular, viewing this document with <b>most</b> should illustrate this behavior provided that the underline characters have not been stripped. This may be turned off with the -v option.</p>
<p>By default, lines with more characters than the terminal width are not wrapped but are instead truncated. When truncation occurs, this is indicated by a `$' in the far right column of the terminal screen. The RIGHT and LEFT arrow keys may be used to view lines which extend past the margins of the screen. The -w option may be used to override this feature. When a window is wrapped, the character `\' will appear at the right edge of the window.</p>
<p>Commands are listed below.</p> <h2>COLOR SUPPORT</h2>
<p><b>most</b> has supported both 256-color and 24 bit truecolor terminals since version 5.2. Not all terminals are capable of generating arbitrary 24 bit colors. If your terminal supports 24 bit colors, but <b>most</b> does not detect it, then set the environment variable</p>

<pre>     COLORTERM=truecolor</pre>
<p>to force 24 bit truecolors to be used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-1</b></dt> 
<dd>VT100 mode. This is meaningful only on VMS systems. This option should be used if the terminal is strictly a VT100. This implies that the terminal does not have the ability to delete and insert multiple lines. VT102s and above have this ability.</dd> 
<dt><b>-b</b></dt> 
<dd>Binary mode. Use this switch when you want to view files containing 8 bit characters. <b>most</b> will display the file 16 bytes per line in hexadecimal notation. A typical line looks like:  <pre>   01000000 40001575 9C23A020 4000168D     ....@..u.#. @...</pre> <p>When used with the -v option, the same line looks like:</p>  <pre>   ^A^@^@^@  @^@^U u 9C #A0    @^@^V8D     ....@..u.#. @...</pre> </dd> 
<dt><b>-C</b></dt> 
<dd>Disable color support.</dd> 
<dt><b>-c</b></dt> 
<dd>Make searches case-sensitive</dd> 
<dt><b>-d</b></dt> 
<dd>Omit the backslash mark used to denote a wrapped line.</dd> 
<dt><b>-M</b></dt> 
<dd>Disable the use of mmap.</dd> 
<dt><b>-r</b></dt> 
<dd>Default to using regexp searches</dd> 
<dt><b>-s</b></dt> 
<dd>Squeeze-mode. Replace multiple blank lines with a single blank line.</dd> 
<dt><b>-t</b></dt> 
<dd>Display tabs as ^I. If this option is immediately followed by an integer, the integer sets the tab width, e.g., -t4</dd> 
<dt><b>-u</b></dt> 
<dd>Disable UTF-8 mode even if the locale dictates it</dd> 
<dt><b>+u</b></dt> 
<dd>Force UTF-8 mode. By default <b>most</b> will use the current locale to determine if UTF-8 mode should be used. The +u and -u switches allow the behavior to be overridden</dd> 
<dt><b>-v</b></dt> 
<dd>Display control characters as in `^A' for control A. Normally <b>most</b> does not interpret control characters.</dd> 
<dt><b>-w</b></dt> 
<dd>Wrap lines</dd> 
<dt><b>-z</b></dt> 
<dd>Disable gunzip-on-the-fly</dd> 
<dt><b>+/</b><i>string</i><b></b></dt> 
<dd>Start up at the line containing the first occurrence of string</dd> 
<dt><b>+</b><i>lineno</i><b></b></dt> 
<dd>Start up at the specified line-number</dd> 
<dt><b>+d</b></dt> 
<dd>This switch should only be used if you want the option to delete a file while viewing it. This makes it easier to clean unwanted files out of a directory. The file is deleted with the interactive key sequence `:D' and then confirming with `y'.</dd> 
<dt><b>+s</b></dt> 
<dd>Secure Mode-- no edit, cd, shell, and reading files not already listed on the command line.</dd>
</dl> <h2>COMMAND USAGE</h2>
<p>The commands take effect immediately; it is not necessary to type a carriage return. In the following commands, <b>i</b> is a numerical argument (1 by default).</p>
<dl> 
<dt><b>SPACE, CTRL-D, NEXT_SCREEN</b></dt> 
<dd>Display another windowful, or jump <b>i</b> windowfuls if <b>i</b> is specified.</dd> 
<dt><b>RETURN, DOWN_ARROW, V, CTRL-N</b></dt> 
<dd>Display another line, or <b>i</b> more lines, if specified.</dd> 
<dt><b>UP_ARROW, ^, CTRL-P</b></dt> 
<dd>Display previous line, or <b>i</b> previous lines, if specified.</dd> 
<dt><b>T, ESCAPE&lt;</b></dt> 
<dd>Move to top of buffer.</dd> 
<dt><b>B, ESCAPE&gt;</b></dt> 
<dd>Move to bottom of buffer.</dd> 
<dt><b>RIGHT_ARROW, TAB, &gt;</b></dt> 
<dd>Scroll window left 60<b>i</b> columns to view lines that are beyond the right margin of the window.</dd> 
<dt><b>LEFT_ARROW, CTRL-B, &lt;</b></dt> 
<dd>Scroll window right 60<b>i</b> columns to view lines that are beyond the left margin of the window.</dd> 
<dt><b>U, CTRL-U, DELETE, PREV_SCREEN</b></dt> 
<dd>Skip back <b>i</b> windowfuls and then print a windowful.</dd> 
<dt><b>R, CTRL-R</b></dt> 
<dd>Redraw the window.</dd> 
<dt><b>J, G</b></dt> 
<dd>If <b>i</b> is not specified, then prompt for a line number then jump to that line otherwise just jump to line i.</dd> 
<dt><b>%</b></dt> 
<dd>If <b>i</b> is not specified, then prompt for a percent number then jump to that percent of the file otherwise just jump to <b>i</b> percent of the file.</dd> 
<dt><b>W, w</b></dt> 
<dd>If the current screen width is 80, make it 132 and vice-versa. For other values, this command is ignored.</dd> 
<dt><b>Q, CTRL-X CTRL-C, CTRL-K E</b></dt> 
<dd>Exit from <b>most</b>. On VMS, ^Z also exits.</dd> 
<dt><b>h, CTRL-H, HELP, PF2</b></dt> 
<dd>Help. Give a description of all the <b>most</b> commands. The <b>most</b> environment variable MOST_HELP must be set for this to be meaningful.</dd> 
<dt><b>f, /, CTRL-F, FIND, GOLD PF3</b></dt> 
<dd>Prompt for a string and search forward from the current line for ith distinct line containing the string. CTRL-G aborts.</dd> 
<dt><b>?</b></dt> 
<dd>Prompt for a string and search backward for the ith distinct line containing the string. CTRL-G aborts.</dd> 
<dt><b>n</b></dt> 
<dd>Search for the next <b>i</b> lines containing an occurrence of the last search string in the direction of the previous search.</dd> 
<dt><b>m, SELECT, CTRL-@, CTRL-K M, PERIOD</b></dt> 
<dd>Set a mark on the current line for later reference.</dd> 
<dt><b>INSERT_HERE, CTRL-X CTRL-X, COMMA, CTRL-K RETURN, GOLD PERIOD</b></dt> 
<dd>Set a mark on the current line but return to previous mark. This allows the user to toggle back and forth between two positions in the file.</dd> 
<dt><b>l, L</b></dt> 
<dd>Toggle locking for this window. The window is locked if there is a `*' at the left edge of the status line. Windows locked together, scroll together.</dd> 
<dt><b>CTRL-X 2, CTRL-W 2, GOLD X</b></dt> 
<dd>Split this window in half.</dd> 
<dt><b>CTRL-X o, CTRL-W o, o, GOLDUP, GOLDDOWN</b></dt> 
<dd>Move to other window.</dd> 
<dt><b>CTRL-X 0, CTRL-W 0, GOLD V</b></dt> 
<dd>Delete this window.</dd> 
<dt><b>CTRL-X 1, CTRL-W 1, GOLD O</b></dt> 
<dd>Delete all other windows, leaving only one window.</dd> 
<dt><b>E, e</b></dt> 
<dd>Edit this file.</dd> 
<dt><b>$, ESC $</b></dt> 
<dd>This is system dependent. On VMS, this causes <b>most</b> to spawn a subprocess. When the user exits the process, <b>most</b> is resumed. On UNIX systems, <b>most</b> simply suspends itself.</dd> 
<dt><b>:n</b></dt> 
<dd>Skip to the next filename given in the command line. Use the arrow keys to scroll forward or backward through the file list. `Q' quits <b>most</b> and any other key selects the given file.</dd> 
<dt><b>:c</b></dt> 
<dd>Toggle case sensitive search.</dd> 
<dt><b>:D</b></dt> 
<dd>Delete current file. This command is only meaningful with the +d switch.</dd> 
<dt><b>:o, :O</b></dt> 
<dd>Toggle various options. With this key sequence, <b>most</b> displays a prompt asking the user to hit one of: bdtvw. The `b', `t', `v', and `w' options have the same meaning as the command line switches. For example, the `w' option will toggle wrapping on and off for the current window. <p>The `d' option must be used with a prefix integer i. All lines indented beyond <b>i</b> columns will not be displayed. For example, consider the fragment:</p> </dd> 
<dt><b></b></dt> 
<dd>  <pre>   int main(int argc, char **argv)
   {
     int i;
     for (i = 0; i &lt; argc, i++)
       {
         fprintf(stdout,&quot;%i: %s\n&quot;,i,argv[i]);
       }
     return 0;
   }</pre> The key sequence `1:od' will cause <b>most</b> to display the file ignoring all lines indented beyond the first column. So for the example above, <b>most</b> would display:  <pre>   int main(int argc, char **argv)...
   }</pre> where the `...' indicates lines that follow are not displayed.</dd>
</dl> <h2>HINTS</h2>
<p>CTRL-G aborts the commands requiring the user to type something in at a prompt. The back-quote key has a special meaning here. It is used to quote certain characters. This is useful when search for the occurrence of a string with a control character or a string at the beginning of a line. In the latter case, to find the occurrence of `The' at the beginning of a line, enter `^JThe where ` quotes the CTRL-J.</p> <h2>ENVIRONMENT</h2>
<p><b>most</b> uses the following environment variables:</p>
<dl> 
<dt><b>MOST_SWITCHES</b></dt> 
<dd>This variable sets commonly used switches. For example, some people prefer to use <b>most</b> with the -s option so that excess blank lines are not displayed. On VMS this is normally done done in the login.com through the line:</dd> 
<dt><b></b></dt> 
<dd>  <pre>   $ define MOST_SWITCHES &quot;-s&quot;</pre> </dd> 
<dt><b>MOST_EDITOR, SLANG_EDITOR</b></dt> 
<dd>Either of these environment variables specify an editor for <b>most</b> to invoke to edit a file. The value can contain %s and %d formatting descriptors that represent the file name and line number, respectively. For example, if JED is your editor, then set MOST_EDITOR to 'jed %s -g %d'.</dd> 
<dt><b>MOST_HELP</b></dt> 
<dd>This variable may be used to specify an alternate help file.</dd> 
<dt><b>MOST_INITFILE</b></dt> 
<dd>Set this variable to specify the initialization file to load during startup. The default action is to load the system configuration file and then a personal configuration file called .mostrc on Unix, and most.rc on other systems.</dd>
</dl> <h2>CONFIGURATION FILE SYNTAX</h2>
<p>When <b>most</b> starts up, it tries to read a system configuration file and then a personal configuration file. These files may be used to specify key-bindings and colors.</p>
<p>To bind a key to a particular function use the syntax:</p>

<pre>    setkey function-name key-sequence</pre>
<p>The setkey command requires two arguments. The function-name argument specifies the function that is to be executed as a response to the keys specified by the key-sequence argument are pressed. For example,</p>

<pre>    setkey   &quot;up&quot;     &quot;^P&quot;</pre>
<p>indicates that when Ctrl-P is pressed then the function up is to be executed.</p>
<p>Sometimes, it is necessary to first unbind a key-sequence before rebinding it in order via the unsetkey function:</p>

<pre>    unsetkey &quot;^F&quot;</pre>
<p>Colors may be defined through the use of the color keyword in the the configuration file using the syntax:</p>

<pre>    color OBJECT-NAME FOREGROUND-COLOR BACKGROUND-COLOR</pre>
<p>Here, OBJECT-NAME can be any one of the following items:</p>

<pre>     status           -- the status line
     underline        -- underlined text
     overstrike       -- overstruck text
     normal           -- anything else</pre>
<p>See the sample configuration files for more information.</p> <h2>BUGS</h2>
<p>Almost all of the known bugs or limitations of <b>most</b> are due to a desire to read and interpret control characters in files. One problem concerns the use of backspace characters to underscore or overstrike other characters. <b>most</b> makes an attempt to use terminal escape sequences to simulate this behavior. One side effect is the one does not always get what one expects when scrolling right and left through a file. When in doubt, use the -v and -b options of <b>most</b>.</p>
<p>The regular-expression searches may fail to find strings that involve backspace/underscore used for highlighting. The regular-expression syntax is described in the S-Lang Library documentation.</p> <h2>AUTHOR</h2>
<p>John E. Davis &lt;jed@jedsoft.org&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Over the years, many people have contributed to <b>most</b> in one way or another, e.g., via code patches, bug-fixes, comments, or criticisms. I am particularly grateful to the very early adopters of the program who took a chance with a fledgling software project headed by someone learning the underlying language. These include:</p>
<p>Mats Akerberg, Henk D. Davids, Rex O. Livingston, and Mark Pizzolato contributed to the early VMS versions of <b>most</b>. In particular, Mark worked on it to get it ready for DECUS.</p>
<p>Foteos Macrides adapted <b>most</b> for use in cswing and gopher. A few features of the present version of <b>most</b> was inspired from his work.</p>
<p>I am grateful to Robert Mills for re-writing the search routines to use regular expressions.</p>
<p>Sven Oliver Moll came up with the idea of automatic detection of zipped files.</p>
<p>I would also like to thank Shinichi Hama for his valuable criticisms of <b>most</b>.</p>
<p>Javier Kohen was instrumental in the support for UTF-8.</p>
<p>Thanks to David W. Sanderson for adapting the early documentation to nroff man page source format.</p>
