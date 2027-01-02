---
title: "fimrc(5)"
name: "fimrc"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fimrc/"
description: "fimrc – fim configuration file and language reference"
---

<p>fimrc – <b> fim </b> configuration file and language reference</p>
 <h2>SYNOPSIS</h2>
<pre><code>~/.fimrc
/usr/local/etc/fimrc
fim --script-from-stdin [ {options} ] &lt; {scriptfile}
fim --execute-script {scriptfile} [ {options} ]
fim --execute-commands {commands} [ {options} ]
fim --final-commands {commands} [ {options} ]
fim --write-scriptout {scriptfile} [ {options} ]
fim --write-scriptout /dev/stdout [ {options} ]
fim --chars-press :{commands} [ {options} ]
fim --chars-press :{commands} --chars-press '' [ {options} ]
fim --keysym-press {keysym} [ {options} ]</code></pre><h2>DESCRIPTION</h2>
<p>This page explains the <b>fim</b> scripting language, which is used for the <b>fimrc</b> configuration files, <i>{scriptfile}</i>s, or <i>{commands}</i> passed via command line <i>{options}</i>. This language can be used to issue commands (or programs) from the internal program command line accessed interactively by default through the &quot;:&quot; key (which can be customized via the &quot;<b>_console_key</b>&quot; variable). One may exit from command line mode by pressing the Enter key on an empty line (a non empty command line would be submitted for execution), or the Esc key (only in SDL mode). The general form of a fim command/program is shown in the next section.</p>

 <h2>FIM LANGUAGE GRAMMAR</h2>
<p>This section specifies the grammar of the <b>fim</b> language.</p>
<p>Language elements surrounded by a single quote (&quot;'&quot;) are literals.</p>
<p>Warning: at the present state, this grammar has conflicts. A future release shall fix them.</p>
<p> <br/> program: %empty <br/> | statement_list</p>
<p> <br/> statement_list: statement <br/> | statement ';' statement_list <br/> | non_atomic_statements_block statement_list <br/> | statements_block</p>
<p> <br/> non_atomic_statements_block: '{' statement_list '}' <br/> | INTEGER '{' statement_list '}' <br/> | conditional_statement</p>
<p> <br/> statements_block: atomic_statements_block <br/> | non_atomic_statements_block</p>
<p> <br/> conditional_statement: if_statement <br/> | loop_statement</p>
<p> <br/> if_statement: 'if' '(' expression ')' statements_block <br/> | 'if' '(' expression ')' statements_block 'else' statements_block</p>
<p> <br/> loop_statement: 'while' '(' expression ')' statements_block <br/> | 'do' statements_block 'while' '(' expression ')'</p>
<p> <br/> atomic_statements_block: statement ';' <br/> | statement ';' ';' <br/> | statement ';' ';' ';'</p>
<p> <br/> statement: '!' arguments <br/> | INTEGER ',' INTEGER IDENTIFIER <br/> | INTEGER ',' INTEGER IDENTIFIER arguments <br/> | INTEGER IDENTIFIER <br/> | SLASH_AND_REGEXP <br/> | '+' UNQUOTED_FLOAT '%' <br/> | '+' QUOTED_FLOAT '%' <br/> | '+' INTEGER '%' <br/> | '*' UNQUOTED_FLOAT <br/> | '*' QUOTED_FLOAT <br/> | '*' INTEGER <br/> | UNQUOTED_FLOAT '%' <br/> | QUOTED_FLOAT '%' <br/> | INTEGER '%' <br/> | '-' UNQUOTED_FLOAT '%' <br/> | '-' QUOTED_FLOAT '%' <br/> | '-' INTEGER '%' <br/> | INTEGER <br/> | '-' INTEGER <br/> | IDENTIFIER <br/> | IDENTIFIER FILE_PATH <br/> | IDENTIFIER arguments <br/> | INTEGER IDENTIFIER arguments <br/> | IDENTIFIER '=' expression</p>
<p> <br/> arguments: expression <br/> | expression arguments</p>
<p> <br/> expression: '(' expression ')' <br/> | expression '.' expression <br/> | '!' expression <br/> | expression '%' expression <br/> | expression '+' expression <br/> | expression '-' expression <br/> | expression '*' expression <br/> | expression '/' expression <br/> | expression '&lt;' expression <br/> | expression '&gt;' expression <br/> | expression '||' expression <br/> | expression BOR expression <br/> | expression '&amp;&amp;' expression <br/> | expression BAND expression <br/> | expression '&gt;=' expression <br/> | expression '&lt;=' expression <br/> | expression '!=' expression <br/> | expression '==' expression <br/> | expression '=~' expression <br/> | '-' expression <br/> | IDENTIFIER <br/> | INTEGER <br/> | QUOTED_FLOAT <br/> | UNQUOTED_FLOAT <br/> | STRING</p>
<p>A STRING can be either a single quoted string or a double quoted string. A floating point number can be either unquoted (UNQUOTED_FLOAT) or quoted (QUOTED_FLOAT). A QUOTED_FLOAT is a floating point number, either single (&quot;'&quot;) or double (&quot;&quot;&quot;) quoted. An INTEGER shall be an unsigned integer number. An IDENTIFIER shall be one of the valid fim commands (see <b>COMMANDS REFERENCE</b> ) or a valid alias. A VARIABLE shall be an already declared or undeclared variable identifier (see <b>VARIABLES REFERENCE</b> ) or a valid alias, created using the <b>alias</b> command. The &quot;=~&quot; operator treats the right expression as a STRING, and uses it as a regular expression for matching purposes. The SLASH_AND_REGEXP is a slash (&quot;/&quot;) followed by a STRING, interpreted as a regular expression. If 'INTEGER , INTEGER IDENTIFIER arguments' is encountered, command IDENTIFIER will be repeated on each file in the interval between the two INTEGERs, and substituting the given file name to any '{}' found in the commands arguments (which must be quoted in order to be treated as strings). See <i>regex</i>(1) for regular expression syntax.</p>
<p>The way some one-line statements are evaluated:</p>

<pre>:       enter command line mode (here one can use readline bindings as C-r, C-s, M-b, M-f, ...)
:<i>{number}</i>       jump to <i>{number}</i>^th image in the list
:^	        jump to first image in the list
:$	        jump to last image in the list
:*<i>{factor}</i>      scale the image by <i>{factor}</i>
:<i>{scale}</i>%       scale the image to the desired <i>{scale}</i>
:+<i>{scale}</i>%       scale the image up to the desired percentage <i>{scale}</i> (relatively to the original)
:-<i>{scale}</i>%       scale the image down to the desired percentage <i>{scale}</i> (relatively to the original)
/<i>{regexp}</i>		 entering the pattern <i>{regexp}</i> (with '/') makes fim jump to the next image whose filename matches <i>{regexp}</i>
/*.png$		 entering this pattern (with '/') makes fim jump to the next image whose filename ends with 'png'
/png		 a shortcut for '/.*png.*'
2,4 stdout '{}'	print three filenames to standard output.
!<i>{syscmd}</i>		executes the <i>{syscmd}</i> quoted string as an argument to the  &quot;system&quot; fim command.
</pre> <h2>COMMANDS REFERENCE</h2>
<p><b>alias</b> <br/> alias [<i>{identifier}</i> [<i>{commands}</i> [<i>{description}</i>]]] <br/> Without arguments, lists the current aliases. <br/> With one, shows an identifier's assigned command. <br/> With two, assigns to an identifier a user defined command or sequence of commands. <br/> With three, also assigns a help string. <br/>
</p>
<p><b>align</b> <br/> align ['bottom'|'top'|'left'|right']: if image larger than drawing area, align one side of the image to the border. <br/> align 'center': align equally far from all sides. <br/> align 'info': print internal alignment information. <br/>
</p>
<p><b>autocmd</b> <br/> autocmd <i>{event}</i> <i>{pattern}</i> <i>{commands}</i>: manipulate autocommands (inspired from Vim autocmd's). <br/> Without arguments, list autocommands. <br/> With arguments, specifies for which type of event and which current file open, which commands to execute. <br/> See the default built-in configuration files for examples. <br/>
</p>
<p><b>autocmd_del</b> <br/> autocmd_del: specify autocommands to delete. <br/> Usage: autocmd_del <i>{event}</i> <i>{pattern}</i> <i>{commands}</i>. <br/>
</p>
<p><b>basename</b> <br/> basename <i>{filename}</i>: returns the basename of <i>{filename}</i> in the '_last_cmd_output' variable. <br/>
</p>
<p><b>bind</b> <br/> bind [<i>{keysym}</i> [<i>{commands}</i> [<i>{description}</i>]]]: bind a key <i>{keysym}</i> to <i>{commands}</i>. <br/> Optional <i>{description}</i> specifies a documentation string. <br/> If <i>{keysym}</i> is at least two characters long and begins with 0 (zero), the integer number after the 0 will be treated as a raw keycode to bind the specified <i>{keysym}</i> to. <br/> Use the '_verbose_keys' variable to discover (display device dependent) raw keys. <br/> Key binding is dynamical, so you can bind keys even during program's execution. <br/> You can get a list of valid symbols (keysyms) by invoking dump_key_codes or in the man page. <br/>
</p>
<p><b>cd</b> <br/> cd <i>{path}</i>: change the current directory to <i>{path}</i>. <br/> If <i>{path}</i> is a file, use its base directory name. <br/> cd '-' changes to the previous current directory (before the last ':cd <i>{path}</i>' command). <br/>
</p>
<p><b>clear</b> <br/> clear: clear the virtual console. <br/>
</p>
<p><b>commands</b> <br/> commands: display the existing commands. <br/>
</p>
<p><b>color</b> <br/> color ['desaturate']: desaturate the displayed image colors. <br/> color ['negate']: negate the displayed image colors. <br/> color ['colorblind'|'c'|'deuteranopia'|'d']: simulate a form of the deuteranopia color vision deficiency (cvd). <br/> color ['protanopia'|'p']: simulate a form of the protanopia cvd. <br/> color ['tritanopia'|'t']: simulate a form of the tritanopia cvd. <br/> color ['daltonize'|'D']: if following a cvd specification, attempts correcting it. <br/> color ['identity']: populate the image with 'RGB identity' pixels. <br/> To get back the original, you have to reload the image. <br/>
</p>
<p><b>crop</b> <br/> crop: crop image to a centered rectangle, half the width and half the height. <br/> crop <i>{p}</i>: crop image to the middle <i>{p}</i> horizontal percent and <i>{p}</i> vertical percent of the image. <br/> crop <i>{w}</i> <i>{h}</i>: crop image to the middle <i>{w}</i> horizontal percent and <i>{h}</i> vertical percent of the image. <br/> crop <i>{x1}</i> <i>{y1}</i> <i>{x2}</i> <i>{y2}</i>: crop image to the area between the upper left (<i>{x1}</i>,<i>{y1}</i>) and lower right (<i>{x2}</i>,<i>{y2}</i>) corner. <br/> Units are intended as percentage (0 to 100). <br/> Note: still experimental functionality. <br/>
</p>
<p><b>desc</b> <br/> desc 'load' <i>{filename}</i> [<i>{sepchar}</i>]: load description file <i>{filename}</i>, using the optional <i>{sepchar}</i> character as separator. <br/> desc 'reload': load once again description files specified at the command line with --load-image-descriptions-file, with respective separators. <br/> desc ['-all'] ['-append'] ['-nooverw'] 'save' <i>{filename}</i> [<i>{sepchar}</i>]: save current list descriptions to file <i>{filename}</i>, using the optional <i>{sepchar}</i> character as separator, and if '-all' is present then save the variables, and if '-append' is present then only append, and if '-nooverw' is present then do not overwrite existing files. <br/> See documentation of --load-image-descriptions-file for the format of <i>{filename}</i>. <br/>
</p>
<p><b>display</b> <br/> display ['reinit' <i>{string}</i> | 'resize' <i>{w}</i> <i>{h}</i> | ['menuadd' <i>{menuspec}</i>|'menudel'|'v'|'V'] ]: display the current file contents or change display settings. <br/> If 'reinit' switch is supplied, the <i>{string}</i> specifier is used to reinitialize the display device parameters like e.g. resolution, window system options; see the --output-device command line switch for allowed values. <br/> If 'resize' and no argument, ask the window manager to resize the window like the image. <br/> If 'resize' and two arguments, these are used to reset width and height of the current window. <br/> In the 'menuadd' case, use <i>{menuspec}</i> as GTK window menu specification. This specification string argument can be repeated. Each argument has form M/S. M is a slash-separated submenu location, with optional '_' (underscore) before a GTK accelerator character (e.g. &quot;File&quot;, &quot;_File&quot;, &quot;View/Scale&quot;, &quot;_View/Scale&quot;). M cannot be empty and must be followed by a '/'. S can specify a simple entry, a toggle entry, or radio buttons. If a simple entry, it consists of one to three sections separated by &quot; &quot; (two spaces). If M begins with two non-alphanumeric symbols, these will be used as separators, instead of the two spaces. The first section is the name of the menu entry (a label), the second is a command specification, the third is a shortcut character. The following labels are special and if followed by '/', they create custom menus: FimMenuLimit (pre-categorized &quot;limit&quot;-based commands based on actual &quot;desc&quot; command data), FimMenuCommands (with commands), FimMenuAliases (with aliases), FimMenuKeyBindings (with bindings), FimMenuVariables (with variables' values), FimMenuCommandsHelp (commands help), FimMenuAliasesHelp (aliases help), FimMenuKeyBindingsHelp (bindings help), FimMenuVariablesHelp (variables' help). A toggle button specification can take the form 'toggle__'<i>{identifier}</i>'__'<i>{value}</i>'__'<i>{value}</i> and starts the toggle button with the second <i>{value}</i> (which has to be different). Actually, between 'toggle' and the second value, instead of '__' you can use any two same punctuation signs or Tab characters consistently. E.g. &quot;menu/label toggle___v__1__2 &quot; or &quot;menu/label toggle::_v::1::2 &quot; are ok, but &quot;menu/label toggle___v__1__1 &quot; or &quot;menu/label toggle___v::1::2 &quot; are not. A radio buttons specification has as many sections as radio buttons, separated internally by double spaces, and consisting each by a string, two spaces, an assignment <i>{identifier}</i>=<i>{value}</i> (notice no quotes are necessary around <i>{value}</i>, and repetitions are illegal), two spaces, and an optional accelerator character (e.g. &quot;m/first: v=1 a second: v=2 b third: v=3 c&quot; is ok, but &quot;m/first: v=1 a second: v=2 b third: v=2 c&quot; is not). <br/> Option 'menudel' removes all menus. <br/> Note: 'menuadd' and 'menudel' are only valid for the <b>gtk</b> mode and are experimental. In particular, currently there are limitations on which characters are allowed in menu command specifications; the recommended workaround is to use aliases. <br/> Experimental option 'v' increases internal verbosity for some graphical outputs; experimental option 'V' decreases it. <br/> See also the '_debug_commands' variable. <br/>
</p>

<p><b>dump_key_codes</b> <br/> dump_key_codes: dump the active key codes (unescaped, for inspection purposes). <br/>
</p>
<p><b>echo</b> <br/> echo <i>{args}</i>: print the <i>{args}</i> on console. <br/>
</p>
<p><b>else</b> <br/> if(<i>expression</i>){<i>action</i>;}['else'{<i>action</i>;}]: see if. <br/>
</p>
<p><b>eval</b> <br/> eval <i>{args}</i>: evaluate <i>{args}</i> as commands, executing them. <br/>
</p>
<p><b>exec</b> <br/> exec <i>{filename(s)}</i>: execute script <i>{filename(s)}</i>. <br/>
</p>
<p><b>font</b> <br/> font 'scan' [<i>{dirname}</i>]: scan <i>{dirname}</i> or /usr/share/consolefonts looking for fonts in the internal fonts list. <br/> font 'load' <i>{filename}</i>: load font <i>{filename}</i>. <br/> font {'next'|'prev'}: load next or previous font from the internal fonts list. <br/> font 'info': print current font filename. <br/>
</p>
<p><b>getenv</b> <br/> getenv <i>{identifier}</i>: create a variable with the same value as the '<i>{identifier}</i>' environment variable, but with an identifier prefixed by 'ENV_'. So e.g. getenv 'DISPLAY' creates 'ENV_DISPLAY'. Nothing is being printed; no variable is created if <i>{identifier}</i> is empty. <br/>
</p>
<p><b>goto</b> <br/> goto {['+'|'-']<i>{number}</i>['%']['f'|'p'|'F'|'P']}+ | {/<i>{regexp}</i>/} | {?<i>{filename}</i>} | {'+//'} | {'+/'|'-/'}[<i>C</i>] | {{'+'|'-'}<i>{identifier}</i>['+']}: jump to an image. <br/> If <i>{number}</i> is given, and not surrounded by any specifier, go to image at index <i>{number}</i>. <br/> If followed by '%', the effective index is computed as a percentage to the current available images. <br/> If prepended by '-' or '+', the jump is relative to the current index. <br/> The 'f' specifier asks for the jump to occur within the files (same for 'F', but accelerates if keep pressing). <br/> The 'p' specifier asks for the jump to occur in terms of pages, within the current file (same for 'P', but accelerates if keep pressing). <br/> If there's only one file in the list and no 'f' specified, a 'p' will be implied, for a page jump. <br/> The above form can be concatenated several times, but only the last occurrence of either file or page goto will be effective. <br/> If /<i>{regexp}</i>/ is given, jump to the first image matching the given /<i>{regexp}</i>/ regular expression pattern. <br/> If the argument starts with ?, jump to the filename following ?. <br/> If given '+//', jump to the first different image matching the last given regular expression pattern. <br/> With '+/'<i>C</i> or '-/'<i>C</i>, jump to the next or the previous file according to <i>C</i>: if 's' if same directory, if 'd' if down the directory hierarchy, if 'u' if down the directory hierarchy, if 'b' if same basename, if upper case match is negative, if missing defaults to 'S' (jump to file in different dir). <br/> If <i>{identifier|identifier2...}]</i> is encountered after a '+' or '-' sign, jump to the next or the previous image having a different value for any corresponding i:<i>{identifier}</i> (a trailing '+' requires a non empty value). <br/> Matching can occur on both file name and description, possibly loaded via desc or --load-image-descriptions-file; see also '_lastgotodirection' and '_re_search_opts'. <br/> <br/> You can specify multiple arguments to goto: those after the first one triggering a jump are ignored. <br/> Executes autocommands for events PreGoto and PostGoto. Keeping pressed shall accelerate images browsing. <br/>
</p>
<p><b>help</b> <br/> help [<i>{identifier}</i>]: provide online help, assuming <i>{identifier}</i> is a variable, alias, or command identifier. <br/> If <i>{identifier}</i> begins with '/', search on the help contents, and show a list of matching items. <br/> A list of commands can be obtained simply invoking 'commands'; a list of aliases with 'alias'; a list of bindings with 'bind'; a list of variables with 'variables'. <br/>
</p>
<p><b>if</b> <br/> if(<i>expression</i>){<i>action</i>;}['else'{<i>action</i>;}]: see 'else'. <br/>
</p>
<p><b>info</b> <br/> info: display information about the current file. <br/>
</p>
<p><b>limit</b> <br/> limit {'-list'|'-listall'} 'variable'|['-further'|'-merge'|'-subtract'] [{<i>expression</i>} |{<i>variable</i>} <i>{value}</i>]: A browsable file list filtering function (like limiting in the 'mutt' program). Uses information loaded via --load-image-descriptions-file. <br/> <br/> If invoked with '-list'/'-listall' only, will list the current description variable ids. <br/> <br/> If invoked with '-list'/'-listall' 'id', will list set values for the variable 'id'. <br/> <br/> If '-further' is present, will start with the current list; if not, with the full list. <br/> <br/> If '-merge' is present, new matches will be merged in the existing list and sorted. <br/> <br/> If '-subtract' is present, sort and filter out matches. <br/> <br/> If {<i>variable</i>} and {value} are provided, limit to files having property {<i>variable</i>} set to <i>{value}</i>. <br/> <br/> If {<i>expression</i>} is one exclamation point ('!'), will limit to the currently marked files only. <br/> <br/> If {<i>expression</i>} is '~!' will limit to files with unique basename. <br/> <br/> if '~=', to files with duplicate basename. <br/> <br/> if '~^', to the first of the files with duplicate basename. <br/> <br/> if '~$', to the last of the files with duplicate basename. <br/> <br/> On '~i' [<i>MINIDX</i>][-][<i>MAXIDX</i>], (each a number possibly followed by a multiplier 'K') will limit on filenames in position <i>MINIDX</i> to <i>MAXIDX</i>. <br/> <br/> On '~z' will limit to files having the current file's size. <br/> <br/> on '~z' [<i>MINSIZE</i>][-][<i>MAXSIZE</i>], (each a number possibly followed by a multiplier among 'k','K','m','M') will limit on filesize within these limits. <br/> <br/> on '~d' will limit to files having the current file's date +- one day. <br/> <br/> on '~d' [<i>MINTIME</i>][-][<i>MAXTIME</i>], (each the count of seconds since the Epoch (First of Jan. of 1970) or a date as <i>DD</i>/<i>MM</i>/<i>YYYY</i>) will limit on file time (struct stat's 'st_mtime', in seconds) within this interval. <br/> <br/> For other values of {<i>expression</i>}, limit to files whose description string matches {<i>expression</i>}. <br/> <br/> Invoked with no arguments, the original browsable files list is restored. <br/>
</p>
<p><b>list</b> <br/> list: display the files list. <br/> list 'random_shuffle': randomly shuffle the file list. <br/> list 'reverse': reverse the file list. <br/> list 'clear': clear the file list. <br/> list 'sort': sort the file list. <br/> list 'sort_basename': sort the file list according to base name. <br/> list 'sort_comment': sort the file list according to the value of the _comment variable. <br/> list 'sort_var' <i>{var}</i>: sort the file list according to the value of the i:<i>{var}</i> variable. <br/> list 'vars'|'variables': list variables in all i:* read from description file. <br/> list 'sort_fsize': sort the file list according to file size. <br/> list 'sort_mtime': sort the file list according to modification date. <br/> list 'pop': remove the current file from the files list, and step back. <br/> list 'remove' [<i>{filename(s)}</i>]: remove the current file, or the <i>{filename(s)}</i>, if specified. <br/> list 'push' <i>{filename(s)}</i>: push <i>{filename(s)}</i> to the back of the files list. <br/> list 'filesnum': display the number of files in the files list. <br/> list 'mark' [<i>{args}</i>]: mark image file names for stdout printing at exit, with <i>{args}</i> mark the ones matching according to the rules of the 'limit' command, otherwise the current file. <br/> list 'unmark' [<i>{args}</i>]: unmark marked image file names, with <i>{args}</i> unmark the ones matching according to the rules of the 'limit' command, otherwise the current file. <br/> list 'marked': show which files have been marked so far. <br/> list 'dumpmarked': dump to stdout the marked files (you usually want to 'unmarkall' afterwards). <br/> list 'markall': mark all the current list files. <br/> list 'unmarkall': unmark all the marked files. <br/> list 'pushdir' <i>{dirname}</i>: push all the files in <i>{dirname}</i>, when matching the regular expression in variable _pushdir_re or, if empty, from constant regular expression '.(JPG|PNG|GIF|BMP|TIFF|TIF|JPEG|JFIF|PPM|PGM|PBM|PCX|QOI|AVIF|WEBP)$'. <br/> list 'pushdirr' <i>{dirname}</i>: like pushdir, but also push encountered directory entries recursively. <br/> list 'swap': move the current image filename to the first in the list (you'll have to invoke reload to see the effect). <br/> Of the above commands, several are temporarily not available for the duration of a background load (enabled by --background-recursive), which lasts until _loading_in_background is 0. <br/>
</p>
<p><b>load</b> <br/> load: load the image, if not yet loaded (see also 'reload'). <br/> Executes autocommands for events PreLoad and PostLoad. <br/>
</p>
<p><b>pan</b> <br/> pan <i>{vsteps}</i>% <i>{hsteps}</i>%: pan the image to <i>{vsteps}</i> percentage steps from the top and <i>{hsteps}</i> percentage steps from left. <br/> pan <i>{vsteps}</i> <i>{hsteps}</i>: pan the image to <i>{vsteps}</i> pixels from the top and <i>{hsteps}</i> pixels from left. <br/> pan {'down'|'up'|'left'|'right'|'ne'|'nw'|'se'|'sw'}[+-] [<i>{steps}</i>['%']]: pan the image <i>{steps}</i> pixels in the desired direction. <br/> If the '%' specifier is present, <i>{steps}</i> is treated as a percentage of current screen dimensions. <br/> If <i>{steps}</i> is not specified, the '_steps' variable is used. <br/> If present, the '_hsteps' variable is considered for horizontal panning. <br/> A '+' (or '-') sign at the end of the first argument jumps to next (or previous) if border is reached. <br/> If present, the '_vsteps' variable is considered for vertical panning. <br/> The variables may be terminated by the '%' specifier. <br/> Executes autocommands for events PrePan and PostPan. <br/>
</p>
<p><b>popen</b> <br/> popen <i>{syscmd}</i>: pipe a command, invoking popen(): spawns a shell, invoking '<i>{syscmd}</i>' and executing as fim commands the output of '<i>{syscmd}</i>'. Can be disabled at configure time with --disable-system. <br/>
</p>
<p><b>pread</b> <br/> pread <i>{args}</i>: execute <i>{args}</i> as a shell command and read the output as an image file (using 'popen'). Can be disabled at configure time with --disable-system. <br/>
</p>
<p><b>prefetch</b> <br/> prefetch: prefetch (read into the cache) the two nearby image files (next and previous), for a faster subsequent opening. <br/> Executes autocommands for events PrePrefetch and PostPrefetch. <br/> See also the '_want_prefetch' variable. <br/>
</p>
<p><b>pwd</b> <br/> pwd: print the current directory name, and updates the '_pwd' variable. <br/>
</p>
<p><b>quit</b> <br/> quit [<i>{number}</i>]: terminate the program. <br/> If <i>{number}</i> is specified, use it as the program return status. <br/> Note that autocommand 'PostInteractiveCommand' does not trigger after this command. <br/>
</p>
<p><b>recording</b> <br/> recording 'start': start recording the executed commands. <br/> recording 'stop': stop recording the executed commands. <br/> recording 'dump': dump in the console the record buffer. <br/> recording 'execute': execute the record buffer. <br/> recording 'repeat_last': repeat the last performed action. <br/>
</p>
<p><b>redisplay</b> <br/> redisplay: re-display the current file contents. <br/>
</p>
<p><b>reload</b> <br/> reload [<i>{arg}</i>]: load the image into memory. <br/> If <i>{arg}</i> is present, force reloading, bypassing the cache (see also 'load'). <br/> Executes autocommands for events PreReload and PostReload. <br/>
</p>
<p><b>rotate</b> <br/> rotate <i>{number}</i>: rotate the image the specified amount of degrees. If unspecified, by one. If you are interested in orthogonal rotations, see '_orientation' and related aliases. <br/> Executes autocommands for events PreScale and PostScale. <br/>
</p>
<p><b>scale</b> <br/> scale {['+'|'-']<i>{value}</i>['%']|'*'<i>{value}</i>|'w'|'h'|'a'|'b'|'+[+-*/]'|['&lt;'|'&gt;']|'shadow'}: scale the image according to a scale <i>{value}</i> (e.g.: 0.5,40%,'w','h','a','b'). <br/> If given '*' and a value, multiply the current scale by that value. <br/> If given 'w', scale according to the screen width. <br/> If given 'h', scale to the screen height. <br/> If given 'a', to the minimum of 'w' and 'h'. <br/> If given 'b', like 'a', provided that the image width exceeds 'w' or 'h'. <br/> If <i>{value}</i> is a number, scale relatively to the original image width. <br/> If the number is followed by '%', the relative scale is treated as a percentage. <br/> If given '++'('+-'), increment (decrement) the '_magnify_factor', '_reduce_factor' variables by '_scale_factor_delta'. <br/> If given '+*'('+/'), multiply (divide) the '_magnify_factor', '_reduce_factor' variables by '_scale_factor_multiplier'. <br/> If given '&lt;' (or '&gt;'), shrink (or magnify) image using nearest mipmap (cached pre-scaled version). If given 'shadow' as a parameter, search a same-named file in one of the directories specified to --load-shadow-dir. <br/> Executes autocommands for events PreScale and PostScale. <br/>
</p>
<p><b>scroll</b> <br/> scroll: scroll down the image, going next when hitting the bottom. <br/> scroll 'forward': scroll the image as we were reading left to right (see '_scroll_skip_page_fraction' variable). <br/> Executes autocommands for events PrePan and PostPan. <br/>
</p>
<p><b>set</b> <br/> set: returns a list of variables which are set. <br/> set <i>{identifier}</i>: returns the value of variable <i>{identifier}</i>. <br/> set <i>{identifier}</i> <i>{value}</i>: sets variable <i>{identifier}</i> to value <i>{value}</i>. <br/>
</p>
<p><b>set_commandline_mode</b> <br/> set_commandline_mode: set console mode. Note that the mode will change only after the current block of commands is evaluated. <br/>
</p>
<p><b>set_interactive_mode</b> <br/> set_interactive_mode: set interactive mode. Note that the mode will change only after the current block of commands is evaluated. <br/>
</p>
<p><b>sleep</b> <br/> sleep [<i>{number}</i>]: sleep for the specified number of seconds (or 1, if unspecified). <br/>
</p>
<p><b>status</b> <br/> status: set the status line to the collation of the given arguments. <br/>
</p>
<p><b>stderr</b> <br/> stderr <i>{args}</i>: writes to stderr its arguments <i>{args}</i>. <br/>
</p>
<p><b>stdout</b> <br/> stdout <i>{args}</i>: writes to stdout its arguments <i>{args}</i>. <br/>
</p>
<p><b>system</b> <br/> system <i>{syscmd}</i>: get the output of executing the <i>{syscmd}</i> system command. Uses the popen() system call. Usually popen invokes &quot;/bin/sh -c <i>{syscmd}</i>&quot;. This might not handle a multi-word command; in that case you have to put it into a script. See 'man popen' for more. Can be disabled at configure time with --disable-system. <br/>
</p>
<p><b>variables</b> <br/> variables: display the existing variables. <br/>
</p>
<p><b>unalias</b> <br/> unalias <i>{identifier}</i> | '-a': delete the alias <i>{identifier}</i> or all aliases (use '-a', not -a). <br/>
</p>
<p><b>unbind</b> <br/> unbind <i>{keysym}</i>: unbind the action associated to a specified <i>{keysym}</i> <br/> If <i>{keysym}</i> is at least two characters long and begins with 0 (zero), the integer number after the 0 will be treated as a raw keycode to bind the specified <i>{keysym}</i> to. <br/> Use the '_verbose_keys' variable to discover (display device dependent) raw keys. <br/>
</p>
<p><b>while</b> <br/> while(<i>expression</i>){<i>action</i>;}: A conditional cycle construct. <br/> May be interrupted by hitting the 'Esc' or the ':' key. <br/>
</p>
<p><b>window</b> <br/> window <i>{args}</i>: this command is disabled. <br/>
</p>
 <h2>KEYSYMS REFERENCE</h2>
<p>&quot; &quot; &quot;!&quot; '&quot;' &quot;#&quot; &quot;$&quot; &quot;%&quot; &quot;&amp;&quot; &quot;'&quot; &quot;(&quot; &quot;)&quot; &quot;*&quot; &quot;+&quot; &quot;,&quot; &quot;-&quot; &quot;.&quot; &quot;/&quot; &quot;0&quot; &quot;1&quot; &quot;2&quot; &quot;3&quot; &quot;4&quot; &quot;5&quot; &quot;6&quot; &quot;7&quot; &quot;8&quot; &quot;9&quot; &quot;:&quot; &quot;;&quot; &quot;&lt;&quot; &quot;=&quot; &quot;&gt;&quot; &quot;?&quot; &quot;@&quot; &quot;A&quot; &quot;Any&quot; &quot;B&quot; &quot;Backspace&quot; &quot;C&quot; &quot;C-a&quot; &quot;C-b&quot; &quot;C-c&quot; &quot;C-d&quot; &quot;C-e&quot; &quot;C-f&quot; &quot;C-g&quot; &quot;C-h&quot; &quot;C-i&quot; &quot;C-j&quot; &quot;C-k&quot; &quot;C-l&quot; &quot;C-m&quot; &quot;C-n&quot; &quot;C-o&quot; &quot;C-p&quot; &quot;C-q&quot; &quot;C-r&quot; &quot;C-s&quot; &quot;C-t&quot; &quot;C-u&quot; &quot;C-v&quot; &quot;C-w&quot; &quot;C-x&quot; &quot;C-y&quot; &quot;C-z&quot; &quot;D&quot; &quot;Del&quot; &quot;Down&quot; &quot;E&quot; &quot;End&quot; &quot;Enter&quot; &quot;Esc&quot; &quot;F&quot; &quot;F1&quot; &quot;F10&quot; &quot;F11&quot; &quot;F12&quot; &quot;F2&quot; &quot;F3&quot; &quot;F4&quot; &quot;F5&quot; &quot;F6&quot; &quot;F7&quot; &quot;F8&quot; &quot;F9&quot; &quot;G&quot; &quot;H&quot; &quot;Home&quot; &quot;I&quot; &quot;Ins&quot; &quot;J&quot; &quot;K&quot; &quot;L&quot; &quot;Left&quot; &quot;M&quot; &quot;N&quot; &quot;O&quot; &quot;P&quot; &quot;PageDown&quot; &quot;PageUp&quot; &quot;Q&quot; &quot;R&quot; &quot;Right&quot; &quot;S&quot; &quot;T&quot; &quot;Tab&quot; &quot;U&quot; &quot;Up&quot; &quot;V&quot; &quot;W&quot; &quot;X&quot; &quot;Y&quot; &quot;Z&quot; &quot;[&quot; &quot;\&quot; &quot;]&quot; &quot;^&quot; &quot;_&quot; &quot;`&quot; &quot;a&quot; &quot;b&quot; &quot;c&quot; &quot;d&quot; &quot;e&quot; &quot;f&quot; &quot;g&quot; &quot;h&quot; &quot;i&quot; &quot;j&quot; &quot;k&quot; &quot;l&quot; &quot;m&quot; &quot;n&quot; &quot;o&quot; &quot;p&quot; &quot;q&quot; &quot;r&quot; &quot;s&quot; &quot;t&quot; &quot;u&quot; &quot;v&quot; &quot;w&quot; &quot;x&quot; &quot;y&quot; &quot;z&quot; &quot;{&quot; &quot;|&quot; &quot;}&quot; &quot;~&quot;</p>
 <h2>AUTOCOMMANDS REFERENCE</h2>
<p>Available autocommands are: PreScale, PostScale, PrePan, PostPan, PreRedisplay, PostRedisplay, PreDisplay, PostDisplay, PrePrefetch, PostPrefetch, PreReload, PostReload, PreLoad, PostLoad, PreGoto, PostGoto, PreConfigLoading, PostConfigLoading, PreHardcodedConfigLoading, PostHardcodedConfigLoading, PreUserConfigLoading, PostUserConfigLoading, PreGlobalConfigLoading, PostGlobalConfigLoading, PreInteractiveCommand, PostInteractiveCommand, PreExecutionCycle, PostExecutionCycle, PreExecutionCycleArgs, PreWindow, PostWindow, and they are triggered on actions as suggested by their name. <br/> Those associated to actual commands are mentioned in the associated commands reference.</p> <h2>VARIABLES REFERENCE</h2>
<p>If undeclared, a variable will evaluate to 0.</p>
<p>When assigning a variable to a string, use single or double quoting, otherwise it will be treated as a number.</p>
<p>The namespaces in which variables may exist are: current image, global. A namespace is specified by a prefix, which can be: 'i:', be prepended to the variable name. The global namespace is equivalent to the empty one:''. The special variable i:* expands to the collation of all the name-value pairs for the current image.</p>
<p>In the following, the [internal] variables are the ones referenced in the source code (not including the hardcoded configuration, which may be inspected and/or invalidated by the user at runtime).</p>
<p><b>_TERM</b> [out,g:] the environment TERM variable. <br/> <b>__exif_flipped</b> [out,i:] flipping information, read from the EXIF tags of a given image. <br/> <b>__exif_mirrored</b> [out,i:] mirroring information, read from the EXIF tags of a given image. <br/> <b>_all_file_loaders</b> [out,g:] space-separated list of hardcoded file loaders usable with _file_loader. <br/> <b>_archive_files</b> [in,g:] If non-empty, a regular expression matching the filenames to be treated as archives (multipage files). If empty, &quot;.(RAR|ZIP|TAR|TAR.GZ|TGZ|TAR.BZ2|TBZ|TBZ2|CBR|CBZ|LHA|7Z|XAR|ISO)$&quot; is used. Within each archive, only filenames matching the regular expression in the _pushdir_re variable are considered for loading. <br/> <b>_autocmd_trace_stack</b> [in,g:] dump to stdout autocommands (autocmd) stack trace during their execution (for debugging purposes). <br/> <b>_autodesaturate</b> [in,g:] if 1, desaturate all images. <br/> <b>_autoflip</b> [in,g:] if 1, flip all images. <br/> <b>_automirror</b> [in,g:] if 1, mirror all images. <br/> <b>_autonegate</b> [in,g:] if 1, negate all images. <br/> <b>_autotop</b> [in,g:] if 1, align to the top freshly loaded images. <br/> <b>_buffered_in_tmpfile</b> [out,i:] if an image has been temporarily converted and decoded from a temporary file, its name is here. <br/> <b>_cache_control</b> [in,g:] string for cache control. If it starts with 'm', cache mipmaps; if it starts with 'M' then do not not cache them. Otherwise defaults apply. <br/> <b>_cache_status</b> [out,g:] string with current information on cache status. <br/> <b>_cached_images</b> [out,g:] the number of images currently cached. <br/> <b>_caption_over_image</b> [in,g:] if set to a value different than 0, display a custom comment string specified according to the value of _caption_over_image_fmt; if larger than 1, with black background; if 3, draw above the image, with no overlap. Occupies at most half of the screen. <br/> <b>_caption_over_image_fmt</b> [in,g:] custom info format string, displayed in a caption over the image; if unset: i:_comment; otherwise a custom format string specified just as _info_fmt_str. <br/> <b>_command_expansion</b> [in,g:] if 1, enable autocompletion (on execution) of alias and command strings. <br/> <b>_comment</b> [i:,out] the image comment, extracted from the image file (if any). <br/> <b>_console_buffer_free</b> [out,g:] amount of unused memory in the output console buffer. <br/> <b>_console_buffer_total</b> [out,g:] amount of memory allocated for the output console buffer. <br/> <b>_console_buffer_used</b> [out,g:] amount of used memory in the output console buffer. <br/> <b>_console_key</b> [in,g:] the key bound (an integer variable) to spawn the command line; overrides any other binding. It's set -1 if command line disabled. <br/> <b>_console_lines</b> [out,g:] the number of buffered output console text lines. <br/> <b>_console_offset</b> [in,out,g:] position of the text beginning in the output console, expressed in lines. <br/> <b>_debug_commands</b> [in,g:] debugging option string for printing out . if containing 'a', print out autocmd info; if containing 'c', print out each command; if containing 'k', print out each pressed key in command line mode; if containing 'i', print interpreter internal steps; if containing 'B', clear screen and print background loading files; if containing 'C', print cache activity; if containing 'm', gtk mode menus tooltips will contain also specification strings; if containing 'mm', gtk mode menu building will also be very verbose. <br/> <b>_device_string</b> [out,g:] the current display device string, in the form [fb|sdl|gtk|ca|aa|dumb][=<i>{gfxopts}</i>]. See option --output-device for a description. <br/> <b>_display_as_binary</b> [in,g:] force loading files as pixelmaps (no image decoding is performed); if 1, using one bit per pixel; if 24, using 24 bits per pixel. If empty, load and decode the files as usual. <br/> <b>_display_as_rendered_text</b> [in,g:] if 1, force loading specified files as text files (no image decoding is performed); otherwise load and decode the files as usual. <br/> <b>_display_busy</b> [in,g:] if 1, display a message on the status bar when processing. <br/> <b>_display_console</b> [in,g:] if 1, display the output console. <br/> <b>_display_status</b> [in,g:] if 1, display the status bar. <br/> <b>_display_status_bar</b> [in,g:] if 1, display the status bar. <br/> <b>_display_status_fmt</b> [in,g:] custom info format string, displayed in the lower left corner of the status bar; if unset: full pathname; otherwise a custom format string specified just as _info_fmt_str. <br/> <b>_do_sanity_check</b> [in,experimental,g:] if 1, execute a sanity check on startup. <br/> <b>_downscale_huge_at_load</b> [in,g:] if 1, downscale at load time huge images (that is, ones exceeding by 1.5 times the screen size). <br/> <b>_exif_orientation</b> [out,i:] orientation information in the same format of _orientation, read from the orientation EXIF tags (i:EXIF_Orientation). <br/> <b>_exiftool_comment</b> [out,g:] comment extracted via the exiftool interface; see _use_exiftool. <br/> <b>_external_decoder_program</b> [out,i:] if an image has been decoded via an external program, its name is here. <br/> <b>_fbfont</b> [out,g:] The current console font file string. If the internal hardcoded font has been used, then its value is &quot;fim://&quot;. <br/> <b>_fbfont_as_screen_fraction</b> [in,g:] Scale the rendered text to at least this (integer) fraction of the screen. Disable font autoscaling with -1. (Only enabled if configured with --with-font-magnifying-factor=FACTOR, with FACTOR&lt;1). <br/> <b>_fbfont_magnify_factor</b> [in,g:] For the rendered text use a font magnified by this (integer) factor. Maximal value is &quot;16&quot;. (Only enabled if configured with --with-font-magnifying-factor=FACTOR, with FACTOR&lt;1). <br/> <b>_fbfont_verbosity</b> [in,g:] if &gt; 0, verbose font loading <br/> <b>_file_load_time</b> [out,i:] time taken to load the file and decode the image, in seconds. <br/> <b>_file_loader</b> [in,i:,g:] specify a file loader to use (among the ones listed in the -V switch output); [out] i:_file_loader stores the loader of the current image. <br/> <b>_fileindex</b> [out,g:] the current image numeric index. <br/> <b>_filelistlen</b> [out,g:] current image list length (number of visible images). <br/> <b>_filename</b> [out,i:] the current file name string. <br/> <b>_fim_bpp</b> [out,g:] the bits per pixel count. <br/> <b>_fim_default_config_file_contents</b> [out,g:] the contents of the default (hardcoded) configuration file (executed after the minimal hardcoded config). <br/> <b>_fim_default_grammar_file_contents</b> [out,g:] the contents of the default (hardcoded) grammar file. <br/> <b>_fim_scriptout_file</b> [in,g:] the name of the file to write to when recording sessions. <br/> <b>_fim_version</b> [out,g:] fim version number; may be used for keeping compatibility of fim scripts across evolving versions. <br/> <b>_hide_gtk_menus</b> [out,g:] internal <br/> <b>_hsteps</b> [in,g:] the default steps, in pixels, when panning images horizontally (overrides steps). <br/> <b>_ignorecase</b> [in,g:] if 1, allow for case-insensitive regexp-based match in autocommands (autocmd). <br/> <b>_info_fmt_str</b> [in,g:] custom info format string, displayed in the lower right corner of the status bar; may contain ordinary text and special 'expando' sequences. These are: %p for current scale, in percentage; %w for width; %h for height; %i for image index in list; %k for the value of i:_comment (comment description) variable in square brackets (if non empty); %l for current image list length; %L for flip/mirror/orientation information; %P for page information; %F for file size; %M for screen image memory size; %m for memory used by mipmap; %C for memory used by cache; %T for total memory used (approximation); %R for total max memory used (as detected by getrusage()); %n for the current file path name; %N for the current file path name basename; ; %c for centering information; %v for the fim program/version identifier string; %% for an ordinary %. A sequence like %?VAR?EXP? expands to EXP if i:VAR is set (or, otherwise, if VAR); EXP is copied verbatim except for contained sequences of the form %:VAR:, which expand to the value of variable i:VAR (or, if unset, VAR); this is meant to be used like in e.g. '%?EXIF_DateTimeOriginal?[%:EXIF_DateTimeOriginal:]?', where the EXIF-set variable EXIF_DateTimeOriginal (make sure you have libexif for this) are used only if present. <br/> <b>_inhibit_display</b> [internal,g:] if 1, inhibit display. <br/> <b>_last_cmd_output</b> [out,experimental,g:] the last command output. <br/> <b>_last_file_loader</b> [out,g:] set to the name of the last file loader used. <br/> <b>_last_system_output</b> [out,experimental,g:] the standard output of the last call to the system command. <br/> <b>_lastfileindex</b> [out,g:] the last visited image numeric index (different than _fileindex). Useful for jumping back and forth easily between two images with 'goto _lastfileindex'. <br/> <b>_lastgotodirection</b> [out,g:] the last file goto direction (either string '+1' or string '-1'). <br/> <b>_lastpageindex</b> [out,g:] the last visited file page index. <br/> <b>_load_default_etc_fimrc</b> [in,g:] if 1 at startup, load the system wide initialization file. <br/> <b>_load_fim_history</b> [in,g:] if 1 on startup, load the ~/.fim_history file on startup. <br/> <b>_load_hidden_dirs</b> [in,g:] if not 1, when pushing directories/files, those with name beginning with a dot (.) are skipped. <br/> <b>_loading_in_background</b> [out,g:] 1 if program has been invoked with --background-recursive and still loading in background. <br/> <b>_loop_only_once</b> [internal,g:] if 1 and doing a --slideshow, do it once. <br/> <b>_lwidth</b> [in,g:] if&gt;0, force the output console text width. <br/> <b>_magnify_factor</b> [in,g:] the image scale multiplier used when magnifying images size. <br/> <b>_max_cached_images</b> [in,g:] the maximum number of images after which forcing evictions. Setting this to 0 (no limits) is ok provided _max_cached_memory is set meaningfully. <br/> <b>_max_cached_memory</b> [in,g:] the maximum amount of memory (in KiB) at which images continue being added to the cache. Setting this to 0 (no limit) leads to a crash (there is no protection currently). <br/> <b>_max_iterated_commands</b> [g:] the iteration limit for N in &quot;N[commandname]&quot; iterated command invocations. <br/> <b>_min_cached_images</b> [in,g:] the minimum number of images to keep from eviction; if less than four can lead to inefficiencies: e.g. when jumping between two images, each time an erase and a prefetch of neighboring images would trigger. default value is 4. <br/> <b>_no_default_configuration</b> [in,g:] if 0, a default, hardcoded configuration is loaded at startup, after the minimal hardcoded one. <br/> <b>_no_external_loader_programs</b> [in,g:] if 1, do not attempt using external programs to decode a file of an unknown format. <br/> <b>_no_rc_file</b> [in,g:] if 1, do not load the ~/.fimrc configuration file at startup. <br/> <b>_open_offset</b> [in,optional,g:,i:] offset (specified in bytes) used when opening a file; [out] i:_open_offset is assigned to images opened at a nonzero offset. <br/> <b>_open_offset_retry</b> [in,optional,g:] number of adjacent bytes to probe in opening the file. <br/> <b>_orientation</b> [internal,i:] Orthogonal clockwise rotation (orientation) is controlled by: 'i:_orientation', 'g:_orientation' and applied on a per-image basis. In particular, the values of the three variables are summed up and the sum is interpreted as the image orientation. If the sum is 0, no rotation applies; if it is 1, a single ( 90') rotation applies; if it is 2, a double (180') rotation applies; if it is 3, a triple (270') rotation applies. If the sum is not one of 0,1,2,3, the value of the sum modulo 4 is considered. Therefore, &quot;:i:_orientation=1&quot; and &quot;:i:_orientation=5&quot; are equivalent: they rotate the image one time by 90'. <br/> <b>_pread_cmd</b> [in,g:] a user-specified shell command emitting an image on stdout, in a format readable by the convert utility. If the current filename matches &quot;^[/A-Za-z0-9_.][/A-Za-z0-9_.-]*$&quot;, substitute it to any occurrence of '{}'. <br/> <b>_preferred_rendering_dpi</b> [in,optional,g:] if &gt;0, rendering of pdf, ps, djvu use this value for a default document dpi; if unset, use an internal default value. <br/> <b>_preferred_rendering_width</b> [in,optional,g:] if &gt;0, bit-based (see _display_as_binary) rendering uses this value for a default document width (instead of a default value). <br/> <b>_push_checks</b> [in,experimental,g:] if 1 (default), check with stat() the existence of input files before push'ing them (set this to 0 to speed up loading very long file lists; in these cases a trailing slash (/) must be used to tell fim a pathname is a directory). This only works after initialization (thus, after command line files have been push'ed); use --no-stat-push if you wish to set this to 0 at command line files specification. <br/> <b>_push_pushes_dirs</b> [in,g:] if 1, the push command also accepts and pushes directories (using pushdir). if 2, also push hidden files/directories, that is, ones whose names begin with a dot (.). <br/> <b>_pushdir_re</b> [in] regular expression to match against when pushing files from a directory or an archive. By default this is &quot;.(JPG|PNG|GIF|BMP|TIFF|TIF|JPEG|JFIF|PPM|PGM|PBM|PCX|QOI|AVIF|WEBP)$&quot;. <br/> <b>_pwd</b> [out,g:] the current working directory; variable updated at startup and whenever the working directory changes. <br/> <b>_re_search_opts</b> [in,g:] affects regexp-based searches; if an empty string, defaults apply; if it contains 'i' ('I'), case insensitive (sensitive) searches occur; if it contains 'b', match on basename, if contains 'f' on full pathname; if it contains 'D', match on description. <br/> <b>_reduce_factor</b> [in,g:] the image scale multiplier used when reducing images size. <br/> <b>_retry_loader_probe</b> [in,g:] if set to 1 and a user-specified file loader fails, probe for a different loader. <br/> <b>_rows</b> [in,g:] if &gt;0, set the number of text lines in the console to be displayed . <br/> <b>_save_fim_history</b> [in,g:] if 1 on exit, save the ~/.fim_history file on exit. <br/> <b>_scale_factor_delta</b> [in,g:] value used for incrementing/decrementing the scaling factors. <br/> <b>_scale_factor_multiplier</b> [in,g:] value used for scaling up/down the scaling factors. <br/> <b>_scale_style</b> [in,g:] if non empty, pass it to the scale command; see its documentation for possible values. <br/> <b>_screen_height</b> [out] the screen height. <br/> <b>_screen_width</b> [out,g:] the screen width. <br/> <b>_scroll_skip_page_fraction</b> [int,g:] if &gt;1, fraction of page to skip when scrolling (e.g. 'scrollforward'); if 1, auto chosen; if &lt;1, disabled. <br/> <b>_seek_magic</b> [optional,g:] seek a 'magic' signature in the file after opening it, and try decoding it starting within the range of that signature (use like this: fim -C '_seek_magic=MAGIC_STRING;push filename'). <br/> <b>_slideshow_sleep_time</b> [in,g:] number of seconds of sleep during slideshow mode. <br/> <b>_status_line</b> [in,g:] if 1, display the status bar. <br/> <b>_steps</b> [in,g:] the default steps, in pixels, when panning images. <br/> <b>_stop_slideshow</b> [internal,g:] if it becomes 1 during a slideshow, stop it; gets unset before each 'while'. <br/> <b>_sys_rc_file</b> [in,g:] string with the global configuration file name. <br/> <b>_use_exiftool</b> [in,g:] if &gt;0 and supported, use exiftool to get additional information. If 1, append this information to _comment; if 2, to _exiftool_comment. <br/> <b>_use_mipmaps</b> [in,g:] if &gt;0, use mipmaps to speed up downscaling of images (this has a memory overhead equivalent to one image copy); mipmaps are not cached. If 2, use every fourth source pixel instead of averaging (good for photos, not for graphs). <br/> <b>_verbose_errors</b> [in,g:] if 1, display on stdout internal errors, while parsing commands. <br/> <b>_verbose_keys</b> [in,g:] if 1, display on the console the raw keycode of each key hit interactively. <br/> <b>_verbosity</b> [in,experimental,g:] program verbosity. <br/> <b>_vsteps</b> [in,g:] the default steps, in pixels, when panning images vertically (overrides steps). <br/> <b>_want_autocenter</b> [in,g:] if 1, center the image when displayed. <br/> <b>_want_exif_orientation</b> [in,g:] if 1, reorient images using information from EXIF metadata (and stored in in _exif_orientation, __exif_mirrored, __exif_flipped ). <br/> <b>_want_prefetch</b> [in,g:] if 1, prefetch further files just after displaying the first file; if 2 (and configured with --enable-cxx11) load in the background. <br/> <b>_want_wm_caption_status</b> [in,g:] this works only if supported by the display device. If set to a number that is not 0, show the status (or command) line in the window manager caption; if set to a non-empty string, interpret it just as a file info format string (see _info_fmt_str); if empty, show the program version. <br/> <b>_want_wm_mouse_ctrl</b> [in,g:] if at least 9 chars long, enable mouse click/movement behaviour when in GTK, SDL or libcaca mode; the 9 chars correspond to a 3x3 screen clickable grid and the equivalent command keys; clicking middle or right button toggle on-screen usage info. <br/> <b>angle</b> [in,out,i:] a floating point number specifying the rotation angle, in degrees. <br/> <b>ascale</b> [in,out,i:] the asymmetric scaling of the current image. <br/> <b>desaturated</b> [out,i:] 1, if the image is desaturated. <br/> <b>flipped</b> [out,i:] 1, if the image is flipped. <br/> <b>fresh</b> [in,out,i:,experimental] 1 if the image was loaded, before all autocommands (autocmd) execution. <br/> <b>height</b> [out,i:] the current image original height. <br/> <b>mirrored</b> [out,i:] 1, if the image is mirrored. <br/> <b>negated</b> [out,i:] 1, if the image is negated. <br/> <b>page</b> [out,experimental,g:] the current page. <br/> <b>pages</b> [out,experimental,i:] the current number of pages of an image. <br/> <b>random</b> [out] a pseudorandom number. <br/> <b>scale</b> [in,i:] the scale of the current image. <br/> <b>sheight</b> [out,i:] the current image scaled height. <br/> <b>swidth</b> [out,i:] the current image scaled width. <br/> <b>width</b> [out,i:] the current image original width. <br/>
</p> <h2>DEFAULT ALIASES REFERENCE</h2>
<p>Hardcoded aliases are:</p>
<p> <br/> alias <b>&quot;A&quot;</b> &quot;_autotop=1-_autotop;&quot; <br/> alias <b>&quot;magnify&quot;</b> &quot;scale '+'&quot; # magnify the displayed image by the _magnify_factor variable or <i>{args}</i> <br/> alias <b>&quot;next&quot;</b> &quot;goto '+1'&quot; # go to the next page or file <br/> alias <b>&quot;next_file&quot;</b> &quot;goto '+1f'&quot; # go to the next file in the list <br/> alias <b>&quot;next_page&quot;</b> &quot;goto '+1p'&quot; # go to the next page in the file <br/> alias <b>&quot;prev&quot;</b> &quot;goto '-1'&quot; # go to the previous page or file <br/> alias <b>&quot;prev_file&quot;</b> &quot;goto '-1f'&quot; # go to the previous file in the list <br/> alias <b>&quot;prev_page&quot;</b> &quot;goto '-1p'&quot; # go to the previous page in the file <br/> alias <b>&quot;reduce&quot;</b> &quot;scale '-'&quot; # reduce the displayed image by _reduce_factor or <i>{args}</i> <br/> alias <b>&quot;scale_factor_decrease&quot;</b> &quot;scale '+-'&quot; # subtract _scale_factor_delta to the scale factors _reduce_factor and _magnify_factor <br/> alias <b>&quot;scale_factor_grow&quot;</b> &quot;scale '+*'&quot; # multiply the scale factors _reduce_factor and _magnify_factor by _scale_factor_multiplier <br/> alias <b>&quot;scale_factor_increase&quot;</b> &quot;scale '++'&quot; # add _scale_factor_delta to the scale factors _reduce_factor and _magnify_factor <br/> alias <b>&quot;scale_factor_shrink&quot;</b> &quot;scale '+/'&quot; # divide the scale factors _reduce_factor and _magnify_factor by _scale_factor_multiplier <br/>
</p>
<p> <br/> They can be redefined with <b>alias</b> or deleted with the <b>unalias</b> command. <br/> Further default aliases are usually loaded at startup -- see the CONFIGURATION FILE EXAMPLE section below.</p> <h2>COMMAND LINE USAGE EXAMPLES</h2>
<pre># jump to the third image:
3;
# jump to first image:
^;
# jump to last image:
$;
# magnify the image two times:
*2;
# scale the image to the 30% of the original:
30%;
# scale the image up by 30%:
+30%;
# scale the image down by 30%:
-30%;
# jump to the next image whose filename matches the &quot;.*jpg&quot; regular expression:
/.*jpg;
# execute the &quot;date&quot; system command
!&quot;date&quot;;
</pre> <h2>CONFIGURATION FILE EXAMPLE</h2>
<p>Part of the default configuration comes from the <b>_fim_default_config_file_contents</b> variable, shown here.</p>
<pre>One can skip its loading by using the <b>_no_default_configuration</b> variable.
# $LastChangedDate: 2024-05-15 01:34:42 +0200 (Wed, 15 May 2024) $
# Contents of the default 'fimrc' file, hardcoded in the fim executable.
# Read the documentation (man fimrc) to discover how to change this default hardcoded file and how to make your own.
# Note that usually a ~/.fimrc file is read after these options take effect, so you could reset all of this with ease.
# Lines beginning with a pound (#) are ignored by fim (they are treated as comments).
#
# Internal variables.
# Some of these variables influence fim's behaviour (input variables), some are set by fim (output variables).
# It is wise the input variables are set at the beginning of the file, so the bottom may issue commands correctly affected by them.
if(_cache_control==''){_cache_control='m';}
if(_debug_commands==''){_debug_commands='';}
if(_command_expansion==''){_command_expansion=1;}
if(_display_status==''){_display_status=0;}
if(_max_cached_images==''){_max_cached_images=5;}
if(_min_cached_images==''){_min_cached_images=4;}
if(_max_cached_memory==''){_max_cached_memory=81920;}
if(_max_iterated_commands==''){_max_iterated_commands=100;}
if(_want_prefetch==''){_want_prefetch=1;}
if(_no_external_loader_programs==''){_no_external_loader_programs=0;}
if(_scale_style==''){_scale_style='b';}
if(_save_fim_history==''){_save_fim_history=1;}
if(_load_fim_history==''){_load_fim_history=1;}
if(_verbose_keys==''){_verbose_keys=0;}
if(_display_busy==''){_display_busy=1;}
if(_ignorecase==''){_ignorecase=1;}
if(_re_search_opts==''){_re_search_opts='biD';}
if(_console_offset==''){_console_offset=0;}
if(_console_key==''){_console_key=58;}
if(_display_as_binary==''){_display_as_binary=0;}
if(_push_checks==''){_push_checks=1;}
#if(_want_wm_caption_status==''){_want_wm_caption_status=0;}
if(_want_exif_orientation==''){_want_exif_orientation=1;}
if(ascale==''){ascale=&quot;1.0&quot;;}
if(_use_mipmaps==''){_use_mipmaps=1;}
if(_downscale_huge_at_load==''){_downscale_huge_at_load=1;}
if(_scroll_skip_page_fraction==''){_scroll_skip_page_fraction=0;}
if(_want_wm_mouse_ctrl==''){_want_wm_mouse_ctrl=&quot;'pP+a-=nN&quot;;}
if(_slideshow_sleep_time==''){_slideshow_sleep_time=1;}
#
# External variables (not used internally).
if(allow_round_scroll==''){allow_round_scroll=0;}
if(console_scroll_n==''){console_scroll_n=3;}
#
alias &quot;toggleautoflip&quot; &quot;_autoflip=1-_autoflip&quot; &quot;&quot;;
alias &quot;toggleautonegate&quot; &quot;_autonegate=1-_autonegate&quot; &quot;&quot;;
alias &quot;toggleflip&quot; &quot;i:flipped=1-i:flipped&quot; &quot;toggles flipped property on the current image&quot;;
alias &quot;flip&quot; &quot;toggleflip;redisplay&quot;        &quot;flip the current image along the horizontal axis&quot;;
alias &quot;fliponce&quot; &quot;flip;toggleflip&quot;         &quot;flip, but just for one display&quot;;
alias &quot;toggleautomirror&quot; &quot;_automirror=1-_automirror&quot; &quot;&quot;;
alias &quot;togglemirror&quot; &quot;i:mirrored=1-i:mirrored&quot; &quot;toggles mirrored property on the current image&quot;;
alias &quot;mirror&quot; &quot;togglemirror;redisplay&quot;         &quot;mirror the image along the vertical axis&quot; &quot;&quot;;
alias &quot;mirroronce&quot; &quot;mirror;togglemirror&quot;        &quot;mirror, but just for one display&quot;;
alias 'toggleLimitMarked' '__pre_limit_fileindex=_fileindex;_limit_mode=1-_limit_mode; if(_limit_mode==1){limit &quot;!&quot;;} else { limit; } if(_filelistlen&lt;1){_limit_mode=0;limit;goto __pre_limit_fileindex;} i:fresh=1;redisplay; ' &quot;toggle between limiting file list to the marked files and the full list&quot;;
alias &quot;unlimit&quot; &quot;limit;i:fresh=1;reload;redisplay&quot; &quot;calling limit with no arguments restores the original list&quot;;
#alias 'mark_current_file' '_markedfile=i:_filename';
#alias 'goto_marked_file' 'goto &quot;?&quot;._markedfile';
alias 'mark_current_file' '_markedfile=_fileindex'; # Note: temporary; _markedfile undocumented.
alias 'goto_marked_file'  'goto _markedfile'; # Note: temporary.
# Warning : binding to C-s, C-z and C-c won't make effect, as these
# codes are get caught by the console driver and will have no effect in fim.
# Moreover, C-z will crash fim and C-c will terminate it.
# Some other combinations (e.g.:C-l) may have similar problems in your console.
bind 'f' &quot;flip&quot;;
bind 'F' &quot;fliponce&quot;;
bind 'm' &quot;mirror&quot;;
bind 'M' &quot;mirroronce&quot;;
bind 'q'   &quot;quit&quot;;
bind 'Esc' &quot;quit&quot;;
#bind 'n' &quot;next_file&quot;;
#bind 'n' &quot;next&quot;;
bind 'C-h' &quot;help&quot;;
#bind '?' &quot;help&quot;; # assigned to back-search
#bind '/' &quot;help&quot;; # assigned to forward-search
bind '=' &quot;scale '100%'&quot;;
#bind 'p' &quot;prev_file&quot;;
#alias 'list_remove_and_reload' &quot;list 'remove';reload&quot;; # once menus commands can support ;, remove this
bind 'Del' &quot;list 'remove';reload&quot;; # no quit on last file
#bind 'Del' &quot;list_remove_and_reload&quot;; # no quit on last file
#bind 'Del' &quot;if(_filelistlen&lt;2)quit;list 'remove';reload;&quot;; # quit if no files left
#bind 's' &quot;list 'sort'&quot;;
bind ' ' &quot;scroll 'forward'&quot;;
bind 'S' &quot;toggleDisplayStatus&quot;;
bind 'I' &quot;toggleautonegate&quot;;
bind 'i' &quot;color 'negate';redisplay&quot;;
bind 'g' &quot;color 'desaturate';redisplay&quot;;
bind '[' 'font_reduce;redisplay';
bind ']' 'font_magnify;redisplay';
bind '|' 'toggle_font_auto_scale;redisplay';
bind '{' 'font &quot;prev&quot;;redisplay';                                                                                                         
bind '}' 'font &quot;next&quot;;redisplay';                                                                                                         
bind 'G' &quot;toggleDesaturate&quot;;
bind 'r' &quot;rotate90&quot;;
bind 'R' &quot;rotate270&quot;;
bind '+' &quot;magnify&quot;;
bind 'a' &quot;scale 'a'&quot;;
bind 'H' &quot;scale 'H'&quot;;
bind 'Tab'  &quot;toggleVerbosity&quot;;
bind 'Menu' &quot;toggleVerbosity&quot;;
bind 'v' &quot;toggleDisplayStatus&quot;;
bind 'A' &quot;A&quot;;
#bind 'C-m' &quot;list 'mark'&quot;;
bind 'C-m' &quot;mark_current_file&quot;;
bind 'C-j' &quot;goto_marked_file&quot;;
bind 'u'   &quot;list 'unmark'&quot;;
bind 'Enter' &quot;list 'mark';goto _lastgotodirection&quot;;
bind '-' &quot;reduce&quot;;
bind &quot;Up&quot; &quot;pan_up&quot;;
bind 'k' &quot;pan_up&quot;;
bind &quot;Right&quot; &quot;pan_right&quot;;
bind 'l' &quot;pan_right&quot;;
bind &quot;Down&quot; &quot;pan_down&quot;;
bind 'j' &quot;pan_down&quot;;
bind &quot;Left&quot; &quot;pan_left&quot;;
bind 'h' &quot;pan_left&quot;;
bind 't' &quot;align 'top'&quot;;
bind 'C-g' &quot;system 'fbgrab' 'fim_'._device_string.'.png'&quot;; # grab a screenshot
#bind 'C-r' &quot;recording 'start'&quot;;
bind 'C-r' &quot;reload ''&quot;;
bind 'Q' &quot;recording 'stop'&quot;;
bind 'D' &quot;recording 'dump'&quot;;
bind 'E' &quot;recording 'execute'&quot;;
bind 'C-e' &quot;recording 'execute'&quot;;
bind 'C-x' &quot;recording 'execute'&quot;;
bind '.' &quot;recording 'repeat_last'&quot;;
bind '`' &quot;toggleLimitMarked&quot;;
alias &quot;toggleVerbosity&quot; &quot;_display_console=1-_display_console;i:fresh=1;redisplay&quot; &quot;&quot;;
alias &quot;toggleKeyVerbosity&quot; &quot;_verbose_keys=1-_verbose_keys;redisplay&quot; &quot;&quot;;
alias &quot;toggleDesaturate&quot; &quot;_autodesaturate=1-_autodesaturate;redisplay&quot; &quot;&quot;;
alias &quot;idempotent_cmd&quot; &quot;goto ''&quot;;
#
# Autocommands examples:
#autocmd &quot;PostInteractiveCommand&quot; &quot;fim.png&quot; &quot;echo '\nmatched an interactive command on fim.png\n'&quot;;
#autocmd &quot;PostDisplay&quot; &quot;.*png&quot; &quot;echo 'this is a png file'&quot;;
#autocmd &quot;PostDisplay&quot; &quot;.*jpg&quot; &quot;echo 'this is a jpg file'&quot;;
#autocmd &quot;PostDisplay&quot; &quot;&quot; &quot;echo '\nthis is a file\n'&quot;;
#autocmd &quot;PostGoto&quot;   &quot;&quot; &quot;set_interactive_mode&quot;;
autocmd &quot;PostGoto&quot;      &quot;&quot; &quot;reload&quot;;
autocmd &quot;PostWindow&quot; &quot;&quot;   &quot;i:fresh=1;redisplay;&quot;;
autocmd &quot;PreRedisplay&quot;  &quot;&quot; &quot;i:_will_display=1&quot;;
autocmd &quot;PreRedisplay&quot;  &quot;&quot; &quot;if(_scale_style!='' &amp;&amp; i:fresh){i:fresh=0;scale _scale_style ;i:fresh=0;}&quot;;
autocmd &quot;PostRedisplay&quot; &quot;&quot;   &quot;i:_will_display=0&quot;;
# Display device specific config
alias &quot;aalib_fix_do&quot; &quot;{if(aascale==''){ascale='2.0';}else{ascale=aascale;} i:fresh=1;display;if(_TERM=~'screen'){echo 'Detected screen+aalib: key bindings may not work as intended.'}}&quot; &quot;See aalib_fix.&quot;;
alias &quot;aalib_fix&quot; &quot;if(_device_string=~'^aa'){aalib_fix_do;scale 'a';}&quot; &quot;When using the aalib (ASCII art) library we face a problem: glyph proportions are seldom square (as pixels are), and are tricky to detect; for this reason, we need to reshape the image with respect to the font ratio, but we have to make a guess in the scaling factor to compensate. If at runtime a better value is known for the terminal font height/with ratio, it may be fed in the 'aascale' variable for an accurate scaling.&quot;;
alias &quot;cacalib_fix_do&quot; &quot;{if(cacascale==''){ascale='1.18';}else{scale=cacascale;} i:fresh=1;display;if(_TERM=~'screen'){echo 'Detected screen+cacalib: key bindings may not work as intended.'}}&quot; &quot;See cacalib_fix.&quot;;
alias &quot;cacalib_fix&quot; &quot;getenv 'DISPLAY';if(_device_string=~'^ca' &amp;&amp; ENV_DISPLAY==''){cacalib_fix_do;scale 'a';}&quot; &quot;When using the libcaca (Coloured ASCII art) library we face a problem: glyph proportions are seldom square (as pixels are), and are tricky to detect; for this reason, we need to reshape the image with respect to the font ratio, but we have to make a guess in the scaling factor to compensate. If at runtime a better value is known for the terminal font height/with ratio, it may be fed in the 'cacascale' variable for an accurate scaling.&quot;;
autocmd &quot;PostReload&quot;  &quot;&quot; &quot;aalib_fix&quot;;
autocmd &quot;PostLoad&quot;    &quot;&quot; &quot;aalib_fix&quot;;
autocmd &quot;PostReload&quot;  &quot;&quot; &quot;cacalib_fix&quot;;
autocmd &quot;PostLoad&quot;    &quot;&quot; &quot;cacalib_fix&quot;;
alias &quot;refresh&quot; &quot;desc 'reload';redisplay;&quot; &quot;reloads and displays image description&quot;;
bind &quot;F5&quot; &quot;refresh&quot;;
alias &quot;toggle_fullscreen&quot; &quot;if( (_device_string=~'^sdl' || _device_string=~'^gtk' ) &amp;&amp; !_fullscreen){_old_sw=_screen_width;_old_sh=_screen_height;display 'reinit' 'mW0:0';_fullscreen=1;}else if( (_device_string=~'^sdl' || _device_string=~'^gtk' ) &amp;&amp; _old_sw*_old_sh*_fullscreen){display 'reinit' 'rwm'._old_sw.':'._old_sh;_fullscreen=0;}_gtk_fullscreen=_fullscreen;&quot; &quot;Toggles full screen. Will show mouse cursor in full screen.&quot;;
alias &quot;_gtk_check_for_toggle_fullscreen&quot; &quot;if( _device_string=~'^gtk' &amp;&amp; _gtk_fullscreen != _fullscreen){toggle_fullscreen;}&quot;;
alias &quot;_gtk_check_for_toggle_gtk_menus&quot; &quot;if(_device_string=~'^gtk'){if(_hide_gtk_menus){display 'reinit' 'b';}else{display 'reinit' 'B';}}&quot;;
bind &quot;F11&quot; &quot;toggle_fullscreen&quot;;
autocmd &quot;PostReload&quot;  &quot;&quot; &quot;i:fresh=1&quot; ;
autocmd &quot;PostScale&quot;   &quot;&quot; &quot;if(0==i:_will_display){i:fresh=1;display;}&quot; ;
autocmd &quot;PostPan&quot;     &quot;&quot; &quot;{i:fresh=1;display;}&quot; ;
#autocmd &quot;PostReload&quot;   &quot;pdf|ps|djvu|dvi&quot; &quot;scale 'w';align 'top'&quot;;
autocmd &quot;PostReload&quot;   &quot;&quot; &quot;if(i:fresh){redisplay;}&quot;;
autocmd &quot;PostInteractiveCommand&quot;   &quot;&quot; &quot;if(i:fresh){display;i:fresh=0;}&quot;;
autocmd &quot;PostInteractiveCommand&quot;   &quot;&quot; &quot;if(_want_prefetch&gt;0){prefetch;}&quot;;
autocmd &quot;PostInteractiveCommand&quot;   &quot;&quot; &quot;if(_display_console==0 &amp;&amp; i:fresh){redisplay;i:fresh=0;}&quot;;
autocmd &quot;PostInteractiveCommand&quot;   &quot;&quot; &quot;idempotent_cmd&quot;; # Bug workaround: without it console scroll is broken.
autocmd &quot;PostInteractiveCommand&quot;   &quot;&quot; &quot;_gtk_check_for_toggle_gtk_menus;_gtk_check_for_toggle_fullscreen&quot;;
#alias &quot;next10&quot; &quot;i=0;while(i&lt;10){i=i+1;next;display;sleep '1';}&quot; &quot;goes forward 10 images&quot;;
#alias &quot;prev10&quot; &quot;i=0;while(i&lt;10){i=i+1;prev;display;sleep '1';}&quot; &quot;goes backward 10 images&quot;;
bind 'N' &quot;goto '+1p' '+museum|series|city|category|artist+' '+/S' '+10';&quot; &quot;goto by jump or category or directory or just ahead&quot;;
bind 'P' &quot;goto '-1p' '-museum|series|city|category|artist+' '-/S' '-10';&quot; &quot;goto by jump or category or directory or just back &quot;;
bind 'C-n' &quot;goto '+//'&quot;;
bind 'C-p' &quot;goto '-//'&quot;;
bind 'C-b' &quot;goto '-//'&quot;; # Warning: many configurations cannot detect C-b.
bind 'W' &quot;display 'resize'&quot; &quot;if supported, resizes the window to match the current image pixels size&quot;;
#bind 'C-w' &quot;scale '100%';display 'resize'&quot; &quot;if supported, scales the image to 100% and resizes the window to match its size (if fits)&quot;;
bind 'C-w' &quot;if(_scale_style!='w'){_scale_style='w';scale 'w';}else{_scale_style='';scale '100%';}&quot; &quot;scale to width&quot;;
alias &quot;endless_slideshow&quot; &quot;while(1){display;sleep _slideshow_sleep_time;next;}&quot; &quot;performs an automated slideshow, endlessly&quot;;
alias &quot;bookview&quot;          &quot;while(1){display;sleep '2';scroll 'down';}&quot; &quot;&quot;;
alias &quot;comicview&quot;         &quot;while(1){display;sleep '2';scroll 'down';}&quot; &quot;&quot;;
alias &quot;read&quot;              &quot;while(1){display;sleep '2';scroll 'forward';}&quot; &quot;&quot;;
alias &quot;slowread&quot;          &quot;while(_fileindex&lt;=_filelistlen-1){display;sleep '2';scroll 'forward';}&quot; &quot;loop once slowly&quot;;
alias &quot;fastread&quot;          &quot;while(_fileindex&lt;=_filelistlen-1){display;sleep '0.1';scroll 'forward';}&quot; &quot;proceeds like in a book but very fast, once&quot;;
alias &quot;pornview&quot;          &quot;echo 'press any key repeatedly to terminate' ;endless_slideshow&quot; &quot;enters an endless slideshow (alias name from an actual image viewer)&quot;;
autocmd &quot;PreExecutionCycle&quot; &quot;/fbps-&quot; &quot;_display_busy=0;_display_status=0&quot; ;
autocmd &quot;PreExecutionCycle&quot; &quot;&quot; &quot;i:fresh=1;reload&quot;;
autocmd &quot;PreExecutionCycle&quot; &quot;/fbps-.*ps001.png&quot; &quot;i:fresh=1;redisplay&quot;;
## Example in imposing a file loader to an extension:
#autocmd &quot;PreReload&quot;    &quot;.*mtx.gz&quot; &quot;_file_loader='MatrixMarket'&quot;;
#autocmd &quot;PostReload&quot;   &quot;.*mtx.gz&quot; &quot;_file_loader=''&quot;;
bind '*' &quot;_display_console=0;toggleVerbosity;echo i:*&quot;;
bind 'w' &quot;scale 'w'&quot;;
bind '&lt;' &quot;rotate10_ccw;display&quot;;
bind '&gt;' &quot;rotate10;display&quot;;
bind '_' &quot;_scale_style='';scale '100%'&quot;;
bind ',' &quot;_display_console=1;echo _last_system_output&quot;;
bind 'C-a' &quot;if(_scale_style!='a'){_scale_style='a';scale 'a';}else{_scale_style='';scale '100%';}&quot; &quot;scale to height&quot;;
#
alias &quot;pan_nw&quot; &quot;pan 'nw'&quot; &quot;pans the image to the upper left&quot;;
alias &quot;pan_ne&quot; &quot;pan 'ne'&quot; &quot;pans the image to the upper right&quot;;
alias &quot;pan_se&quot; &quot;pan 'se'&quot; &quot;pans the image to the lower left&quot;;
alias &quot;pan_sw&quot; &quot;pan 'sw'&quot; &quot;pans the image to the lower right&quot;;
alias &quot;pan_down&quot; &quot;if(_display_console==0){pan 'down';}else{scd;}&quot; &quot;pans the image down / scrolls console down&quot;;
alias &quot;pan_up&quot;   &quot;if(_display_console==0){pan 'up'  ;}else{scu;}&quot;   &quot;pans the image up / scrolls console up&quot;;
alias &quot;pan_left&quot; &quot;pan 'left'&quot; &quot;pans the image left&quot;;
alias &quot;pan_right&quot; &quot;pan 'right'&quot; &quot;pans the image right&quot;;
alias &quot;diagonal_nw&quot; &quot;pan_nw&quot; &quot;pans the image to the upper left&quot;;
alias &quot;diagonal_ne&quot; &quot;pan_ne&quot; &quot;pans the image to the upper right&quot;;
alias &quot;diagonal_se&quot; &quot;pan_se&quot; &quot;pans the image to the lower left&quot;;
alias &quot;diagonal_sw&quot; &quot;pan_sw&quot; &quot;pans the image to the lower right&quot;;
bind 'd' &quot;diagonal_nw&quot;;
bind 'D' &quot;diagonal_se&quot;;
bind 'x' &quot;diagonal_ne&quot;;
bind 'X' &quot;diagonal_sw&quot;;
alias &quot;toggleDisplayStatus&quot; &quot;_display_status=1-_display_status;redisplay&quot; &quot;&quot;;
alias &quot;toggleDisplayBusy&quot;   &quot;_display_busy=1-_display_busy&quot; &quot;&quot;;
alias &quot;sort&quot; &quot;list 'sort'&quot;  &quot;sorts the files list ordered&quot;;
bind 'o' &quot;sort&quot;;
bind 'b' &quot;prev&quot;;
bind 'B' &quot;toggleDisplayBusy&quot;;
alias &quot;random_slideshow&quot; &quot;while(1){display;sleep _slideshow_sleep_time; eval 'r=random';goto r;}&quot; &quot;performs a shuffled slideshow, endlessly&quot;;
alias &quot;rotate90_ccw&quot; &quot;i:_orientation=i:_orientation+3;i:fresh=1;redisplay&quot; &quot;rotate 90 degrees counter clockwise&quot;;
alias &quot;rotate90_cw&quot;  &quot;i:_orientation=i:_orientation+1;i:fresh=1;redisplay&quot; &quot;rotate 90 degrees clockwise&quot;;
alias &quot;rotate180&quot;  &quot;i:_orientation=i:_orientation+2;i:fresh=1;redisplay&quot; &quot;rotate 180 degrees&quot;;
alias &quot;rotate90&quot; &quot;rotate90_cw;display&quot; &quot;rotate 90 degrees clockwise&quot;;
alias &quot;rotate270&quot; &quot;rotate90_ccw;display&quot; &quot;rotate 90 degrees counter clockwise&quot;;
alias &quot;rotate10&quot;     &quot;rotate  '10';display&quot; &quot;rotate 10 degrees counter clockwise&quot;;
alias &quot;rotate10_ccw&quot; &quot;rotate -10  ;display&quot; &quot;rotate 10 degrees clockwise&quot;;
bind 'K' 'if(_display_console==0){echo i:_filename.&quot;: &quot;.i:_comment;toggleVerbosity}else{toggleVerbosity;}';
bind 'C-k' 'crop' # still experimental
alias 'cache' 'echo _cache_status' &quot;displays cached images status&quot;;
bind 'c' 'align &quot;center&quot;';
alias 'widen'  'i:ascale=i:ascale*&quot;1.1&quot;;*1.0' &quot;widen the current image&quot;;
alias 'narrow' 'i:ascale=i:ascale/&quot;1.1&quot;;*1.0' &quot;narrow the current image&quot;;
bind  'y' &quot;widen&quot; &quot;widen horizontally the image&quot;;
bind  'Y' &quot;narrow&quot; &quot;shrink horizontally the image&quot;;
alias 'console_scroll_up' 'if(_console_offset&lt;_console_lines+console_scroll_n-_rows){_console_offset=_console_offset+console_scroll_n;}' &quot;scrolls up the virtual console&quot;;
alias 'console_scroll_down' 'if(allow_round_scroll || (_console_offset&gt;=console_scroll_n)){_console_offset=_console_offset-console_scroll_n;}' &quot;scrolls down the virtual console&quot;;
alias 'console_scroll_reset' '{_console_offset=0;}';
alias 'scu'    'console_scroll_up'   &quot;&quot;;
alias 'scd'    'console_scroll_down' &quot;&quot;;
alias 'scz'    'console_scroll_reset' &quot;&quot;;
alias 'center' 'align &quot;center&quot;';
alias 'left'   'align &quot;left&quot;';
alias 'right'  'align &quot;right&quot;';
alias 'top'    'align &quot;top&quot;';
alias 'bottom' 'align &quot;bottom&quot;';
alias &quot;font_magnify_auto&quot; &quot;if(_fbfont_as_screen_fraction&gt;1){_fbfont_as_screen_fraction=_fbfont_as_screen_fraction-1;}else{_fbfont_as_screen_fraction=_screen_width/100+_screen_height/100;}&quot; &quot;&quot;;
alias &quot;font_magnify_manual&quot;      &quot;_fbfont_magnify_factor=_fbfont_magnify_factor+1&quot; &quot;&quot;;
alias &quot;font_reduce_auto&quot;  &quot;if(_fbfont_as_screen_fraction&gt;1){_fbfont_as_screen_fraction=_fbfont_as_screen_fraction+1;}&quot; &quot;&quot;;
alias &quot;font_reduce_manual&quot;       &quot;_fbfont_magnify_factor=_fbfont_magnify_factor-1&quot; &quot;&quot;;
alias &quot;toggle_font_auto_scale&quot; &quot;if(_fbfont_as_screen_fraction&lt;0){_fbfont_as_screen_fraction=0;echo 'Auto font scaling on.';}else{_fbfont_as_screen_fraction=-1;echo 'Auto font scaling off.';}&quot; &quot;toggles between manual and auto font scaling control&quot;;
alias 'next_file_same_search'      &quot;goto '+//';&quot; &quot;go to next file with same search criteria&quot;;
alias 'next_file_dir_same'      &quot;goto '+/s';&quot; &quot;go to next file in same dir&quot;;
alias 'next_file_dir_other'     &quot;goto '+/S';&quot; &quot;go to next file in other dir&quot;;
alias 'next_file_dir_up'        &quot;goto '+/u';&quot; &quot;go to next file up the dir hierarchy&quot;;
alias 'next_file_dir_down'      &quot;goto '+/d';&quot; &quot;go to next file down the dir hierarchy&quot;;
alias 'next_file_same_basename' &quot;goto '+/b';&quot; &quot;go to next file with same basename&quot;;
alias 'prev_file_dir_same'      &quot;goto '-/s';&quot; &quot;go to prev file in same dir&quot;;
alias 'prev_file_dir_other'     &quot;goto '-/S';&quot; &quot;go to prev file in other dir&quot;;
alias 'prev_file_dir_up'        &quot;goto '-/u';&quot; &quot;go to prev file up the dir hierarchy&quot;;
alias 'prev_file_dir_down'      &quot;goto '-/d';&quot; &quot;go to prev file down the dir hierarchy&quot;;
alias 'prev_file_same_basename' &quot;goto '-/b';&quot; &quot;go to prev file with same basename&quot;;
#alias &quot;font_magnify&quot; &quot;if(_fbfont_as_screen_fraction&lt;0) {font_magnify_manual;}else{font_magnify_auto;}&quot; &quot;increase font size (either relative or absolute)&quot;;
#alias &quot;font_reduce&quot;  &quot;if(_fbfont_as_screen_fraction&lt;0) {font_reduce_manual;} else{font_reduce_auto;}&quot;  &quot;increase font size (either relative or absolute)&quot;;
alias &quot;font_magnify&quot; &quot;_fbfont_as_screen_fraction=-1;font_magnify_manual&quot; &quot;increase absolute font size and set manual font control&quot;;
alias &quot;font_reduce&quot;  &quot;_fbfont_as_screen_fraction=-1;font_reduce_manual&quot;  &quot;decrease absolute font size and set manual font control&quot;;
bind &quot;PageUp&quot; &quot;if(_display_console==0){prev;}else{scu;}&quot;;
bind &quot;PageDown&quot; &quot;if(_display_console==0){next;}else{scd;}&quot;;
bind &quot;Home&quot; &quot;0;&quot;;
bind &quot;End&quot; &quot;$;&quot;;
bind &quot;^&quot; &quot;0;&quot;;
bind &quot;$&quot; &quot;$;&quot;;
#bind &quot;Backspace&quot; &quot;prev&quot;; # console code for C-h and Backspace is the same :-)
bind &quot;'&quot; &quot;goto _lastfileindex.'f'.(_lastpageindex+1).'p'&quot;;
bind '&quot;' &quot;scale 'shadow';i:fresh=1;redisplay;&quot;; 
bind '(' &quot;goto '^p'&quot;;
bind ')' &quot;goto '$p'&quot;;
bind 'Z' &quot;sleep 1&quot;;
_display_status=1; # lower status line
_want_wm_caption_status=&quot;fim:%N@%p%%%L[%i/%l]&quot;;
_caption_over_image_fmt=&quot;%?_comment?%:_comment:?&quot;;
_info_fmt_str=&quot;%p%% %wx%h%L %i/%l%P %F %T %c&quot;; # lower right line part
#_display_status_fmt=&quot;%N:%k&quot;; #
_display_status_fmt=&quot;%N%?EXIF_DateTimeOriginal?[%:EXIF_DateTimeOriginal:]?%?EXIF_ExposureTime?[%:EXIF_ExposureTime:]?%?EXIF_FNumber?[%:EXIF_FNumber:]?%?EXIF_ApertureValue?[%:EXIF_ApertureValue:]?%?EXIF_ISOSpeedRatings?[ISO%:EXIF_ISOSpeedRatings:]?%?_markedfile?[mark on %:_markedfile:]?:%k&quot;; # lower left line part
# funny aliases:
alias &quot;webcam&quot; &quot;pread 'vgrabbj -d /dev/video0';$&quot; &quot;say cheese&quot;;
alias 'espeak' 'system \'espeak\' i:_filename.&quot; &quot;.i:_comment' 'say something';
#_fbfont_as_screen_fraction=-1; # disable auto font scaling
if( _device_string=~'^gtk[^e]*$' ) {
	alias &quot;man_fim&quot;   &quot;system 'man' 'fim';  _display_console=0;toggleVerbosity;&quot;;
	alias &quot;man_fimrc&quot; &quot;system 'man' 'fimrc';_display_console=0;toggleVerbosity;&quot;;
	alias '_rebuild_menus' 'display &quot;reinit&quot; &quot;f&quot;;';
	alias '_rebuild_quieter_menus' '_debug_commands=_debug_commands-&quot;m&quot;;display &quot;reinit&quot; &quot;fV&quot;;'; # remove &quot;m&quot; occurrences from _debug_commands and rebuild
	alias '_rebuild_verboser_menus' '_debug_commands=_debug_commands.&quot;m&quot;;_rebuild_menus;';
	alias '_rebuild_verbosest_menus' '_debug_commands=_debug_commands.&quot;mm&quot;;_rebuild_menus;';
	alias 'toggle_gtk_menus' 'if(!_hide_gtk_menus){_hide_gtk_menus=1;}else{_hide_gtk_menus=0;}';
	autocmd &quot;PreInteractiveCommand&quot;  &quot;&quot; &quot;if(__internal_state_changed){_rebuild_menus;__internal_state_changed=0;}&quot;;
	autocmd &quot;PostInteractiveCommand&quot; &quot;&quot; &quot;if(__internal_state_changed){_rebuild_menus;__internal_state_changed=0;}&quot;;
	autocmd &quot;PreExecutionCycle&quot;      &quot;&quot; &quot;if(__internal_state_changed){_rebuild_menus;__internal_state_changed=0;}&quot;;
	display &quot;menuadd&quot; 
		&quot;_File/&quot;
		&quot;_File/_Open file  open  C-o&quot;
		&quot;_File/Open _directory  open_dir  &quot;
		&quot;_File/_Next file or page  next  &quot;
		&quot;_File/_Next file  next_file  &quot;
		&quot;_File/_Next in other directory  next_file_dir_other&quot;
		&quot;_File/_Next in this directory  next_file_dir_same&quot;
#		&quot;_File/_Next as last search  goto +  &quot; # Note that slashes are not supported currently.
		&quot;_File/_Next as last search  next_file_same_search  &quot;
		&quot;_File/_Go back to last file  goto _lastfileindex  &quot;
		&quot;_File/_Previous in list  prev  p&quot;
#		&quot;_File/Remove from list  list 'pop'&quot;
#		&quot;_File/Remove from list  list_remove_and_reload  &quot;
		&quot;_File/Remove from list  list 'remove';reload  &quot;
		&quot;_File/Mark  list 'mark'&quot;
		&quot;_File/Unmark  list 'unmark'&quot;
		&quot;_File/_Quit  quit  q&quot;
		&quot;_List/Show  list&quot;
		&quot;_List/_Limit  FimMenuLimit/&quot;
		&quot;_List/Limit to.../files sized as current one  limit '~z'&quot; # 
		&quot;_List/Limit to.../files dated as current one  limit '~d'&quot;
		&quot;_List/Limit to.../files with duplicate basename  limit '~='&quot;
		&quot;_List/_Unlimit list (reset)  unlimit  u&quot;
		&quot;_List/Reverse  list 'reverse'  &quot;
		&quot;_List/Sort by name  list 'sort'  &quot;
		&quot;_List/Sort by size  list 'sort_fsize'  &quot;
		&quot;_List/Sort by time  list 'sort_mtime'  &quot;
		&quot;_List/Shuffle randomly  list 'random_shuffle'  &quot;
		&quot;_List/Mark all  list 'markall'  &quot;
		&quot;_List/Slideshow/Random  random_slideshow  &quot;
		&quot;_List/Slideshow/Endless  endless_slideshow  &quot;
		&quot;_List/Slideshow/Slideshow time: 0 s  _slideshow_sleep_time=0    0.5 s  _slideshow_sleep_time=0.5    1 s  _slideshow_sleep_time=1    2 s  _slideshow_sleep_time=2    3 s  _slideshow_sleep_time=3    &quot;
		&quot;_List/Slideshow/Stop  _stop_slideshow=1  &quot;
		&quot;_List/Slideshow/Slow read  slowread  &quot;
		&quot;_List/Slideshow/Fast read  fastread  &quot;
		&quot;_View/  Automirror  toggle||_automirror||1||0  &quot; # '  ' as external separator, || as internal separator
		&quot;_View/||Autoflip||toggle.._autoflip..1..0||&quot; # || as external separator, .. as internal separator
#		&quot;_View/Scale: _auto  _scale_style=a  a  Scale: by _hand (manual)  _scale_style=m  m  Scale: by _width  _scale_style=w  w  Scale: by _height  _scale_style=h  h&quot;
		&quot;_View/**Scale: 1x**_scale_style= ** **Scale: _auto**_scale_style=a**a**Scale: _auto (till 100%)**_scale_style=b**b**Scale: by _hand (manual)**_scale_style=m**m**Scale: by window _width**_scale_style=w**w**Scale: by window _height**_scale_style=h**h&quot;
		&quot;_View/Orientation: normal  _orientation=0    Orientation: 90'right  _orientation=1    Orientation: upside down  _orientation=2    Orientation: 90' left  _orientation=3  &quot;
		&quot;_View/Desaturate  toggle___autodesaturate__1__0  &quot;
		&quot;_View/Autonegate  toggle___autonegate__1__0  &quot;
		&quot;_View/Vertical scroll/** Default steps: auto**_vsteps=****10%**_vsteps=10%****20%**_vsteps=20%****50%**_vsteps=50%****100%**_vsteps=100%**&quot;
		&quot;_View/Vertical scroll/** Skip page fraction if smaller than ...auto**_scroll_skip_page_fraction=****disabled**_scroll_skip_page_fraction=-1****1/8**_scroll_skip_page_fraction=8****1/16**_scroll_skip_page_fraction=16**&quot;
		&quot;_View/Refresh description &amp; co  refresh  &quot;
		&quot;_View/||Apply EXIF Orientation||toggle.._want_exif_orientation..1..0||&quot;
		&quot;_Image/_Mirror  toggle__i:mirrored__1__0  m&quot;
		&quot;_Image/_Flip  toggle&amp;&amp;i:flipped&amp;&amp;1&amp;&amp;0  f&quot; # &amp;&amp; as internal separator
#		&quot;_Image Extras/_Let's Flip again  toggle&amp;&amp;i:flipped&amp;&amp;1&amp;&amp;0  f&quot; # &amp;&amp; as internal separator 
		&quot;_Image/Orientation: normal  i:_orientation=0    Orientation: 90'right  i:_orientation=1    Orientation: upside down  i:_orientation=2    Orientation: 90' left  i:_orientation=3  &quot;
		&quot;_Image/EXIF Orientation: normal  i:_exif_orientation=0    EXIF Orientation: 90'right  i:_exif_orientation=1    EXIF Orientation: upside down  i:_exif_orientation=2    EXIF Orientation: 90' left  i:_exif_orientation=3  &quot; # previously __exif_orientation but renamed for the double-symbol-separator convention
		&quot;_Window/_Fullscreen  toggle**_gtk_fullscreen**1**0  F11&quot;
		&quot;_Window/Hide the menu bar (press mouse button to restore)  toggle_gtk_menus&quot;
#		&quot;_Window/Hide menu bar (press mouse button to restore)  toggle||_hide_gtk_menus||0||1&quot; # not yet ready to replace toggle_gtk_menus
		&quot;_Window/Resize window to image size  display 'resize'&quot;
		&quot;_Window/Text size reduce  font_reduce&quot;
		&quot;_Window/Text size magnify  font_magnify&quot;
		&quot;_Window/Text font: next  font 'next'&quot;
		&quot;_Window/Text font: prev  font 'prev'&quot;
		&quot;_Window/Show status line  toggle||_display_status||1||0  &quot;
		&quot;_Window/Caption over image: None  _caption_over_image=0    Caption over image: No background  _caption_over_image=1    Caption over image: Black background  _caption_over_image=2    Caption over image: Above image, no overlap  _caption_over_image=3  &quot;
		&quot;_Window/Window caption: minimal  _want_wm_caption_status=FIM    Window caption: reasonable  _want_wm_caption_status=fim:[%i/%l]    Window caption: rich  _want_wm_caption_status=fim:%N@%p%%%L[%i/%l]%?EXIF_DateTimeOriginal?[%:EXIF_DateTimeOriginal:]?  &quot;
		&quot;_Window/Mouse click help grid: default  _want_wm_mouse_ctrl='pP+a-=nN    Mouse click help grid: simplified  _want_wm_mouse_ctrl=ppp+a-nnn  &quot;
		&quot;_Advanced/Show output console (then hide with Tab)  toggleVerbosity  v&quot;
		&quot;_Advanced/Verbose keys  toggle___verbose_keys__1__0  &quot;
		&quot;_Advanced/Low execution verbosity  _debug_commands=0    Intermediate execution verbosity  _debug_commands=ackCm    High execution verbosity  _debug_commands=ackCmmi  &quot;
		&quot;_Advanced/Rebuild menus with no verbosity  _rebuild_quieter_menus&quot;
		&quot;_Advanced/Rebuild menus with tooltips  _rebuild_verboser_menus&quot;
		&quot;_Advanced/Rebuild menus very verbosely  _rebuild_verbosest_menus&quot;
		&quot;_Advanced/Verbose menu  toggle||_display_busy||1||0&quot;
		&quot;_Advanced/Downscale huge images on load  toggle||_downscale_huge_at_load||1||0&quot;
		&quot;_Advanced/Background prefetch  _want_prefetch=2    Foreground prefetch  _want_prefetch=1    No prefetch  _want_prefetch=0    &quot;
		&quot;_Custom actions/_Mark current file  mark_current_file&quot;
		&quot;_Custom actions/_Go to marked file  goto_marked_file&quot;
		&quot;_Custom actions/Webcam shot (needs vgrabbj)  webcam&quot;
		&quot;_Custom actions/Say something (needs espeak)  espeak&quot;
		&quot;_Custom actions/Max cached memory: 256MiB  _max_cached_memory=262144    unlimited  _max_cached_memory=0    very little  _max_cached_memory=1    80MiB  _max_cached_memory=81920  &quot;
		&quot;_Custom actions/Max cached images: unlimited  _max_cached_images=0    5  _max_cached_images=5    10  _max_cached_images=10    100  _max_cached_images=100  &quot;
		&quot;_All actions/_Commands  FimMenuCommands/&quot;
		&quot;_All actions/_Aliases  FimMenuAliases/&quot;
		&quot;_All actions/_Key Bindings  FimMenuKeyBindings/&quot;
		&quot;_All actions/_Variables  FimMenuVariables/&quot;
		&quot;_Help/_Commands  FimMenuCommandsHelp/&quot;
		&quot;_Help/_Aliases  FimMenuAliasesHelp/&quot;
		&quot;_Help/_Key Bindings  FimMenuKeyBindingsHelp/&quot;
		&quot;_Help/_Variables  FimMenuVariablesHelp/&quot;
		&quot;_Help/_man FIM  man_fim&quot;
		&quot;_Help/_man fimrc  man_fimrc&quot;;
		#&quot;_Custom actions/scaling: _auto  _scale_style=a  a  scaling: _auto to original  _scale_style=b  b  scaling: manual  _scale_style=m  m  scaling: by _width  _scale_style=w  w&quot; # copy for demo purposes
		#&quot;_Custom actions/_Toggle flipped flag  toggle__i:flipped__1__0  f&quot;
		#&quot;_Custom actions/_Submenu/_Frobnicate  unmapped_cmd  /&quot;
		#&quot;_Custom actions/_Submenu/_Defrobnicate  unmapped_cmd  u&quot;
		#&quot;_Custom actions/_Submenu/FimMenuLimit  FimMenuLimit/&quot;
		#&quot;_Custom actions/_Submenu/_Do-frobnicate  unmapped_cmd *&quot; # bad specification
		#&quot;_Custom actions/_Submenu/_Fribnikate  frobnicate  unmapped_cmd *&quot; # bad specification
		#&quot;_Custom actions/_Submenu/_Next  next *&quot; # bad specification
		#&quot;_Custom actions/_Add menu...  menu_dialog&quot;
		#&quot;_Custom actions/_Toggle full screen view  toggle		_gtk_fullscreen		1		0&quot;
		if (_last_cmd_output!=&quot;&quot;) quit -1;
}
help ''; # WELCOME...
# More examples:
#alias &quot;plisten&quot; 'popen &quot;nc -l -p 9999 &quot;' &quot;executes fim commands coming from port 9999 on this computer&quot;;
#alias &quot;wlisten&quot; &quot;while(1){sleep;plisten;}&quot; &quot;listen to a pipe, endlessly&quot;;
#alias &quot;musicplay&quot;  &quot;system 'mpc' 'play'&quot; &quot;&quot;;
#alias &quot;musicpause&quot; &quot;system 'mpc' 'pause'&quot; &quot;&quot;;
#alias &quot;rdjpgcom&quot; 'system &quot;rdjpgcom&quot; i:_filename';
# offsetscan usage : need a mechanism for popping all images before.
#alias &quot;offsetscan&quot; &quot;while(i:width&lt;1){list 'push' 'blob.jpg';stdout _open_offset ;_open_offset=_open_offset+1;reload;}&quot;;
#alias &quot;webcam_cycle&quot; &quot;while(1){webcam;reload;sleep 1;}&quot;;
# This is a FIM initialization file. 
# Without it FIM cannot work like it should.
# Feel free to modify it, but with caution!
</pre> <h2>NOTES</h2>
<p>This manual page could be improved. Certain side effects of commands are not documented. Neither a formal description of the various commands. Interaction of commands and variables is also not completely documented.</p> <h2>BUGS</h2>
<p>The <b>fim</b> language shall be more liberal with quoting.</p> <h2>SEE ALSO</h2>
<p><i>fim</i>(1), <i>fimgs</i>(1), <i>regex</i>(1).</p> <h2>AUTHOR</h2>
<p>Michele Martone &lt;dezperado _CUT_ autistici _CUT_ org&gt;</p> <h2>COPYRIGHT</h2>
<p>See copyright notice in <i>fim</i>(1).</p>
