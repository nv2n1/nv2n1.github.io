---

title: "pinfo(1)"
name: "pinfo"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pinfo/"
description: "pinfo – is user-friendly, console-based viewer for Info documents"
---

<p><b>pinfo</b> - is user-friendly, console-based viewer for Info documents</p> <h2>SYNTAX</h2>
<p><b>pinfo</b> [<i>options</i>] [<b>infopage</b>]</p> <h2>DESCRIPTION</h2>
<p>This is a program for viewing info files. You specify which page you want to read by passing it an <i>infopage</i> argument. This argument contains the name of an info page (i.e. 'bash'). The program will then (by default) search for it in <i>/usr/share/info</i>, <i>/usr/info</i>, <i>/usr/local/share/info</i>, <i>/usr/local/info</i>. and <i>/opt/info</i>. The search path can be adjusted by INFOPATH environment variable or in the configuration file. Pinfo will also automatically add the suffix '-info', '-info.Z', '-info.gz', or '-info.bz2'.</p>
<p>When the search for info pages fails, man is called with the infopage argument, and its output is parsed by pinfo. This means that when you don't have the appropriate info page, but have a man page instead; the man page will be viewed.</p>
<p>When no <i>infopage</i> is specified, the default `dir' page is shown.</p>
<p>Supported options are</p>
<p><b>-h</b>, <b>--help</b> - print help information and exit.</p>
<p><b>-v</b>, <b>--version</b> - print version information and exit.</p>
<p><b>-m</b>, <b>--manual</b> - uses manual page instead of info by default. (pinfo -m could be used as a manual pager). <b>Warning</b>: Everything what follows this option is passed to the `<i>man</i>' program. Don't be confused if pinfo options, which followed `<b>-m</b>' don't work. When using this option, pinfo does not parse the info options as usual! It invokes the man part of program.</p>
<p>You can also call the man function of pinfo in another way. When pinfo is called with an argv[0] (the program file name), which contains the word 'man' in its name, the man functions are enabled automatically.</p>
<p>Previously there was a symlink to pinfo, called pman, but I had to remove it from the distribution, since its name was in conflict with some other utility. Anyway, you can feel free to create such a link if you wish.</p>
<p><b>-r</b>, <b>--raw-filename</b> - uses a raw filename first (i.e. the name which you specified as <i>infopage</i> is considered to be a real file in the specified location).</p>
<p><b>-f</b>, <b>--file</b> synonym for -r.</p>
<p><b>-a</b>, <b>--apropos</b> - if this is set, apropos is called when no man or info page could be found.</p>
<p><b>-c</b>, <b>--cut-man-headers</b> - if this is set, man parsing code will try to cut out the repeated man headers. Use with care. ;)</p>
<p><b>-s</b>, <b>--squeeze-lines</b>- cut empty lines from manual pages. This option enables auto cutting of every repeated newline in a manual page.</p>
<p><b>-t</b>, <b>--force-manual-tag-table</b>- forces manual detection of tag table. This allows you to view info pages, which may be corrupted. (as i.e. version of jed's pages, shipped with RH5.0). The tag table corruption usually appears in that the info links, which you follow, move you to quite unexpected nodes.</p>
<p><b>--node=<i>nodename</i><b></b></b><b>,</b> <b>--node <i>nodename</i><b></b></b><b>-</b> <b>Go to the node `</b><i>nodename</i>' of info file. Since 0.6.7 it is also possible to specify nodes as in standalone info via file names, like `(gcc)Introduction'.</p>
<p><b>--rcfile=<i>filename</i><b></b></b><b>,</b> <b>--rcfile <i>filename</i><b></b></b><b>-</b> <b>Use alternate configuration file.</b></p>
<p><b>--long-manual-links</b>, <b>-l</b>- Use long link names in manuals. On some systems the manual hierarchy is divided into subsections like `3ncurses', etc, while on other systems all belongs to section `3'. If this option is what your system is like, feel free to use it.</p>
<p><b>--clear-at-exit</b>, <b>-x</b>- Clear screen at exit.</p>
<p>The options are handled by GNU getopt, so you can here (as in other programs) abbreviate the option names to the minimal number of characters by which the options differ.</p>
<p>Warning! If you do not have getopt, these options will not work!</p> <h2>DEFAULT KEYS WHEN BROWSING INFO FILE</h2>
<p>Just take a look at the example configuration file (below), and at the key descriptions. Keys available in manual viewer differ a bit from the keys available in info viewer.</p> <h2>ENVIRONMENT</h2>
<p>There is a variable $INFOPATH, which can specify the paths to be searched for info files. It's format is similar to that of the $PATH variable. An example setting could look like:</p>
<p><b>/usr/info:/usr/somewhere/info:/not/even/in/usr/info</b></p>
<p>etc. Directories are separated by colons.</p>
 <h2>COLOR AND KEY DEFINITIONS</h2>
<p>There are configuration files called ~/.pinforc and [prefix]/etc/pinforc, for local and global configuration (where prefix is the prefix of the directory, where pinfo is installed, i.e. /usr/local, or /). Here's an example of such a file; we'll discuss the contents below:</p>

<pre># Here are some color setting.
# Whitespace between the entries is optional.
COL_NORMAL = COLOR_WHITE, COLOR_BLACK, NO_BOLD, NO_BLINK
COL_MENUSELECTED = COLOR_RED, COLOR_BLACK, BOLD, NO_BLINK
COL_MENU=COLOR_BLUE,COLOR_BLACK,BOLD, NO_BLINK
COL_NOTESELECTED=COLOR_RED,COLOR_BLACK,BOLD, NO_BLINK
COL_NOTE=COLOR_GREEN,COLOR_BLACK,BOLD, NO_BLINK
COL_TOPLINE=COLOR_YELLOW,COLOR_BLUE,BOLD, NO_BLINK
COL_BOTTOMLINE=COLOR_YELLOW,COLOR_BLUE,BOLD, NO_BLINK
COL_MANUALBOLD=COLOR_WHITE,COLOR_BLACK,BOLD, NO_BLINK
COL_MANUALITALIC=COLOR_WHITE,COLOR_BLACK,BOLD, NO_BLINK
COL_URL=COLOR_MAGENTA,COLOR_BLACK,BOLD, NO_BLINK
COL_URLSELECTED=COLOR_RED,COLOR_BLACK,NO_BOLD, NO_BLINK
COL_INFOHIGHLIGHT=COLOR_WHITE,COLOR_BLACK,BOLD, NO_BLINK
#
# Here are some keybindings as well...
#
KEY_TOTALSEARCH_1 = 's'
KEY_TOTALSEARCH_2 = 'S'
KEY_SEARCH_1 = '/'
KEY_SEARCH_2 = '.'
KEY_GOTO_1='g'
KEY_GOTO_2='m'
KEY_HOME_1='h'
KEY_HOME_2='H'
KEY_PREVNODE_1='p'
KEY_PREVNODE_2='P'
KEY_NEXTNODE_1='n'
KEY_NEXTNODE_2='N'
KEY_UP_1=KEY_UP
KEY_UP_2='u'
KEY_END_1=
KEY_END_2='e'
KEY_PGDN_1=KEY_NPAGE
KEY_PGDN_2=' '
KEY_PGDN_AUTO_1=0
KEY_PGDN_AUTO_2=' '
KEY_PGUP_1=KEY_PPAGE
KEY_PGUP_2='b'
KEY_PGUP_AUTO_1=0
KEY_PGUP_AUTO_2='b'
KEY_DOWN_1=KEY_DOWN
KEY_DOWN_2='d'
KEY_TOP_1=KEY_HOME
KEY_TOP_2='t'
KEY_BACK_1=KEY_LEFT
KEY_BACK_2='l'
KEY_FOLLOWLINK_1=KEY_RIGHT
KEY_FOLLOWLINK_2='0
# 12 is a code for ctrl+l
KEY_REFRESH_1=12
KEY_REFRESH_2='~'
KEY_SHELLFEED_1='!'
KEY_SHELLFEED_2='1'
KEY_QUIT_1='q'
KEY_QUIT_2='Q'
KEY_DIRPAGE_1='d'
KEY_DIRPAGE_2='D'
KEY_GOLINE_1='l'
KEY_GOLINE_2=0
KEY_PRINT_1=']'
KEY_PRINT_2=0
#
# Some options, explained in the man page
#
MANUAL=false
CUT-MAN-HEADERS=true
CUT-EMPTY-MAN-LINES=true
RAW-FILENAME=false
APROPOS=false
DONT-HANDLE-WITHOUT-TAG-TABLE=false
LONG-MANUAL-LINKS=false
FILTER-0xB7=true
QUIT-CONFIRMATION=false
QUIT-CONFIRM-DEFAULT=no
CLEAR-SCREEN-AT-EXIT=true
STDERR-REDIRECTION=&quot;2&gt; /dev/null&quot;
HTTPVIEWER=lynx
FTPVIEWER=lynx
MAILEDITOR=pine
MANLINKS=1:8:2:3:4:5:6:7:9:n:p:o:3X11:3Xt
INFOPATH=/usr/info:/usr/share/info:/usr/local/info
HIGHLIGHTREGEXP=Bash.*has
SAFE-USER=nobody
SAFE-GROUP=nobody</pre>
<p>As you can see, the format is simple. First I'll explain the color definitions. First you must enter a color name (all available color names are present in the example, and they're self explanatory, I think. There is also a special color COLOR_DEFAULT, which stands for transparency). Then you enter the foreground color, and the background color. The BOLD attribute means that we want the foreground color to be highlighted. (i.e. light blue, light green). BLINK attribute is the blinking attribute, or highlighted background in some other configurations.</p>
<p>Now let's move to the key definitions. Here we first put a key name (again all keys are present in the example); then we enter its value -- either surrounded by apostrophes, or a keycode number (like in KEY_REFRESH_1), or its mnemonic code name if its a special key (like i.e. in KEY_FOLLOWLINK_1).</p>
<p>If you wish to specify key by code value, use the supplied program 'testkey' to obtain the needed value. It mainly is a feature, when you want to add some CTRL+letter keybindings, and similar.</p>
<p>For each function you can bind two keys, i.e. you could bind both Enter and Cursor Right to the FollowLink-function. As you can see in the example above, the two key names are KEY_FOLLOWLINK_1 and KEY_FOLLOWLINK_2.</p>
<p>Here's an explanation of the key names:</p> 
<dl> 
<dt><b>KEY_TOTALSEARCH_1</b></dt> 
<dd>Key for searching through all nodes of info file.</dd> 
<dt><b>KEY_TOTALSEARCH_2</b></dt> 
<dd>Alternate key for searching through all nodes of info file.</dd> 
<dt><b>KEY_SEARCH_1</b></dt> 
<dd>Key for searching through current node (or manual).</dd> 
<dt><b>KEY_SEARCH_2</b></dt> 
<dd>Alternate key for searching through current node (or manual).</dd> 
<dt><b>KEY_SEARCH_AGAIN_1</b></dt> 
<dd>Key for repeating the last search.</dd> 
<dt><b>KEY_SEARCH_AGAIN_2</b></dt> 
<dd>Alternate key for repeating the last search.</dd> 
<dt><b>KEY_GOTO_1</b></dt> 
<dd>Key for explicitly going to a node (by specifying its name).</dd> 
<dt><b>KEY_GOTO_2</b></dt> 
<dd>Alternate key for explicitly going to a node (by specifying its name).</dd> 
<dt><b>KEY_PREVNODE_1</b></dt> 
<dd>Key for going to a node marked as 'Prev' in the header. In man page viewer this goes to the previous man section.</dd> 
<dt><b>KEY_PREVNODE_2</b></dt> 
<dd>Alternate key for going to a node marked as 'Prev' in the header. In man page viewer this goes to the previous man section.</dd> 
<dt><b>KEY_NEXTNODE_1</b></dt> 
<dd>Key for going to a node marked as 'Next' in the header. In man page viewer this goes to the next man section.</dd> 
<dt><b>KEY_NEXTNODE_2</b></dt> 
<dd>Alternate key for going to a node marked as 'Next' in the header. In man page viewer this goes to the next man section.</dd> 
<dt><b>KEY_UP_1</b></dt> 
<dd>Key for scrolling text one line up.</dd> 
<dt><b>KEY_UP_2</b></dt> 
<dd>Alternate key for scrolling text one line up.</dd> 
<dt><b>KEY_END_1</b></dt> 
<dd>Key for going to the end of the node.</dd> 
<dt><b>KEY_END_2</b></dt> 
<dd>Alternate key for going to the end of the node.</dd> 
<dt><b>KEY_PGDN_1</b></dt> 
<dd>Key for going one page down in the viewed node.</dd> 
<dt><b>KEY_PGDN_2</b></dt> 
<dd>Alternate key for going one page down in the viewed node.</dd> 
<dt><b>KEY_PGDN_AUTO_1</b></dt> 
<dd>Key for going to the next node when you're at the end of node (default is zero -- turned off).</dd> 
<dt><b>KEY_PGDN_AUTO_2</b></dt> 
<dd>Alternate key for going to the next node when you're at the end of node (default is space, as for pgdn_2).</dd> 
<dt><b>KEY_HOME_1</b></dt> 
<dd>Key for going to the beginning of the node.</dd> 
<dt><b>KEY_HOME_2</b></dt> 
<dd>Alternate key for going to the beginning of the node.</dd> 
<dt><b>KEY_PGUP_1</b></dt> 
<dd>Key for going one page up in the viewed node.</dd> 
<dt><b>KEY_PGUP_2</b></dt> 
<dd>Alternate key for going one page up in the viewed node.</dd> 
<dt><b>KEY_PGUP_AUTO_1</b></dt> 
<dd>Key for going to the `up' node, when being at the top of node. (Default value is zero -- turned off).</dd> 
<dt><b>KEY_PGUP_AUTO_2</b></dt> 
<dd>Alternate key for going to the `up' node, when being at the top of node. (Default value is `-', as for pgup_2).</dd> 
<dt><b>KEY_DOWN_1</b></dt> 
<dd>Key for scrolling the text down one line.</dd> 
<dt><b>KEY_DOWN_2</b></dt> 
<dd>Alternate key for scrolling the text down one line.</dd> 
<dt><b>KEY_TOP_1</b></dt> 
<dd>Key for going to the top (first) node.</dd> 
<dt><b>KEY_TOP_2</b></dt> 
<dd>Alternate key for going to the top (first) node.</dd> 
<dt><b>KEY_BACK_1</b></dt> 
<dd>Key for going back (in the history of viewed nodes).</dd> 
<dt><b>KEY_BACK_2</b></dt> 
<dd>Alternate key for going back (in the history of viewed nodes).</dd> 
<dt><b>KEY_FOLLOWLINK_1</b></dt> 
<dd>Key for following a hypertext link.</dd> 
<dt><b>KEY_FOLLOWLINK_2</b></dt> 
<dd>Alternate key for following a hypertext link.</dd> 
<dt><b>KEY_REFRESH_1</b></dt> 
<dd>Key for refreshing the screen (hard coded is the ^L value).</dd> 
<dt><b>KEY_REFRESH_2</b></dt> 
<dd>Alternate key for refreshing the screen.</dd> 
<dt><b>KEY_SHELLFEED_1</b></dt> 
<dd>Key for calling a shell command, and passing the viewed node to the stdin of that command.</dd> 
<dt><b>KEY_SHELLFEED_2</b></dt> 
<dd>Alternate key for calling a shell command, and passing the viewed node to the stdin of that command.</dd> 
<dt><b>KEY_QUIT_1</b></dt> 
<dd>Key for exiting the program.</dd> 
<dt><b>KEY_QUIT_2</b></dt> 
<dd>Alternate key for exiting the program.</dd> 
<dt><b>KEY_GOLINE_1</b></dt> 
<dd>Key for going to a specified line in file.</dd> 
<dt><b>KEY_GOLINE_2</b></dt> 
<dd>Alternate key for going to a specified line in file.</dd> 
<dt><b>KEY_PRINT_1</b></dt> 
<dd>Key for printing viewed node or man page.</dd> 
<dt><b>KEY_PRINT_2</b></dt> 
<dd>Alternate key for printing viewed node or man page.  </dd>
</dl> <p>The special mnemonics for keys (which are defined at present) are:</p> 
<dl> 
<dt><b>KEY_BREAK</b></dt> 
 
<dt><b>KEY_DOWN</b></dt> 
 
<dt><b>KEY_UP</b></dt> 
 
<dt><b>KEY_LEFT</b></dt> 
 
<dt><b>KEY_RIGHT</b></dt> 
 
<dt><b>KEY_DOWN</b></dt> 
 
<dt><b>KEY_HOME</b></dt> 
 
<dt><b>KEY_BACKSPACE</b></dt> 
 
<dt><b>KEY_NPAGE</b></dt> 
 
<dt><b>KEY_PPAGE</b></dt> 
 
<dt><b>KEY_END</b> [Note: this works probably <b>ONLY</b> with Linux ncurses]</dt> 
 
<dt><b>KEY_F(x)</b></dt> 
 
<dt><b>KEY_CTRL('c')</b></dt> 
<dd>- this assigns the key value to a <i>ctrl+c</i> combination. <i>c</i> may be any letter you wish.</dd> 
<dt><b>KEY_ALT('c')</b></dt> 
<dd>- this assigns the key value to a <i>alt+c</i> combination. <i>c</i> may be any letter you wish. If <i>alt</i> key won't work, you may use <i>ESC+key</i> combination.</dd> 
<dt><b>'c'</b></dt> 
<dd>- this means a printable character <i>c</i>. The syntax is just like in C/C++ ;).</dd> 
<dt><b>[number]</b></dt> 
<dd>- you can also specify key as its code number. It is useful e.g. when specifying control keys, and some nonstandard keys. A numerical value of zero turns given key binding off.  </dd>
</dl><p>See manual page for curs_getch (3x) for description of their meaning.</p><p>Warning! Try not to create some serious key binding conflicts!</p>
<p>The options in the last part of the example configuration file should be fairly self-explanatory. The variables that can be set to true or false do the same things as the command line arguments with the same names.</p> 
<dl> 
<dt><b>MANUAL</b></dt> 
<dd>If this is set to <b>true</b> the default is to first check for a man page, instead of a texinfo file.</dd> 
<dt><b>CUT-MAN-HEADERS</b></dt> 
<dd>If set to true, then pinfo tries to cut off the repeated headers throughout man pages.</dd> 
<dt><b>CUT-EMPTY-MAN-LINES</b></dt> 
<dd>If set to true, then pinfo tries to cut off the repeated newlines (i.e. it will shorten each set of consecutive newlines to one newline).</dd> 
<dt><b>RAW-FILENAME</b></dt> 
<dd>If set to true, the file argument is taken to be the name of a file in the current working directory, i.e. the directories in <b>INFOPATH</b> will only be searched if a file with this name is not in the working directory.</dd> 
<dt><b>APROPOS</b></dt> 
<dd>If set to true, <b>apropos</b> is called if no info or man page is found.</dd> 
<dt><b>DONT-HANDLE-WITHOUT-TAG-TABLE</b></dt> 
<dd>If set to <b>true</b> , pinfo will not attempt to display texinfo pages without tag tables.</dd> 
<dt><b>HTTPVIEWER</b></dt> 
<dd>Set this to the program you want to use to follow http links in documents.</dd> 
<dt><b>FTPVIEWER</b></dt> 
<dd>Set this to the program you want to use to follow ftp links in documents.</dd> 
<dt><b>MAILEDITOR</b></dt> 
<dd>Set this to your favorite email program, and it will be started if you follow an email link in a document.</dd> 
<dt><b>PRINTUTILITY</b></dt> 
<dd>Utility, which you use for printing. I.e. `lpr'. If you don't use any, you may also try something like `cat &gt;/dev/lp1', or sth. ;)</dd> 
<dt><b>MANLINKS</b></dt> 
<dd>This specifies the section names, which may be referenced in your man pages (i.e. Xtoolkit man pages match the section 3Xt (see for example XtVaCreateWidget) manpage), Xlib function pages match section 3X11, etc. Such extensions may not be recognized by default, so it is a good idea to add them).</dd> 
<dt><b>INFOPATH</b></dt> 
<dd>This allows you to override the default search path for info pages. The paths should be separated by colons.</dd> 
<dt><b>MAN-OPTIONS</b></dt> 
<dd>This specifies the options, which should be passed to the `man' program. (see <a href="/docs/linux/man/1-man/">man</a>(1) for description of what they're like).</dd> 
<dt><b>STDERR-REDIRECTION</b></dt> 
<dd>Pinfo allows you to redirect the stderr output of called programs. For example if you don't want to see man's error messages about manual page formatting, you can use <i>STDER-REDIRECTION=&quot;2&gt; /dev/null&quot;. This is the</i> <i>default.</i></dd> 
<dt><b>LONG-MANUAL-LINKS</b></dt> 
<dd>This is another true/false option, which decides whether your system supports long manual section names, or not. (i.e. &quot;3ncurses&quot; instead of &quot;3&quot;).</dd> 
<dt><b>FILTER-0xB7</b></dt> 
<dd>This decides, whether you want to convert 0xb7 chars to `o', or not. For example for iso-8859-2 fonts this makes man's list marks a bit nicer ;) (look for example at perl's man page, to see how those marks look like).</dd> 
<dt><b>QUIT-CONFIRMATION</b></dt> 
<dd>This decides whether you want to use quit confirmation on exit, or not.</dd> 
<dt><b>QUIT-CONFIRM-DEFAULT</b></dt> 
<dd>This yes/no option determines the default answer to the QUIT-CONFIRMATION dialog. (default answer is when you press a key, that does not match the asked question).</dd> 
<dt><b>CLEAR-SCREEN-AT-EXIT</b></dt> 
<dd>This true/false option determines if you want to have your screen cleared at exit, or no.</dd> 
<dt><b>CALL-READLINE-HISTORY</b></dt> 
<dd>This true/false option determines if you want to have a prompt of last history entry whenever calling readline wrapper, eg. in subsequent searches.</dd> 
<dt><b>HIGHLIGHTREGEXP</b></dt> 
<dd>This is an option, through which you may pass to pinfo regexps, which should be highlighted when working with document. Warning! This may turn very slow if you use it without care!</dd> 
<dt><b>SAFE-USER</b></dt> 
<dd>This option is used to pass the name of user, to which suid when pinfo is run with root privileges.</dd> 
<dt><b>SAFE-GROUP</b></dt> 
<dd>This option is used to pass the name of group, to which suid when pinfo is run with root privileges.  </dd>
</dl>  <h2>INTERNATIONALIZATION SUPPORT</h2>
<p>Pinfo implements general features of gnu gettext library (the thing, which you need to see national messages ;). But it is not the end. Pinfo allows you to use national info pages! You only need to put them to your info directory, into a subdirectory, which is called `$LANG'.</p>
 <h2>LICENSE</h2>
<p>This program is distributed under the terms of GPL.</p>
 <h2>BUGS</h2>
<p>Please send bug reports to the author.</p>
 <h2>AUTHOR</h2>
<p>Przemek Borys &lt;<b>pborys@dione.ids.pl</b>&gt; Bas Zoetekouw &lt;<b>bas@debian.org</b>&gt;</p>
<p>There was also a lot of other people, who contributed to this code. See the AUTHORS file.</p>
 <h2>COMMENTS</h2>
<p>The author would like to read some comments and suggestions from you, if any.</p>
