---

title: "luit(1)"
name: "luit"
section: "1"
letter: "l"
url: "/docs/linux/man/1-luit/"
description: "luit – Locale and ISO 2022 support for Unicode terminals"
---

<p>luit – Locale and ISO 2022 support for Unicode terminals</p> <h2>SYNOPSIS</h2>
<pre><code>luit [ options ] [ -- ] [ program [
    args ] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>Luit</b> is a filter that can be run between an arbitrary application and a UTF-8 terminal emulator. It will convert application output from the locale's encoding into UTF-8, and convert terminal input from UTF-8 into the locale's encoding.</p>
<p><b>Luit</b> reads its input from the child process, i.e., an application running in the terminal. <b>Luit</b> writes its output to the terminal. The two (input and output) can have different encodings.</p>
<p>An application may also request switching to a different output encoding using ISO 2022 and ISO 6429 escape sequences. Use of this feature is discouraged: multilingual applications should be modified to directly generate UTF-8 instead.</p>
<p><b>Luit</b> is usually invoked transparently by the terminal emulator. For information about running <b>luit</b> from the command line, see EXAMPLES below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b></dt> 
<dd>Print <b>luit</b>'s version and quit.</dd> 
<dt><b>-alias</b><i> filename</i></dt> 
<dd>the locale alias file <br/> (default: unknown).</dd> 
<dt><b>-argv0</b><i> name</i></dt> 
<dd>Set the child's name (as passed in argv[0]).</dd> 
<dt><b>-c</b></dt> 
<dd>Function as a simple converter from standard input to standard output.</dd> 
<dt><b>-encoding</b><i> encoding</i></dt> 
<dd>Set up <b>luit</b> to use <i>encoding</i> rather than the current locale's encoding.</dd> 
<dt><b>-g0</b><i> charset</i></dt> 
<dd>Set the output charset initially selected in G0. The default depends on the locale, but is usually <b>ASCII</b>.</dd> 
<dt><b>-g1</b><i> charset</i></dt> 
<dd>Set the output charset initially selected in G1. The default depends on the locale.</dd> 
<dt><b>-g2</b><i> charset</i></dt> 
<dd>Set the output charset initially selected in G2. The default depends on the locale.</dd> 
<dt><b>-g3</b><i> charset</i></dt> 
<dd>Set the output charset initially selected in G3. The default depends on the locale.</dd> 
<dt><b>-gl</b><i> gn</i></dt> 
<dd>Set the initial assignment of GL in the output. The argument should be one of <b>g0</b>, <b>g1</b>, <b>g2</b> or <b>g3</b>. The default depends on the locale, but is usually <b>g0</b>.</dd> 
<dt><b>-gr</b><i> gk</i></dt> 
<dd>Set the initial assignment of GR in the output. The default depends on the locale, and is usually <b>g2</b> except for EUC locales, where it is <b>g1</b>.</dd> 
<dt><b>-h</b></dt> 
<dd>Display a usage and options message on the standard output and quit.</dd> 
<dt><b>-ilog</b><i> filename</i></dt> 
<dd>Log into <i>filename</i> all the bytes received from the child.</dd> 
<dt><b>-k7</b></dt> 
<dd>Generate seven-bit characters for keyboard input.</dd> 
<dt><b>-kg0</b><i> charset</i></dt> 
<dd>Set the input charset initially selected in G0. The default depends on the locale, but is usually <b>ASCII</b>.</dd> 
<dt><b>-kg1</b><i> charset</i></dt> 
<dd>Set the input charset initially selected in G1. The default depends on the locale.</dd> 
<dt><b>-kg2</b><i> charset</i></dt> 
<dd>Set the input charset initially selected in G2. The default depends on the locale.</dd> 
<dt><b>-kg3</b><i> charset</i></dt> 
<dd>Set the input charset initially selected in G3. The default depends on the locale.</dd> 
<dt><b>-kgl</b><i> gn</i></dt> 
<dd>Set the initial assignment of GL in the input. The argument should be one of <b>g0</b>, <b>g1</b>, <b>g2</b> or <b>g3</b>. The default depends on the locale, but is usually <b>g0</b>.</dd> 
<dt><b>-kgr</b><i> gk</i></dt> 
<dd>Set the initial assignment of GR in the input. The default depends on the locale, and is usually <b>g2</b> except for EUC locales, where it is <b>g1</b>.</dd> 
<dt><b>-kls</b></dt> 
<dd>Generate locking shifts (SO/SI) for keyboard input.</dd> 
<dt><b>+kss</b></dt> 
<dd>Disable generation of single-shifts for keyboard input.</dd> 
<dt><b>+kssgr</b></dt> 
<dd>Use GL codes after a single shift for keyboard input. By default, GR codes are generated after a single shift when generating eight-bit keyboard input.</dd> 
<dt><b>-list</b></dt> 
<dd>List the supported charsets and encodings, then quit. <b>Luit</b> uses its internal tables for this, which are based on the <i>fontenc</i> library.</dd> 
<dt><b>-list-builtin</b></dt> 
<dd>List the built-in encodings used as a fallback when data from <i>iconv</i> or <i>fontenc</i> is missing.</dd>
<dd>This option relies on <b>luit</b> being configured to use <i>iconv</i>, since the <i>fontenc</i> library does not supply a list of built-in encodings.</dd></dl>
<dl> 
<dt><b>-list-fontenc</b></dt> 
<dd>List the encodings provided by “.enc” files originally distributed with the <i>fontenc</i> library.</dd> 
<dt><b>-list-iconv</b></dt> 
<dd>List the encodings and locales supported by the <i>iconv</i> library. <b>Luit</b> adapts its internal tables of <i>fontenc</i> names to <i>iconv</i> encodings.</dd>
<dd>To make scripting simpler, <b>luit</b> ignores spaces, underscores and ASCII minus-signs (dash) embedded in the names. <b>Luit</b> also ignores case when matching charset and encoding names.</dd> 
 
<dd>This option lists only the encodings which are associated with the locales supported on the current operating system. The portable <i>iconv</i> application provides a list of its supported encodings with the <b>-l</b> option. Other implementations may provide similar functionality. There is no portable library call by which an application can obtain the same information.</dd></dl>
<dl> 
<dt><b>-olog</b><i> filename</i></dt> 
<dd>Log into <i>filename</i> all the bytes sent to the terminal emulator.</dd> 
<dt><b>+ols</b></dt> 
<dd>Disable interpretation of locking shifts in application output.</dd> 
<dt><b>+osl</b></dt> 
<dd>Disable interpretation of character set selection sequences in application output.</dd> 
<dt><b>+oss</b></dt> 
<dd>Disable interpretation of single shifts in application output.</dd> 
<dt><b>+ot</b></dt> 
<dd>Disable interpretation of all sequences and pass all sequences in application output to the terminal unchanged. This may lead to interesting results.</dd> 
<dt><b>-p</b></dt> 
<dd>In startup, establish a handshake between parent and child processes. This is needed for some older systems, e.g., to successfully copy the terminal settings to the pseudo-terminal.</dd> 
<dt><b>-prefer</b><i> list</i></dt> 
<dd>Set the lookup-order preference for character set information. The parameter is a comma-separated list of keywords. The default order (listing all keywords) is</dd>
<dd>fontenc,builtin,iconv,posix</dd><dd>The default order uses <b>fontenc</b> first because this allows <b>luit</b> to start more rapidly (about 0.1 seconds) than using <b>iconv</b> for complex encodings such as eucJP. However, you may find that the iconv implementation is more accurate or complete. In that case, you can use the <b>-show-iconv</b> option to obtain a text file which can be used as an encoding with the <b>fontenc</b> configuration.</dd> 
 
<dd>This option relies on <b>luit</b> being configured to use <i>iconv</i>, since the <i>fontenc</i> library does not provide this choice.</dd></dl>
<dl> 
<dt><b>-show-builtin</b><i> encoding</i></dt> 
<dd>Show a built-in encoding, e.g., from a “.enc” file using the “.enc” format.</dd>
<dd>This option relies on <b>luit</b> being configured to use <i>iconv</i>, since the <i>fontenc</i> library does not supply a list of built-in encodings.</dd></dl>
<dl> 
<dt><b>-show-fontenc</b><i> encoding</i></dt> 
<dd>Show a given encoding, e.g., from a “.enc” file using the “.enc” format. If <b>luit</b> is configured to use the <i>fontenc</i> library, it obtains the information using that library. Otherwise <b>luit</b> reads the file directly.</dd>
<dd>Some of <i>fontenc</i>'s encodings are built into the library. The <i>fontenc</i> library uses those in preference to an external file. Use the <b>-show-builtin</b> option to provide similar information when <b>luit</b> is configured to use <i>iconv</i>.</dd></dl>
<dl> 
<dt><b>-show-iconv</b><i> encoding</i></dt> 
<dd>Show a given encoding, using the “.enc” format. If <b>luit</b> is configured to use <i>iconv</i>, it obtains the information using that interface. If <i>iconv</i> cannot supply the information, <b>luit</b> may use a built-in table.</dd> 
<dt><b>-t</b></dt> 
<dd>Initialize <b>luit</b> using the locale and command-line options, but do not open a pty connection. This option is used for testing <b>luit</b>'s configuration. It will exit with success if no errors were detected. Repeat the <b>-t</b> option to cause warning messages to be treated as errors.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose. Repeating the option, e.g., “<b>-v -v</b>” makes it more verbose. <b>Luit</b> does not use <i>getopt</i>, so “<b>-vv</b>” does not work.</dd> 
<dt><b>-x</b></dt> 
<dd>Exit as soon as the child dies. This may cause <b>luit</b> to lose data at the end of the child's output.</dd> 
<dt><b>--</b></dt> 
<dd>End of options.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>Luit</b> uses these environment variables:</p>
<dl> 
<dt>FONT_ENCODINGS_DIRECTORY</dt> 
<dd>overrides the location of the “encodings.dir” file, which lists encodings in external “.enc” files.</dd> 
<dt>LC_ALL</dt> 
 
<dt>LC_CTYPE</dt> 
 
<dt>LANG</dt> 
<dd>During initialization, <b>luit</b> calls <b>setlocale</b> to check if the user's locale is supported by the operating system. If <b>setlocale</b> returns a failure, <b>luit</b> looks instead at these variables in succession to obtain any clues from the user's environment for locale preference.</dd> 
<dt>NCURSES_NO_UTF8_ACS</dt> 
<dd><b>Luit</b> sets this to tell ncurses to not rely upon VT100 SI/SO controls for line-drawing.</dd> 
<dt>SHELL</dt> 
<dd>This is normally set by shells other than the Bourne shell, as a convention. <b>Luit</b> will use this value (rather than the user's entry in /etc/passwd) to decide which shell to execute. If SHELL is not set, <b>luit</b> executes /bin/sh.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>unknown</b></dt> 
<dd>The file mapping locales to locale encodings.</dd>
</dl> <h2>BUGS</h2> <h3>Limitations</h3>
<p>None of this complexity should be necessary. Stateless UTF-8 throughout the system is the way to go.</p>
<p>Charsets with a non-trivial intermediary byte are not yet supported.</p>
<p>Selecting alternate sets of control characters is not supported and will never be.</p> <h3>Security</h3>
<p>On systems with SVR4 (“Unix-98”) ptys (Linux version 2.2 and later, SVR4), <b>luit</b> should be run as the invoking user.</p>
<p>On systems without SVR4 (“Unix-98”) ptys (notably BSD variants), running <b>luit</b> as an ordinary user will leave the tty world-writable; this is a security hole, and <b>luit</b> will generate a warning (but still accept to run). A possible solution is to make <b>luit</b> suid root; <b>luit</b> should drop privileges sufficiently early to make this safe. However, the startup code has not been exhaustively audited, and the author takes no responsibility for any resulting security issues.</p>
<p><b>Luit</b> will refuse to run if it is installed setuid and cannot safely drop privileges.</p> <h2>EXAMPLES</h2>
<p>The most typical use of <b>luit</b> is to adapt an instance of <b>XTerm</b> to the locale's encoding. Current versions of <b>XTerm</b> invoke <b>luit</b> automatically when it is needed. If you are using an older release of <b>XTerm</b>, or a different terminal emulator, you may invoke <b>luit</b> manually:</p>
<div>$ xterm -u8 -e luit</div>
<p>If you are running in a UTF-8 locale but need to access a remote machine that doesn't support UTF-8, <b>luit</b> can adapt the remote output to your terminal:</p>
<div>$ LC_ALL=fr_FR luit ssh legacy-machine</div>
<p><b>Luit</b> is also useful with applications that hard-wire an encoding that is different from the one normally used on the system or want to use legacy escape sequences for multilingual output. In particular, versions of <b>Emacs</b> that do not speak UTF-8 well can use <b>luit</b> for multilingual output:</p>
<div>$ luit -encoding 'ISO 8859-1' emacs -nw</div>
<p>And then, in <b>Emacs</b>,</p>
<div>M-x set-terminal-coding-system RET iso-2022-8bit-ss2 RET</div> <h2>AUTHORS</h2>
<p>Luit was written by Juliusz Chroboczek &lt;jch@pps.jussieu.fr&gt; for the XFree86 project.</p>
<p>Thomas E. Dickey has maintained <b>luit</b> for use by <b>xterm</b> since 2006.</p> <h2>SEE ALSO</h2>
<p>These are portable:</p>
<ul> <li>xterm(1),</li> <li>ncurses(3X).</li>
</ul>
<p>These are Linux-specific:</p>
<ul> <li>unicode(1),</li> <li>utf-8(1),</li> <li>charsets(1).</li>
</ul>
<p>These are particularly useful:</p>
<ul> <li> <pre><i>Character Code Structure and Extension Techniques (ISO 2022, ECMA-35)</i></pre> </li> <li> <pre><i>Control Functions for Coded Character Sets (ISO 6429, ECMA-48)</i></pre> </li> <li> <pre>http://czyborra.com/charsets/</pre> </li>
</ul>
