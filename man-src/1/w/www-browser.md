---

title: "www-browser(1)"
name: "www-browser"
section: "1"
letter: "w"
url: "/docs/linux/man/1-www-browser/"
description: "lynx – a general purpose distributed information browser for the World Wide Web"
---

<p>lynx – a general purpose distributed information browser for the World Wide Web</p> <h2>SYNOPSIS</h2>
<p>lynx [options] [optional paths or URLs]</p><p>lynx [options] [path or URL] -get_data data --</p><p>lynx [options] [path or URL] -post_data data --</p><p>Use “lynx -help” to display a complete list of current options.</p><h2>DESCRIPTION</h2>
<p><i>Lynx</i> is a fully-featured World Wide Web (WWW) client for users running cursor-addressable, character-cell display devices (e.g., vt100 terminals, vt100 emulators running on Windows or any POSIX platform, or any other “curses-oriented” display). It will display hypertext markup language (HTML) documents containing links to files residing on the local system, as well as files residing on remote systems running Gopher, HTTP, FTP, WAIS, and NNTP servers.</p>
<p><i>Lynx</i> has been ported to many systems, including all variants of Unix, Windows (since Windows 95), DOS DJGPP and OS/2, as well as VMS and OS/390.</p>
<p><i>Lynx</i> can be used to access information on the World Wide Web, or to build information systems intended primarily for local access. For example, <i>Lynx</i> has been used to build several Campus Wide Information Systems (CWIS). In addition, <i>Lynx</i> can be used to build systems isolated within a single LAN.</p> <h2>OPTIONS</h2>
<p>At start up, <i>Lynx</i> will load any local file or remote URL specified at the command line. For help with URLs, press “<b>?</b>” or “<b>H</b>” while running <i>Lynx</i>. Then follow the link titled, “Help on URLs.”</p>
<p>If more than one local file or remote URL is listed on the command line, <i>Lynx</i> will open only the last interactively. All of the names (local files and remote URLs) are added to the <b>G)oto</b> history.</p>
<p><i>Lynx</i> uses only long option names. Option names can begin with double dash “--” as well, underscores and dashes can be intermixed in option names (in the reference below, options are shown with one dash “-” before them, and with underscores “_”).</p>
<p><i>Lynx</i> provides many command-line options. Some options require a value (string, number or keyword). These are noted in the reference below. The other options set boolean values in the program. There are three types of boolean options: set, unset and toggle. If no option value is given, these have the obvious meaning: set (to true), unset (to false), or toggle (between true/false). For any of these, an explicit value can be given in different forms to allow for operating system constraints, e.g.,</p>

<pre><b>-center:off</b>
<b>-center=off</b>
<b>-center-</b></pre><p><i>Lynx</i> recognizes “1”, “+”, “on” and “true” for true values, and “0”, “-”, “off” and “false” for false values. Other option-values are ignored.</p>
<p>The default boolean, number and string option values that are compiled into <i>Lynx</i> are displayed in the help-message provided by <b>lynx -help</b>. Some of those may differ according to how <i>Lynx</i> was built; see the help message itself for these values. The <b>-help</b> option is processed in the third pass of options-processing, so any option which sets a value, as well as runtime configuration values are reflected in the help-message.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>If the argument is only “-”, then <i>Lynx</i> expects to receive the arguments from the standard input. This is to allow for the potentially very long command line that can be associated with the <b>-get_data</b> or <b>-post_data</b> arguments (see below). It can also be used to avoid having sensitive information in the invoking command line (which would be visible to other processes on most systems), especially when the <b>-auth</b> or <b>-pauth</b> options are used.</dd> 
<dt><b>-accept_all_cookies</b></dt> 
<dd>accept all cookies without prompting if Set-Cookie handling is on. The default is “off”.</dd> 
<dt><b>-anonymous</b></dt> 
<dd>apply restrictions for anonymous account, see also <b>-restrictions</b>.</dd> 
<dt><b>-assume_charset=<i>MIMEname</i></b></dt> 
<dd>charset for documents that do not specify it.</dd> 
<dt><b>-assume_local_charset=<i>MIMEname</i></b></dt> 
<dd>charset assumed for local files, i.e., files which <i>Lynx</i> creates such as internal pages for the options menu.</dd> 
<dt><b>-assume_unrec_charset=<i>MIMEname</i></b></dt> 
<dd>use this instead of unrecognized charsets.</dd> 
<dt><b>-auth=<i>ID</i>:<i>PASSWD</i></b></dt> 
<dd>set authorization ID and password for protected documents at startup. Be sure to protect any script files which use this switch.</dd> 
<dt><b>-base</b></dt> 
<dd>prepend a request URL comment and BASE tag to text/html outputs for <b>-source</b> dumps.</dd> 
<dt><b>-bibhost=<i>URL</i></b></dt> 
<dd>specify a local bibp server (default http://bibhost/).</dd> 
<dt><b>-blink</b></dt> 
<dd>forces high intensity background colors for color mode, if available and supported by the terminal. This applies to the <b>slang</b> library (for a few terminal emulators), or to OS/2 EMX with <b>ncurses</b>.</dd> 
<dt><b>-book</b></dt> 
<dd>use the bookmark page as the startfile. The default or command line startfile is still set for the Main screen command, and will be used if the bookmark page is unavailable or blank. The default is “off”.</dd> 
<dt><b>-buried_news</b></dt> 
<dd>toggles scanning of news articles for buried references, and converts them to news links. Not recommended because email addresses enclosed in angle brackets will be converted to false news links, and uuencoded messages can be trashed. The default is “on”.</dd> 
<dt><b>-cache=<i>NUMBER</i></b></dt> 
<dd>set the NUMBER of documents cached in memory. The default is 10.</dd> 
<dt><b>-case</b></dt> 
<dd>enable case-sensitive string searching. The default is “off”.</dd> 
<dt><b>-center</b></dt> 
<dd>toggles center alignment in HTML TABLE. Normally table cells are centered on the table grid. Set this option “on” to disable centering. The default is “off”.</dd> 
<dt><b>-cfg=<i>FILENAME</i></b></dt> 
<dd>specifies a <i>Lynx</i> configuration file other than the default lynx.cfg.</dd> 
<dt><b>-child</b></dt> 
<dd>exit on left-arrow in startfile, and disable save to disk and associated print/mail options. The default is “off”.</dd> 
<dt><b>-child_relaxed</b></dt> 
<dd>exit on left-arrow in startfile, but allow save to disk and associated print/mail options. The default is “off”.</dd> 
<dt><b>-cmd_log=<i>FILENAME</i></b></dt> 
<dd>write keystroke commands and related information to the specified file.</dd> 
<dt><b>-cmd_script=<i>FILENAME</i></b></dt> 
<dd>read keystroke commands from the specified file. You can use the data written using the <b>-cmd_log</b> option. <i>Lynx</i> will ignore other information which the command-logging may have written to the logfile. Each line of the command script contains either a comment beginning with “#”, or a keyword:</dd>
</dl> <dl> 
<dt><b>exit</b></dt> 
<dd>causes the script to stop, and forces <i>Lynx</i> to exit immediately.</dd> 
<dt><b>key</b></dt> 
<dd>the character value, in printable form. Cursor and other special keys are given as names, e.g., “Down Arrow”. Printable 7-bit ASCII codes are given as-is, and hexadecimal values represent other 8-bit codes.</dd> 
<dt><b>set</b></dt> 
<dd>followed by a “name=value” allows one to override values set in the lynx.cfg or .lynxrc files. <i>Lynx</i> tries the cfg-file setting first.</dd>
</dl> <dl> 
<dt><b>-collapse_br_tags</b></dt> 
<dd>toggles collapsing of BR tags. The default is “off”.</dd> 
<dt><b>-color</b></dt> 
<dd>forces color mode on, if available. Default color control sequences which work for many terminal types are assumed if the terminal capability description does not specify how to handle color. <i>Lynx</i> accepts this flag only when built with the <b>slang</b> library. It is equivalent to setting the <b>COLORTERM</b> environment variable.</dd>
<dd>If color support is provided by a color-capable curses library such as <b>ncurses</b>, <i>Lynx</i> relies completely on the terminal description to determine whether color mode is possible, and this flag is not needed and thus unavailable.</dd> 
 
<dd>A saved show_color=always setting found in a .lynxrc file at startup has the same effect. A saved show_color=never found in .lynxrc on startup is overridden by this flag.</dd></dl>
<dl> 
<dt><b>-connect_timeout=<i>N</i></b></dt> 
<dd>Sets the connection timeout, where <i>N</i> is given in seconds. The default is 300.</dd> 
<dt><b>-convert_to=<i>PARAM</i></b></dt> 
<dd>convert input, setting output format in MIME type notation (e.g., <i>www/present</i>, <i>www/source</i>), and optionally setting the current character set (i.e., adding “;” followed by <b>charset=</b><i>VALUE</i><b>).</b></dd> 
<dt><b>-cookie_file=<i>FILENAME</i></b></dt> 
<dd>specifies a file to use to read cookies. If none is specified, the default value is ~/.lynx_cookies for most systems, but ~/cookies for MS-DOS.</dd> 
<dt><b>-cookie_save_file=<i>FILENAME</i></b></dt> 
<dd>specifies a file to use to store cookies. If none is specified, the value given by <b>-cookie_file</b> is used.</dd> 
<dt><b>-cookies</b></dt> 
<dd>toggles handling of Set-Cookie headers. The default is “on”.</dd> 
<dt><b>-core</b></dt> 
<dd>toggles forced core dumps on fatal errors. Turn this option off to ask <i>Lynx</i> to force a core dump if a fatal error occurs. The default is “off”.</dd> 
<dt><b>-crawl</b></dt> 
<dd>with <b>-traversal,</b> output each page to a file. with <b>-dump</b>, format output as with <b>-traversal</b>, but to the standard output.</dd> 
<dt><b>-curses_pads</b></dt> 
<dd>toggles the use of curses “pad” feature which supports left/right scrolling of the display. The default is “on”.</dd>
<dd>The feature is normally available for curses configurations, but inactive. To activate it, use the “|” character or the LINEWRAP_TOGGLE command. Toggling this option makes the feature altogether unavailable.</dd></dl>
<dl> 
<dt><b>-debug_partial</b></dt> 
<dd>separate incremental display stages with <i>MessageSecs</i> delay The default is “off”.</dd> 
<dt><b>-default_colors</b></dt> 
<dd>toggles the default-colors feature which is normally set in the lynx.cfg file. The default is “on”.</dd> 
<dt><b>-delay</b></dt> 
<dd>add <i>DebugSecs</i> delay after each progress-message. The default is 0.</dd> 
<dt><b>-display=<i>DISPLAY</i></b></dt> 
<dd>set the $DISPLAY variable for X exec-ed programs.</dd> 
<dt><b>-display_charset=<i>MIMEname</i></b></dt> 
<dd>set the charset for the terminal output.</dd> 
<dt><b>-dont_wrap_pre</b></dt> 
<dd>inhibit wrapping of text when <b>-dump</b>'ing and <b>-crawl</b>'ing, mark wrapped lines of &lt;pre&gt; in interactive session. The default is “off”.</dd> 
<dt><b>-dump</b></dt> 
<dd>dumps the formatted output of the default document or those specified on the command line to standard output. Unlike interactive mode, all documents are processed. This can be used in the following way:  <pre>lynx <b>-dump</b> https://lynx.invisible-island.net/</pre> </dd>
<dd>Files specified on the command line are formatted as HTML if their names end with one of the standard web suffixes such as “.htm” or “.html”. Use the <b>-force_html</b> option to format files whose names do not follow this convention.</dd></dl>
<dl> 
<dt><b>-editor=<i>EDITOR</i></b></dt> 
<dd>enable external editing, using the specified EDITOR. (vi, ed, emacs, etc.)</dd> 
<dt><b>-emacskeys</b></dt> 
<dd>enable emacs-like key movement. The default is “off”.</dd> 
<dt><b>-enable_scrollback</b></dt> 
<dd>toggles compatibility with communication programs' scrollback keys (may be incompatible with some curses packages). The default is “off”.</dd> 
<dt><b>-error_file=<i>FILE</i></b></dt> 
<dd>define a file where <i>Lynx</i> will report HTTP access codes.</dd> 
<dt><b>-exec</b></dt> 
<dd>enable local program execution (normally not configured).</dd> 
<dt><b>-fileversions</b></dt> 
<dd>include all versions of files in local VMS directory listings.</dd> 
<dt><b>-find_leaks</b></dt> 
<dd>toggle memory leak-checking. Normally this is not compiled-into your executable, but when it is, it can be disabled for a session.</dd> 
<dt><b>-fail_on_alert</b></dt> 
<dd>exit with an error code if any alert message is written. The default is “off”.</dd> 
<dt><b>-force_empty_hrefless_a</b></dt> 
<dd>force HREF-less “A” elements to be empty (close them as soon as they are seen). The default is “off”.</dd> 
<dt><b>-force_html</b></dt> 
<dd>forces the first document to be interpreted as HTML. The default is “off”.</dd>
<dd>This option is most useful when processing files specified on the command line which have an unrecognized suffix (or the suffix is associated with a non-HTML type, such as “.txt” for plain text files).</dd> 
 
<dd><i>Lynx</i> recognizes these file suffixes as HTML:  <pre>“.ht3”,
“.htm”,
“.html3”,
“.html”,
“.htmlx”,
“.php3”,
“.php”,
“.phtml”,
“.sht”, and
“.shtml”.</pre> </dd></dl>
<dl> 
<dt><b>-force_secure</b></dt> 
<dd>toggles forcing of the secure flag for SSL cookies. The default is “off”.</dd> 
<dt><b>-forms_options</b></dt> 
<dd>toggles whether the Options Menu is key-based or form-based. The default is “on”.</dd> 
<dt><b>-from</b></dt> 
<dd>toggles transmissions of <i>From</i> headers. The default is “on”.</dd> 
<dt><b>-ftp</b></dt> 
<dd>disable ftp access. The default is “off”.</dd> 
<dt><b>-get_data</b></dt> 
<dd>properly formatted data for a <i>get</i> form are read from the standard input and passed to the form. Input is terminated by a line that starts with “---”.</dd>
<dd><i>Lynx</i> issues an HTTP <b>GET</b>, sending the form to the path or URL given on the command-line and prints the response of the server. If no path or URL is given, <i>Lynx</i> sends the form to the start-page.</dd></dl>
<dl> 
<dt><b>-head</b></dt> 
<dd>send a HEAD request for the mime headers. The default is “off”.</dd> 
<dt><b>-help</b></dt> 
<dd>print the <i>Lynx</i> command syntax usage message, and exit.</dd> 
<dt><b>-hiddenlinks=[option]</b></dt> 
<dd>control the display of hidden links.</dd>
</dl> <dl> 
<dt><b>merge</b></dt> 
<dd>hidden links show up as bracketed numbers and are numbered together with other links in the sequence of their occurrence in the document.</dd> 
<dt><b>listonly</b></dt> 
<dd>hidden links are shown only on <b>L)ist</b> screens and listings generated by <b>-dump</b> or from the <b>P)rint</b> menu, but appear separately at the end of those lists. This is the default behavior.</dd> 
<dt><b>ignore</b></dt> 
<dd>hidden links do not appear even in listings.</dd>
</dl> <dl> 
<dt><b>-historical</b></dt> 
<dd>toggles use of “&gt;” or “--&gt;” as a terminator for comments. The default is “off”.</dd> 
<dt><b>-homepage=<i>URL</i></b></dt> 
<dd>set homepage separate from start page.</dd> 
<dt><b>-html5_charset</b></dt> 
<dd>toggles use of HTML5 charset replacements. HTML5 pretends that CP1252 is the same as ISO-8859-1. The default is “off”.</dd> 
<dt><b>-image_links</b></dt> 
<dd>toggles inclusion of links for all images. The default is “off”.</dd> 
<dt><b>-index=<i>URL</i></b></dt> 
<dd>set the default index file to the specified URL.</dd> 
<dt><b>-ismap</b></dt> 
<dd>toggles inclusion of ISMAP links when client-side MAPs are present. The default is “off”.</dd> 
<dt><b>-justify</b></dt> 
<dd>do justification of text. The default is “off”.</dd> 
<dt><b>-link=<i>NUMBER</i></b></dt> 
<dd>starting count for lnk#.dat files produced by <b>-crawl</b>. The default is 0.</dd> 
<dt><b>-list_decoded</b></dt> 
<dd>for <b>-dump</b>, show URL-encoded links decoded. The default is “on”.</dd>
<dd><i>Lynx</i> accepts URL-encoded links on the command line, and decodes them for internal use. When printing URLs, it shows them in encoded form by default. Use this option to disable that printed encoding.</dd></dl>
<dl> 
<dt><b>-list_inline</b></dt> 
<dd>for <b>-dump</b>, show the links inline with the text. The default is “off”.</dd> 
<dt><b>-listonly</b></dt> 
<dd>for <b>-dump</b>, show only the list of links. The default is “off”.</dd> 
<dt><b>-localhost</b></dt> 
<dd>disable URLs that point to remote hosts. The default is “off”.</dd> 
<dt><b>-locexec</b></dt> 
<dd>enable local program execution from local files only (if <i>Lynx</i> was compiled with local execution enabled). The default is “off”.</dd> 
<dt><b>-lss=<i>FILENAME</i></b></dt> 
<dd>specify filename containing color-style information. The default is lynx.lss. If you give an empty filename, <i>Lynx</i> uses a built-in monochrome scheme which imitates the non-color-style configuration.</dd> 
<dt><b>-mime_header</b></dt> 
<dd>prints the MIME header of a fetched document along with its source.</dd> 
<dt><b>-minimal</b></dt> 
<dd>toggles minimal versus valid comment parsing. The default is “on”.</dd> 
<dt><b>-nested_tables</b></dt> 
<dd>toggles nested-tables logic (for debugging). The default is “on”.</dd> 
<dt><b>-newschunksize=<i>NUMBER</i></b></dt> 
<dd>number of articles in chunked news listings.</dd> 
<dt><b>-newsmaxchunk=<i>NUMBER</i></b></dt> 
<dd>maximum news articles in listings before chunking.</dd> 
<dt><b>-nobold</b></dt> 
<dd>disable bold video-attribute.</dd> 
<dt><b>-nobrowse</b></dt> 
<dd>disable directory browsing.</dd> 
<dt><b>-nocc</b></dt> 
<dd>disable Cc: prompts for self copies of mailings. Note that this does not disable any CCs which are incorporated within a mailto URL or form ACTION.</dd> 
<dt><b>-nocolor</b></dt> 
<dd>force color mode off, overriding terminal capabilities and any -color flags, COLORTERM variable, and saved .lynxrc settings.</dd> 
<dt><b>-noexec</b></dt> 
<dd>disable local program execution. The default is “on”.</dd> 
<dt><b>-nofilereferer</b></dt> 
<dd>disable transmissions of Referer headers for file URLs. The default is “on”.</dd> 
<dt><b>-nolist</b></dt> 
<dd>disable the link list feature in dumps. The default is “off”.</dd> 
<dt><b>-nolog</b></dt> 
<dd>disable mailing of error messages to document owners. The default is “on”.</dd> 
<dt><b>-nomargins</b></dt> 
<dd>disable left/right margins in the default style sheet. The default is “off”.</dd> 
<dt><b>-nomore</b></dt> 
<dd>disable -more- string in statusline messages.</dd> 
<dt><b>-nonrestarting_sigwinch</b></dt> 
<dd>This flag is not available on all systems, <i>Lynx</i> needs to be compiled with HAVE_SIGACTION defined. If available, this flag <i>may</i> cause <i>Lynx</i> to react more immediately to window changes when run within an <b>xterm</b>. The default is “off”.</dd> 
<dt><b>-nonumbers</b></dt> 
<dd>disable link- and field-numbering. This overrides <b>-number_fields</b> and <b>-number_links</b>. The default is “off”.</dd> 
<dt><b>-nopause</b></dt> 
<dd>disable forced pauses for statusline messages. The default is “off”.</dd> 
<dt><b>-noprint</b></dt> 
<dd>disable most print functions. The default is “off”.</dd> 
<dt><b>-noredir</b></dt> 
<dd>prevents automatic redirection and prints a message with a link to the new URL. The default is “off”.</dd> 
<dt><b>-noreferer</b></dt> 
<dd>disable transmissions of Referer headers. The default is “off”.</dd> 
<dt><b>-noreverse</b></dt> 
<dd>disable reverse video-attribute.</dd> 
<dt><b>-nosocks</b></dt> 
<dd>disable SOCKS proxy usage by a SOCKSified <i>Lynx</i>.</dd> 
<dt><b>-nostatus</b></dt> 
<dd>disable the retrieval status messages. The default is “off”.</dd> 
<dt><b>-notitle</b></dt> 
<dd>disable title and blank line from top of page. The default is “off”.</dd> 
<dt><b>-nounderline</b></dt> 
<dd>disable underline video-attribute.</dd> 
<dt><b>-nozap=<i>DURATION</i></b></dt> 
<dd>disables checks for “z” key initially if <i>DURATION</i> is “initially” or completely otherwise.</dd> 
<dt><b>-number_fields</b></dt> 
<dd>force numbering of links as well as form input fields The default is “off”.</dd> 
<dt><b>-number_links</b></dt> 
<dd>force numbering of links. The default is “off”.</dd> 
<dt><b>-partial</b></dt> 
<dd>toggles display partial pages while loading. The default is “on”.</dd> 
<dt><b>-partial_thres=<i>NUMBER</i></b></dt> 
<dd>number of lines to render before repainting display with partial-display logic</dd> 
<dt><b>-passive_ftp</b></dt> 
<dd>toggles passive ftp connections. The default is “on”.</dd> 
<dt><b>-pauth=<i>ID</i>:<i>PASSWD</i></b></dt> 
<dd>set authorization ID and password for a protected proxy server at startup. Be sure to protect any script files which use this switch.</dd> 
<dt><b>-popup</b></dt> 
<dd>toggles handling of single-choice SELECT options via popup windows or as lists of radio buttons. The default is “off”.</dd> 
<dt><b>-post_data</b></dt> 
<dd>properly formatted data for a <i>post</i> form are read in from the standard input and passed to the form. Input is terminated by a line that starts with “---”.</dd>
<dd><i>Lynx</i> issues an HTTP <b>POST</b>, sending the form to the path or URL given on the command-line and prints the response of the server. If no path or URL is given, <i>Lynx</i> sends the form to the start-page.</dd></dl>
<dl> 
<dt><b>-preparsed</b></dt> 
<dd>show HTML source preparsed and reformatted when used with <b>-source</b> or in source view to visualize how lynx behaves with invalid HTML. The default is “off”.</dd> 
<dt><b>-prettysrc</b></dt> 
<dd>show HTML source view with lexical elements and tags in color. The default is “off”.</dd> 
<dt><b>-print</b></dt> 
<dd>enable print functions. (default) This is the opposite of <b>-noprint</b>. The default is “on”.</dd> 
<dt><b>-pseudo_inlines</b></dt> 
<dd>toggles pseudo-ALTs for inline images with no ALT string. The default is “on”.</dd> 
<dt><b>-raw</b></dt> 
<dd>toggles default setting of 8-bit character translations or CJK mode for the startup character set. The default is “off”.</dd> 
<dt><b>-realm</b></dt> 
<dd>restricts access to URLs in the starting realm. The default is “off”.</dd> 
<dt><b>-read_timeout=<i>N</i></b></dt> 
<dd>Sets the read-timeout, where <i>N</i> is given in seconds. The default is 18000.</dd> 
<dt><b>-reload</b></dt> 
<dd>flushes the cache on a proxy server (only the first document given on the command-line is affected). The default is “off”.</dd> 
<dt><b>-restrictions=<i>[option][,option][,option]...</i></b></dt> 
<dd>allows a list of services to be disabled selectively. Dashes and underscores in option names can be intermixed. The following list is printed if no options are specified.</dd>
</dl> <dl> 
<dt><b>all</b></dt> 
<dd>restricts all options listed below.</dd> 
<dt><b>bookmark</b></dt> 
<dd>disallow changing the location of the bookmark file.</dd> 
<dt><b>bookmark_exec</b></dt> 
<dd>disallow execution links via the bookmark file.</dd> 
<dt><b>change_exec_perms</b></dt> 
<dd>disallow changing the eXecute permission on files (but still allow it for directories) when local file management is enabled.</dd> 
<dt><b>default</b></dt> 
<dd>same as command line option <b>-anonymous</b>. Disables default services for anonymous users. Set to all restricted, except for:</dd>
<dd>inside_telnet, outside_telnet, inside_ftp, outside_ftp, inside_rlogin, outside_rlogin, inside_news, outside_news, telnet_port, jump, mail, print, exec, and goto.</dd><dd>The settings for these, as well as additional goto restrictions for specific URL schemes that are also applied, are derived from definitions within userdefs.h.</dd></dl>
<dl> 
<dt><b>dired_support</b></dt> 
<dd>disallow local file management.</dd> 
<dt><b>disk_save</b></dt> 
<dd>disallow saving to disk in the download and print menus.</dd> 
<dt><b>dotfiles</b></dt> 
<dd>disallow access to, or creation of, hidden (dot) files.</dd> 
<dt><b>download</b></dt> 
<dd>disallow some downloaders in the download menu (does not imply disk_save restriction).</dd> 
<dt><b>editor</b></dt> 
<dd>disallow external editing.</dd> 
<dt><b>exec</b></dt> 
<dd>disable execution scripts.</dd> 
<dt><b>exec_frozen</b></dt> 
<dd>disallow the user from changing the local execution option.</dd> 
<dt><b>externals</b></dt> 
<dd>disallow some “EXTERNAL” configuration lines if support for passing URLs to external applications (with the EXTERN command) is compiled in.</dd> 
<dt><b>file_url</b></dt> 
<dd>disallow using <b>G)oto</b>, served links or bookmarks for file: URLs.</dd> 
<dt><b>goto</b></dt> 
<dd>disable the “g” (goto) command.</dd> 
<dt><b>inside_ftp</b></dt> 
<dd>disallow ftps for people coming from inside your domain (utmp required for selectivity).</dd> 
<dt><b>inside_news</b></dt> 
<dd>disallow USENET news posting for people coming from inside your domain (utmp required for selectivity).</dd> 
<dt><b>inside_rlogin</b></dt> 
<dd>disallow rlogins for people coming from inside your domain (utmp required for selectivity).</dd> 
<dt><b>inside_telnet</b></dt> 
<dd>disallow telnets for people coming from inside your domain (utmp required for selectivity).</dd> 
<dt><b>jump</b></dt> 
<dd>disable the “j” (jump) command.</dd> 
<dt><b>multibook</b></dt> 
<dd>disallow multiple bookmarks.</dd> 
<dt><b>mail</b></dt> 
<dd>disallow mail.</dd> 
<dt><b>news_post</b></dt> 
<dd>disallow USENET News posting.</dd> 
<dt><b>options_save</b></dt> 
<dd>disallow saving options in .lynxrc.</dd> 
<dt><b>outside_ftp</b></dt> 
<dd>disallow ftps for people coming from outside your domain (utmp required for selectivity).</dd> 
<dt><b>outside_news</b></dt> 
<dd>disallow USENET news reading and posting for people coming from outside your domain (utmp required for selectivity). This restriction applies to “news”, “nntp”, “newspost”, and “newsreply” URLs, but not to “snews”, “snewspost”, or “snewsreply” in case they are supported.</dd> 
<dt><b>outside_rlogin</b></dt> 
<dd>disallow rlogins for people coming from outside your domain (utmp required for selectivity).</dd> 
<dt><b>outside_telnet</b></dt> 
<dd>disallow telnets for people coming from outside your domain (utmp required for selectivity).</dd> 
<dt><b>print</b></dt> 
<dd>disallow most print options.</dd> 
<dt><b>shell</b></dt> 
<dd>disallow shell escapes and lynxexec or lynxprog <b>G)oto</b>'s.</dd> 
<dt><b>suspend</b></dt> 
<dd>disallow Unix Control-Z suspends with escape to shell.</dd> 
<dt><b>telnet_port</b></dt> 
<dd>disallow specifying a port in telnet <b>G)oto</b>'s.</dd> 
<dt><b>useragent</b></dt> 
<dd>disallow modifications of the User-Agent header.</dd>
</dl> <dl> 
<dt><b>-resubmit_posts</b></dt> 
<dd>toggles forced resubmissions (no-cache) of forms with method POST when the documents they returned are sought with the PREV_DOC command or from the History List. The default is “off”.</dd> 
<dt><b>-rlogin</b></dt> 
<dd>disable recognition of rlogin commands. The default is “off”.</dd> 
<dt><b>-scrollbar</b></dt> 
<dd>toggles showing scrollbar. The default is “off”.</dd> 
<dt><b>-scrollbar_arrow</b></dt> 
<dd>toggles showing arrows at ends of the scrollbar. The default is “on”.</dd> 
<dt><b>-selective</b></dt> 
<dd>require .www_browsable files to browse directories.</dd> 
<dt><b>-session=<i>FILENAME</i></b></dt> 
<dd>resumes from specified file on startup and saves session to that file on exit.</dd> 
<dt><b>-sessionin=<i>FILENAME</i></b></dt> 
<dd>resumes session from specified file.</dd> 
<dt><b>-sessionout=<i>FILENAME</i></b></dt> 
<dd>saves session to specified file.</dd> 
<dt><b>-short_url</b></dt> 
<dd>show very long URLs in the status line with “...” to represent the portion which cannot be displayed. The beginning and end of the URL are displayed, rather than suppressing the end. The default is “off”.</dd> 
<dt><b>-show_cfg</b></dt> 
<dd>Print the configuration settings, e.g., as read from “lynx.cfg”, and exit. The default is “off”.</dd> 
<dt><b>-show_cursor</b></dt> 
<dd>If enabled the cursor will not be hidden in the right hand corner but will instead be positioned at the start of the currently selected link. Show cursor is the default for systems without FANCY_CURSES capabilities. The default configuration can be changed in userdefs.h or lynx.cfg. The command line switch toggles the default. The default is “on”.</dd> 
<dt><b>-show_rate</b></dt> 
<dd>If enabled the transfer rate is shown in bytes/second. If disabled, no transfer rate is shown. Use lynx.cfg or the options menu to select KB/second and/or ETA. The default is “on”.</dd> 
<dt><b>-socks5_proxy=URL</b></dt> 
<dd>Tells <i>lynx</i> which SOCKS5 proxy to use for connections. Any network traffic, including all DNS resolutions except the one for URL itself, will be redirected through the SOCKS5 proxy.</dd>
<dd>The URL may be given as  <pre>“proxy.example.com”,
“proxy.example.com:1080”,
“192.168.0.1”, or
“192.168.0.1:1080”</pre> </dd> 
 
<dd>(and IPv6 notation if so supported). A SOCKS5 proxy may also be specified via the environment variable <b>SOCKS5_PROXY</b>. This option controls the builtin SOCKS5 support, which is unrelated to the option <b>-nosocks</b>.</dd></dl>
<dl> 
<dt><b>-soft_dquotes</b></dt> 
<dd>toggles emulation of the old Netscape and Mosaic bug which treated “&gt;” as a co-terminator for double-quotes and tags. The default is “off”.</dd> 
<dt><b>-source</b></dt> 
<dd>works the same as dump but outputs HTML source instead of formatted text. For example  <pre>lynx -source . &gt;foo.html</pre> </dd>
<dd>generates HTML source listing the files in the current directory. Each file is marked by an HREF relative to the parent directory. Add a trailing slash to make the HREF's relative to the current directory:  <pre>lynx -source ./ &gt;foo.html</pre> </dd></dl>
<dl> 
<dt><b>-stack_dump</b></dt> 
<dd>disable SIGINT cleanup handler The default is “off”.</dd> 
<dt><b>-startfile_ok</b></dt> 
<dd>allow non-http startfile and homepage with <b>-validate</b>. The default is “off”.</dd> 
<dt><b>-stderr</b></dt> 
<dd>When dumping a document using <b>-dump</b> or <b>-source</b>, <i>Lynx</i> normally does not display alert (error) messages that you see on the screen in the status line. Use the <b>-stderr</b> option to tell <i>Lynx</i> to write these messages to the standard error. The default is “off”.</dd> 
<dt><b>-stdin</b></dt> 
<dd>read the startfile from standard input (UNIX only). The default is “off”.</dd> 
<dt><b>-syslog=<i>text</i></b></dt> 
<dd>information for syslog call.</dd> 
<dt><b>-syslog_urls</b></dt> 
<dd>log requested URLs with syslog. The default is “off”.</dd> 
<dt><b>-tagsoup</b></dt> 
<dd>initialize parser, using Tag Soup DTD rather than SortaSGML. The default is “off”.</dd> 
<dt><b>-telnet</b></dt> 
<dd>disable recognition of telnet commands. The default is “off”.</dd> 
<dt><b>-term=<i>TERM</i></b></dt> 
<dd>tell <i>Lynx</i> what terminal type to assume it is talking to. (This may be useful for remote execution, when, for example, <i>Lynx</i> connects to a remote TCP/IP port that starts a script that, in turn, starts another <i>Lynx</i> process.)</dd> 
<dt><b>-timeout=<i>N</i></b></dt> 
<dd>For win32, sets the network read-timeout, where N is given in seconds.</dd> 
<dt><b>-tlog</b></dt> 
<dd>toggles between using a <i>Lynx</i> Trace Log and stderr for trace output from the session. The default is “on”.</dd> 
<dt><b>-tna</b></dt> 
<dd>turns on “Textfields Need Activation” mode. The default is “off”.</dd> 
<dt><b>-trace</b></dt> 
<dd>turns on <i>Lynx</i> trace mode. Destination of trace output depends on <b>-tlog</b>. The default is “off”.</dd> 
<dt><b>-trace_mask=<i>value</i></b></dt> 
<dd>turn on optional traces, which may result in very large trace files. Logically OR the values to combine options:</dd>
</dl> <dl> 
<dt><b>1</b></dt> 
<dd>SGML character parsing states</dd> 
<dt><b>2</b></dt> 
<dd>color-style</dd> 
<dt><b>4</b></dt> 
<dd>TRST (table layout)</dd> 
<dt><b>8</b></dt> 
<dd>configuration (lynx.cfg, .lynxrc, .lynx-keymaps, mime.types and mailcap contents)</dd> 
<dt><b>16</b></dt> 
<dd>binary string copy/append, used in form data construction.</dd> 
<dt><b>32</b></dt> 
<dd>cookies</dd> 
<dt><b>64</b></dt> 
<dd>character sets</dd> 
<dt><b>128</b></dt> 
<dd>GridText parsing</dd> 
<dt><b>256</b></dt> 
<dd>timing</dd> 
<dt><b>512</b></dt> 
<dd>detailed URL parsing</dd>
<dd>The default is 0.</dd></dl>
<dl> 
<dt><b>-traversal</b></dt> 
<dd>traverse all http links derived from startfile. When used with <b>-crawl</b>, each link that begins with the same string as startfile is output to a file, intended for indexing.</dd>
<dd>See CRAWL.announce for more information.</dd></dl>
<dl> 
<dt><b>-trim_blank_lines</b></dt> 
<dd>toggles trimming of trailing blank lines as well as the related trimming of blank lines while collapsing BR tags. The default is “on”.</dd> 
<dt><b>-trim_input_fields</b></dt> 
<dd>trim input text/textarea fields in forms. The default is “off”.</dd> 
<dt><b>-underline_links</b></dt> 
<dd>toggles use of underline/bold attribute for links. The default is “off”.</dd> 
<dt><b>-underscore</b></dt> 
<dd>toggles use of _underline_ format in dumps. The default is “off”.</dd> 
<dt><b>-unique_urls</b></dt> 
<dd>check for duplicate link numbers in each page and corresponding lists, and reuse the original link number. The default is “off”.</dd> 
<dt><b>-update_term_title</b></dt> 
<dd>enables updating the title in terminal emulators. Use only if your terminal emulator supports that escape code. Has no effect when used with <b>-notitle</b>. The default is “off”.</dd> 
<dt><b>-use_mouse</b></dt> 
<dd>turn on mouse support, if available. The default is “off”.</dd>
</dl> <ul> <li>Clicking the left mouse button on a link traverses it.</li> <li>Clicking the right mouse button pops back.</li> <li>Click on the top line to scroll up.</li> <li>Click on the bottom line to scroll down.</li> <li>The first few positions in the top and bottom line may invoke additional functions.</li>
</ul> <dl> 
 
<dd><i>Lynx</i> must be compiled with <b>ncurses</b> or <b>slang</b> to support this feature. If <b>ncurses</b> is used, clicking the middle mouse button pops up a simple menu. Mouse clicks may only work reliably while <i>Lynx</i> is idle waiting for input.</dd>
</dl>
<dl> 
<dt><b>-useragent=Name</b></dt> 
<dd>set alternate <i>Lynx</i> User-Agent header.</dd> 
<dt><b>-validate</b></dt> 
<dd>accept only http URLs (for validation). Complete security restrictions also are implemented.</dd> 
<dt><b>-verbose</b></dt> 
<dd>toggle [LINK], [IMAGE] and [INLINE] comments with filenames of these images. The default is “off”.</dd> 
<dt><b>-version</b></dt> 
<dd>print version information, and exit.</dd> 
<dt><b>-vikeys</b></dt> 
<dd>enable vi-like key movement. The default is “off”.</dd> 
<dt><b>-wdebug</b></dt> 
<dd>enable Waterloo tcp/ip packet debug (print to watt debugfile). This applies only to DOS versions compiled with WATTCP or WATT-32.</dd> 
<dt><b>-width=<i>NUMBER</i></b></dt> 
<dd>number of columns for formatting of dumps, default is 80. This is limited by the number of columns that <i>Lynx</i> could display, typically 1024 (the <i>MAX_LINE</i> symbol).</dd> 
<dt><b>-with_backspaces</b></dt> 
<dd>emit backspaces in output if <b>-dump</b>'ing or <b>-crawl</b>'ing (like <b>man</b> does). The default is “off”.</dd> 
<dt><b>-xhtml_parsing</b></dt> 
<dd>tells <i>Lynx</i> that it can ignore certain tags which have no content in an XHTML 1.0 document. For example “&lt;p/&gt;” will be discarded. The default is “off”.</dd>
</dl> <h2>COMMANDS</h2>
<p>More than one key can be mapped to a given command. Here are some of the most useful:</p>
<ul> <li>Use <b>Up arrow</b> and <b>Down arrow</b> to scroll through hypertext links.</li> <li><b>Right arrow</b> or <b>Return</b> will follow a highlighted hypertext link.</li> <li><b>Left Arrow</b> or “<b>u</b>” will retreat from a link.</li> <li>Type “<b>H</b>”, “<b>?</b>”, or <b>F1</b> for online help and descriptions of key-stroke commands.</li> <li>Type “<b>k</b>” or “<b>K</b>” for a list of the current key-stroke command mappings.</li>
</ul>
<dl> 
 
<dd>If the same command is mapped to the same letter differing only by upper/lowercase only the lowercase mapping is shown.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Type <b>Delete</b> to view history list.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>In addition to various “standard” environment variables such as <b>DISPLAY</b>, <b>HOME</b>, <b>PATH</b>, <b>SHELL</b>, <b>TMPDIR</b>, <b>USER</b>, etc., <i>Lynx</i> utilizes several <i>Lynx</i>-specific environment variables, if they exist.</p>
<p>Others may be created or modified by <i>Lynx</i> to pass data to an external program, or for other reasons. These are listed separately below.</p>
<p>See also the sections on <b>SIMULATED CGI SUPPORT</b> and <b>NATIVE LANGUAGE SUPPORT</b>, below.</p>
<p>Note: Not all environment variables apply to all types of platforms supported by <i>Lynx</i>, though most do. Feedback on platform dependencies is solicited.</p>
<p>Environment Variables Used By <i>Lynx</i>:</p>
<dl> 
<dt><b>COLORTERM</b></dt> 
<dd>If set, color capability for the terminal is forced on at startup time. The actual value assigned to the variable is ignored. This variable is only meaningful if <i>Lynx</i> was built using the <b>slang</b> screen-handling library.</dd> 
<dt><b>LYNX_CFG</b></dt> 
<dd>This variable, if set, will override the default location and name of the global configuration file (normally, <b>lynx.cfg</b>) that was defined by the LYNX_CFG_FILE constant in the userdefs.h file, during installation.</dd>
<dd>See the userdefs.h file for more information.</dd></dl>
<dl> 
<dt><b>LYNX_CFG_PATH</b></dt> 
<dd>If set, this variable overrides the compiled-in search-list of directories used to find the configuration files, e.g., <b>lynx.cfg</b> and <b>lynx.lss</b>. The list is delimited with &quot;:&quot; (or &quot;;&quot; for Windows) like the <b>PATH</b> environment variable.</dd> 
<dt><b>LYNX_HELPFILE</b></dt> 
<dd>If set, this variable overrides the compiled-in URL and configuration file URL for the <i>Lynx</i> help file.</dd> 
<dt><b>LYNX_LOCALEDIR</b></dt> 
<dd>If set, this variable overrides the compiled-in location of the locale directory which contains native language (NLS) message text.</dd> 
<dt><b>LYNX_LSS</b></dt> 
<dd>This variable, if set, specifies the location of the default <i>Lynx</i> character style sheet file. [Currently only meaningful if <i>Lynx</i> was built using curses color style support.]</dd> 
<dt><b>LYNX_SAVE_SPACE</b></dt> 
<dd>This variable, if set, will override the default path prefix for files saved to disk that is defined in the <b>lynx.cfg SAVE_SPACE:</b> statement.</dd>
<dd>See the <b>lynx.cfg</b> file for more information.</dd></dl>
<dl> 
<dt><b>LYNX_TEMP_SPACE</b></dt> 
<dd>This variable, if set, will override the default path prefix for temporary files that was defined during installation, as well as any value that may be assigned to the <b>TMPDIR</b> variable.</dd> 
<dt><b>MAIL</b></dt> 
<dd>This variable specifies the default inbox <i>Lynx</i> will check for new mail, if such checking is enabled in the <b>lynx.cfg</b> file.</dd> 
<dt><b>NEWS_ORGANIZATION</b></dt> 
<dd>This variable, if set, provides the string used in the <b>Organization:</b> header of <b>USENET</b> news postings. It will override the setting of the ORGANIZATION environment variable, if it is also set (and, on <b>UNIX</b>, the contents of an /etc/organization file, if present).</dd> 
<dt><b>NNTPSERVER</b></dt> 
<dd>If set, this variable specifies the default NNTP server that will be used for <b>USENET</b> news reading and posting with <i>Lynx</i>, via news: URL's.</dd> 
<dt><b>ORGANIZATION</b></dt> 
<dd>This variable, if set, provides the string used in the <b>Organization:</b> header of <b>USENET</b> news postings. On <b>UNIX</b>, it will override the contents of an /etc/organization file, if present.</dd> 
<dt><i>PROTOCOL<b>_proxy</b></i></dt> 
<dd><i>Lynx</i> supports the use of proxy servers that can act as firewall gateways and caching servers. They are preferable to the older gateway servers (see WWW_access_GATEWAY, below).</dd>
<dd>Each protocol used by <i>Lynx</i>, (http, ftp, gopher, etc), can be mapped separately by setting environment variables of the form <i>PROTOCOL</i>_proxy. Protocols are indicated in a URI by the name before “:”, e.g., “http” in “http://some.server.dom:port/” for HTML.</dd> 
 
<dd>Depending on your system configuration and supported protocols, the environment variables recognized by <i>lynx</i> may include  <pre>cso_proxy
finger_proxy
ftp_proxy
gopher_proxy
http_proxy
https_proxy
news_proxy
newspost_proxy
newsreply_proxy
nntp_proxy
no_proxy
rlogin_proxy
snews_proxy
snewspost_proxy
snewsreply_proxy
telnet_proxy
tn3270_proxy
wais_proxy</pre> </dd> 
 
<dd>See <b>Lynx Users Guide</b> for additional details and examples.</dd></dl>
<dl> 
<dt><b>RL_CLCOPY_CMD</b></dt> 
<dd>Pipe the contents of the current link using this command as the target.</dd> 
<dt><b>RL_PASTE_CMD</b></dt> 
<dd>Open a pipe to read from this command, pasting it into the current editable-field or command-prompt.</dd> 
<dt><b>SOCKS5_PROXY</b></dt> 
<dd>Is inspected if <b>-socks5_proxy</b> has not been used (for the same content).</dd> 
<dt><b>SSL_CERT_DIR</b></dt> 
<dd>Set to the directory containing trusted certificates.</dd> 
<dt><b>SSL_CERT_FILE</b></dt> 
<dd>Set to the full path and filename for your file of trusted certificates.</dd> 
<dt><b>WWW_<i>access</i><b>_GATEWAY</b></b></dt> 
<dd><i>Lynx</i> still supports use of gateway servers, with the servers specified via “WWW_<i>access</i>_GATEWAY” variables (where “<i>access</i>” is lower case and can be “http”, “ftp”, “gopher” or “wais”). However most gateway servers have been discontinued. Note that you do not include a terminal “/” for gateways, but do for proxies specified by <i>PROTOCOL</i>_proxy environment variables.</dd>
<dd>See <b>Lynx Users Guide</b> for details.</dd></dl>
<dl> 
<dt><b>WWW_HOME</b></dt> 
<dd>This variable, if set, will override the default startup URL specified in any of the <i>Lynx</i> configuration files.</dd>
</dl>
<p>Environment Variables <b>Set</b> or <b>Modified</b> By <i>Lynx</i>:</p>
<dl> 
<dt><b>LYNX_PRINT_DATE</b></dt> 
<dd>This variable is set by the <i>Lynx</i> p(rint) function, to the <b>Date:</b> string seen in the document's “<b>Information about</b>” page (= cmd), if any. It is created for use by an external program, as defined in a <b>lynx.cfg PRINTER:</b> definition statement. If the field does not exist for the document, the variable is set to a null string under <b>UNIX</b>, or “No Date” under <b>VMS</b>.</dd> 
<dt><b>LYNX_PRINT_LASTMOD</b></dt> 
<dd>This variable is set by the <i>Lynx</i> p(rint) function, to the <b>Last Mod:</b> string seen in the document's “<b>Information about</b>” page (= cmd), if any. It is created for use by an external program, as defined in a <b>lynx.cfg PRINTER:</b> definition statement. If the field does not exist for the document, the variable is set to a null string under <b>UNIX</b>, or “No LastMod” under <b>VMS</b>.</dd> 
<dt><b>LYNX_PRINT_TITLE</b></dt> 
<dd>This variable is set by the <i>Lynx</i> p(rint) function, to the <b>Linkname:</b> string seen in the document's “<b>Information about</b>” page (= cmd), if any. It is created for use by an external program, as defined in a <b>lynx.cfg PRINTER:</b> definition statement. If the field does not exist for the document, the variable is set to a null string under <b>UNIX</b>, or “No Title” under <b>VMS</b>.</dd> 
<dt><b>LYNX_PRINT_URL</b></dt> 
<dd>This variable is set by the <i>Lynx</i> p(rint) function, to the <b>URL:</b> string seen in the document's “<b>Information about</b>” page (= cmd), if any. It is created for use by an external program, as defined in a <b>lynx.cfg PRINTER:</b> definition statement. If the field does not exist for the document, the variable is set to a null string under <b>UNIX</b>, or “No URL” under <b>VMS</b>.</dd> 
<dt><b>LYNX_TRACE</b></dt> 
<dd>If set, causes <i>Lynx</i> to write a trace file as if the <b>-trace</b> option were supplied.</dd> 
<dt><b>LYNX_TRACE_FILE</b></dt> 
<dd>If set, overrides the compiled-in name of the trace file, which is either <b>Lynx.trace</b> or <b>LY-TRACE.LOG</b> (the latter on the DOS/Windows platforms). The trace file is in either case relative to the home directory.</dd> 
<dt><b>LYNX_VERSION</b></dt> 
<dd>This variable is always set by <i>Lynx</i>, and may be used by an external program to determine if it was invoked by <i>Lynx</i>.</dd>
<dd>See also the comments in the distribution's sample <b>mailcap</b> file, for notes on usage in such a file.</dd></dl>
<dl> 
<dt><b>TERM</b></dt> 
<dd>Normally, this variable is used by <i>Lynx</i> to determine the terminal type being used to invoke <i>Lynx</i>. If, however, it is unset at startup time (or has the value “unknown”), or if the <b>-term</b> command-line option is used (see <b>OPTIONS</b> section above), <i>Lynx</i> will set or modify its value to the user specified terminal type (for the <i>Lynx</i> execution environment). Note: If set/modified by <i>Lynx</i>, the values of the <b>LINES</b> and/or <b>COLUMNS</b> environment variables may also be changed.</dd>
</dl> <h3>Simulated CGI Support</h3>
<p>If built with the <b>cgi-links</b> option enabled, <i>Lynx</i> allows access to a cgi script directly without the need for an http daemon.</p>
<p>When executing such “lynxcgi scripts” (if enabled), the following variables may be set for simulating a CGI environment:</p>
<p><b>CONTENT_LENGTH</b></p>
<p><b>CONTENT_TYPE</b></p>
<p><b>DOCUMENT_ROOT</b></p>
<p><b>HTTP_ACCEPT_CHARSET</b></p>
<p><b>HTTP_ACCEPT_LANGUAGE</b></p>
<p><b>HTTP_USER_AGENT</b></p>
<p><b>PATH_INFO</b></p>
<p><b>PATH_TRANSLATED</b></p>
<p><b>QUERY_STRING</b></p>
<p><b>REMOTE_ADDR</b></p>
<p><b>REMOTE_HOST</b></p>
<p><b>REQUEST_METHOD</b></p>
<p><b>SERVER_SOFTWARE</b></p>
<p>Other environment variables are not inherited by the script, unless they are provided via a LYNXCGI_ENVIRONMENT statement in the configuration file. See the <b>lynx.cfg</b> file, and the (draft) CGI 1.1 Specification &lt;http://Web.Golux.Com/coar/cgi/draft-coar-cgi-v11-00.txt&gt; for the definition and usage of these variables.</p>
<p>The CGI Specification, and other associated documentation, should be consulted for general information on CGI script programming.</p> <h3>Native Language Support</h3>
<p>If configured and installed with <b>Native Language Support</b>, <i>Lynx</i> will display status and other messages in your local language. See the file <b>ABOUT_NLS</b> in the source distribution, or at your local <b>GNU</b> site, for more information about internationalization.</p>
<p>The following environment variables may be used to alter default settings:</p>
<dl> 
<dt><b>LANG</b></dt> 
<dd>This variable, if set, will override the default message language. It is an <b>ISO 639</b> two-letter code identifying the language. Language codes are <b>NOT</b> the same as the country codes given in <b>ISO 3166</b>.</dd> 
<dt><b>LANGUAGE</b></dt> 
<dd>This variable, if set, will override the default message language. This is a <b>GNU</b> extension that has higher priority for setting the message catalog than <b>LANG</b> or <b>LC_ALL</b>.</dd> 
<dt><b>LC_ALL</b></dt> 
<dd>and</dd> 
<dt><b>LC_MESSAGES</b></dt> 
<dd>These variables, if set, specify the notion of native language formatting style. They are <b>POSIXly</b> correct.</dd> 
<dt><b>LINGUAS</b></dt> 
<dd>This variable, if set prior to configuration, limits the installed languages to specific values. It is a space-separated list of two-letter codes. Currently, it is hard-coded to a wish list.</dd> 
<dt><b>NLSPATH</b></dt> 
<dd>This variable, if set, is used as the path prefix for message catalogs.</dd>
</dl> <h2>NOTES</h2> <h3>Mailing Lists</h3>
<p>If you wish to contribute to the further development of <i>Lynx</i>, subscribe to our mailing list. Send email to &lt;lynx-dev-request@nongnu.org&gt; with “subscribe lynx-dev” as the only line in the body of your message.</p>
<p>Send bug reports, comments, suggestions to &lt;lynx-dev@nongnu.org&gt; after subscribing.</p>
<p>Unsubscribe by sending email to &lt;lynx-dev-request@nongnu.org&gt; with “unsubscribe lynx-dev” as the only line in the body of your message. Do not send the unsubscribe message to the lynx-dev list, itself.</p> <h3>Acknowledgments</h3>
<p><i>Lynx</i> has incorporated code from a variety of sources along the way. The earliest versions of <i>Lynx</i> included code from Earl Fogel of Computing Services at the University of Saskatchewan, who implemented HYPERREZ in the Unix environment. HYPERREZ was developed by Niel Larson of Think.com and served as the model for the early versions of <i>Lynx</i>. Those versions also incorporated libraries from the Unix Gopher clients developed at the University of Minnesota, and the later versions of <i>Lynx</i> rely on the WWW client library code developed by Tim Berners-Lee and the WWW community. Also a special thanks to Foteos Macrides who ported much of <i>Lynx</i> to VMS and did or organized most of its development since the departures of Lou Montulli and Garrett Blythe from the University of Kansas in the summer of 1994 through the release of v2.7.2, and to everyone on the net who has contributed to <i>Lynx</i>'s development either directly (through patches, comments or bug reports) or indirectly (through inspiration and development of other systems).</p> <h2>AUTHORS</h2>
<p>Lou Montulli, Garrett Blythe, Craig Lavender, Michael Grobe, Charles Rezac <br/> Academic Computing Services <br/> University of Kansas <br/> Lawrence, Kansas 66047</p>
<p>Foteos Macrides <br/> Worcester Foundation for Biomedical Research <br/> Shrewsbury, Massachusetts 01545</p>
<p>Thomas E. Dickey <br/> &lt;dickey@invisible-island.net&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-catgets/">catgets</a></b>(3), <b>curses</b>(3), <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7), <b><a href="/docs/linux/man/1-ftp/">ftp</a></b>(1), <b>gettext</b>(GNU), <b><a href="/docs/linux/man/3-localeconv/">localeconv</a></b>(3), <b>ncurses</b>(3), <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b><a href="/docs/linux/man/5-termcap/">termcap</a></b>(5), <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5)</p>
