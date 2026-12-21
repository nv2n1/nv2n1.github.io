---

title: "agetty(8)"
name: "agetty"
section: "8"
letter: "a"
url: "/docs/linux/man/8-agetty/"
description: "agetty – alternative Linux getty"
---

<p>agetty – alternative Linux getty</p> <h2>SYNOPSIS</h2>
<pre><code>agetty [options] port [baud_rate...]
    [term]</code></pre><h2>DESCRIPTION</h2>
<p><b>agetty</b> opens a tty port, prompts for a login name and invokes the /bin/login command. It is normally invoked by <b><a href="/docs/linux/man/8-init/">init</a></b>(8).</p>
<p><b>agetty</b> has several <i>non-standard</i> features that are useful for hardwired and for dial-in lines:</p>

<p>•Adapts the tty settings to parity bits and to erase, kill, end-of-line and uppercase characters when it reads a login name. The program can handle 7-bit characters with even, odd, none or space parity, and 8-bit characters with no parity. The following special characters are recognized: Control-U (kill); DEL and backspace (erase); carriage return and line feed (end of line). See also the <b>--erase-chars</b> and <b>--kill-chars</b> options.</p>

<p>•Optionally deduces the baud rate from the CONNECT messages produced by Hayes(tm)-compatible modems.</p>

<p>•Optionally does not hang up when it is given an already opened line (useful for call-back applications).</p>

<p>•Optionally does not display the contents of the <i>/etc/issue</i> file.</p>

<p>•Optionally displays an alternative issue files or directories instead of <i>/etc/issue</i> or <i>/etc/issue.d</i>.</p>

<p>•Optionally does not ask for a login name.</p>

<p>•Optionally invokes a non-standard login program instead of <i>/bin/login</i>.</p>

<p>•Optionally turns on hardware flow control.</p>

<p>•Optionally forces the line to be local with no need for carrier detect.</p>
<p>This program does not use the <i>/etc/gettydefs</i> (System V) or <i>/etc/gettytab</i> (SunOS 4) files.</p> <h2>ARGUMENTS</h2>
<p><i>port</i></p>
<p>A path name relative to the <i>/dev</i> directory. If a &quot;-&quot; is specified, <b>agetty</b> assumes that its standard input is already connected to a tty port and that a connection to a remote user has already been established.</p><p>Under System V, a &quot;-&quot; <i>port</i> argument should be preceded by a &quot;--&quot;.</p> <p><i>baud_rate</i>,...</p>
<p>A comma-separated list of one or more baud rates. Each time <b>agetty</b> receives a BREAK character it advances through the list, which is treated as if it were circular.</p><p>Baud rates should be specified in descending order, so that the null character (Ctrl-@) can also be used for baud-rate switching.</p>
<p>This argument is optional and unnecessary for <b>virtual terminals</b>.</p>
<p>The default for <b>serial terminals</b> is keep the current baud rate (see <b>--keep-baud</b>) and if unsuccessful then default to '9600'.</p> <p><i>term</i></p>
<p>The value to be used for the <b>TERM</b> environment variable. This overrides whatever <b><a href="/docs/linux/man/1-init/">init</a></b>(1) may have set, and is inherited by login and the shell.</p><p>The default is 'vt100', or 'linux' for Linux on a virtual terminal, or 'hurd' for GNU Hurd on a virtual terminal.</p> <h2>OPTIONS</h2>
<p><b>-8</b>, <b>--8bits</b></p>
<p>Assume that the tty is 8-bit clean, hence disable parity detection.</p>
<p><b>-a</b>, <b>--autologin</b> <i>username</i></p>
<p>Automatically log in the specified user without asking for a username or password. Using this option causes an <b>-f</b> <i>username</i> option and argument to be added to the <b>/bin/login</b> command line. See <b>--login-options</b>, which can be used to modify this option’s behavior.</p><p>Note that <b>--autologin</b> may affect the way in which <b>getty</b> initializes the serial line, because on auto-login <b>agetty</b> does not read from the line and it has no opportunity optimize the line setting.</p> <p><b>-c</b>, <b>--noreset</b></p>
<p>Do not reset terminal cflags (control modes). See <b><a href="/docs/linux/man/3-termios/">termios</a></b>(3) for more details.</p>
<p><b>-E</b>, <b>--remote</b></p>
<p>Typically the <b><a href="/docs/linux/man/1-login/">login</a></b>(1) command is given a remote hostname when called by something such as <b>telnetd</b>(8). This option allows <b>agetty</b> to pass what it is using for a hostname to <b><a href="/docs/linux/man/1-login/">login</a></b>(1) for use in <b><a href="/docs/linux/man/5-utmp/">utmp</a></b>(5). See <b>--host</b>, <b><a href="/docs/linux/man/1-login/">login</a></b>(1), and <b><a href="/docs/linux/man/5-utmp/">utmp</a></b>(5).</p><p>If the <b>--host</b> <i>fakehost</i> option is given, then an <b>-h</b> <i>fakehost</i> option and argument are added to the <i>/bin/login</i> command line.</p>
<p>If the <b>--nohostname</b> option is given, then an <b>-H</b> option is added to the <b>/bin/login</b> command line.</p>
<p>See <b>--login-options</b>.</p> <p><b>-f</b>, <b>--issue-file</b> <i>path</i></p>
<p>Specifies a &quot;:&quot; delimited list of files and directories to be displayed instead of <i>/etc/issue</i> (or other). All specified files and directories are displayed, missing or empty files are silently ignored. If the specified path is a directory then display all files with <i>.issue</i> file extension in version-sort order from the directory. This allows custom messages to be displayed on different terminals. The <b>--noissue</b> option will override this option.</p>
<p><b>--show-issue</b></p>
<p>Display the current issue file (or other) on the current terminal and exit. Use this option to review the current setting, it is not designed for any other purpose. Note that output may use some default or incomplete information as proper output depends on terminal and <b>agetty</b> command line.</p>
<p><b>-h, --flow-control</b></p>
<p>Enable hardware (RTS/CTS) flow control. It is left up to the application to disable software (XON/XOFF) flow protocol where appropriate.</p>
<p><b>-H</b>, <b>--host</b> <i>fakehost</i></p>
<p>Write the specified <i>fakehost</i> into the utmp file. Normally, no login host is given, since <b>agetty</b> is used for local hardwired connections and consoles. However, this option can be useful for identifying terminal concentrators and the like.</p>
<p><b>-i</b>, <b>--noissue</b></p>
<p>Do not display the contents of <i>/etc/issue</i> (or other) before writing the login prompt. Terminals or communications hardware may become confused when receiving lots of text at the wrong baud rate; dial-up scripts may fail if the login prompt is preceded by too much text.</p>
<p><b>-I</b>, <b>--init-string</b> <i>initstring</i></p>
<p>Set an initial string to be sent to the tty or modem before sending anything else. This may be used to initialize a modem. Non-printable characters may be sent by writing their octal code preceded by a backslash (\). For example, to send a linefeed character (ASCII 10, octal 012), write \12.</p>
<p><b>-J</b>, <b>--noclear</b></p>
<p>Do not clear the screen before prompting for the login name. By default the screen is cleared.</p>
<p><b>-l</b>, <b>--login-program</b> <i>login_program</i></p>
<p>Invoke the specified <i>login_program</i> instead of /bin/login. This allows the use of a non-standard login program. Such a program could, for example, ask for a dial-up password or use a different password file. See <b>--login-options</b>.</p>
<p><b>-L</b>, <b>--local-line</b>[<b>=</b><i>mode</i>]</p>
<p>Control the CLOCAL line flag. The optional <i>mode</i> argument is <b>auto</b>, <b>always</b> or <b>never</b>. If the <i>mode</i> argument is omitted, then the default is <b>always</b>. If the <b>--local-line</b> option is not given at all, then the default is <b>auto</b>.</p><p><i>always</i></p>
<p>Forces the line to be a local line with no need for carrier detect. This can be useful when you have a locally attached terminal where the serial line does not set the carrier-detect signal.</p>
<p><i>never</i></p>
<p>Explicitly clears the CLOCAL flag from the line setting and the carrier-detect signal is expected on the line.</p>
<p><i>auto</i></p>
<p>The <b>agetty</b> default. Does not modify the CLOCAL setting and follows the setting enabled by the kernel.</p> <p><b>-m</b>, <b>--extract-baud</b></p>
<p>Try to extract the baud rate from the CONNECT status message produced by Hayes(tm)-compatible modems. These status messages are of the form: &quot;&lt;junk&gt;&lt;speed&gt;&lt;junk&gt;&quot;. <b>agetty</b> assumes that the modem emits its status message at the same speed as specified with (the first) <i>baud_rate</i> value on the command line.</p><p>Since the <b>--extract-baud</b> feature may fail on heavily-loaded systems, you still should enable BREAK processing by enumerating all expected baud rates on the command line.</p> <p><b>--list-speeds</b></p>
<p>Display supported baud rates. These are determined at compilation time.</p>
<p><b>-n</b>, <b>--skip-login</b></p>
<p>Do not prompt the user for a login name. This can be used in connection with the <b>--login-program</b> option to invoke a non-standard login process such as a BBS system. Note that with the <b>--skip-login</b> option, <b>agetty</b> gets no input from the user who logs in and therefore will not be able to figure out parity, character size, and newline processing of the connection. It defaults to space parity, 7 bit characters, and ASCII CR (13) end-of-line character. Beware that the program that <b>agetty</b> starts (usually /bin/login) is run as root.</p>
<p><b>-N</b>, <b>--nonewline</b></p>
<p>Do not print a newline before writing out <i>/etc/issue</i>.</p>
<p><b>-o</b>, <b>--login-options</b> <i>login_options</i></p>
<p>Options and arguments that are passed to <b><a href="/docs/linux/man/1-login/">login</a></b>(1). Where \u is replaced by the login name. For example:</p><p><b>--login-options '-h darkstar -- \u'</b></p>
<p>See <b>--autologin</b>, <b>--login-program</b> and <b>--remote</b>.</p>
<p>Please read the <b>SECURITY NOTICE</b> below before using this option.</p> <p><b>-p</b>, <b>--login-pause</b></p>
<p>Wait for any key before dropping to the login prompt. Can be combined with <b>--autologin</b> to save memory by lazily spawning shells.</p>
<p><b>-r</b>, <b>--chroot</b> <i>directory</i></p>
<p>Change root to the specified directory.</p>
<p><b>-R</b>, <b>--hangup</b></p>
<p>Call <b><a href="/docs/linux/man/2-vhangup/">vhangup</a></b>(2) to do a virtual hangup of the specified terminal.</p>
<p><b>-s</b>, <b>--keep-baud</b></p>
<p>Try to keep the existing baud rate. The baud rates from the command line are used when <b>agetty</b> receives a BREAK character. If another baud rates specified then the original baud rate is also saved to the end of the wanted baud rates list. This can be used to return to the original baud rate after unexpected BREAKs.</p>
<p><b>-t</b>, <b>--timeout</b> <i>timeout</i></p>
<p>Terminate if no user name could be read within <i>timeout</i> seconds. Use of this option with hardwired terminal lines is not recommended.</p>
<p><b>-U</b>, <b>--detect-case</b></p>
<p>Turn on support for detecting an uppercase-only terminal. This setting will detect a login name containing only capitals as indicating an uppercase-only terminal and turn on some upper-to-lower case conversions. Note that this has no support for any Unicode characters.</p>
<p><b>-w</b>, <b>--wait-cr</b></p>
<p>Wait for the user or the modem to send a carriage-return or a linefeed character before sending the <i>/etc/issue</i> file (or others) and the login prompt. This is useful with the <b>--init-string</b> option.</p>
<p><b>--nohints</b></p>
<p>Do not print hints about Num, Caps and Scroll Locks.</p>
<p><b>--nohostname</b></p>
<p>By default the hostname will be printed. With this option enabled, no hostname at all will be shown. This setting is also possible to able by LOGIN_PLAIN_PROMPT option in the <i>/etc/login.defs</i> configuration file (see below for more details).</p>
<p><b>--long-hostname</b></p>
<p>By default the hostname is only printed until the first dot. With this option enabled, the fully qualified hostname by <b>gethostname</b>(3P) or (if not found) by <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3) is shown.</p>
<p><b>--erase-chars</b> <i>string</i></p>
<p>This option specifies additional characters that should be interpreted as a backspace (&quot;ignore the previous character&quot;) when the user types the login name. The default additional 'erase' has been '#', but since util-linux 2.23 no additional erase characters are enabled by default.</p>
<p><b>--kill-chars</b> <i>string</i></p>
<p>This option specifies additional characters that should be interpreted as a kill (&quot;ignore all previous characters&quot;) when the user types the login name. The default additional 'kill' has been '@', but since util-linux 2.23 no additional kill characters are enabled by default.</p>
<p><b>--chdir</b> <i>directory</i></p>
<p>Change directory before the login.</p>
<p><b>--delay</b> <i>number</i></p>
<p>Sleep seconds before open tty.</p>
<p><b>--nice</b> <i>number</i></p>
<p>Run login with this priority.</p>
<p><b>--reload</b></p>
<p>Ask all running <b>agetty</b> instances to reload and update their displayed prompts, if the user has not yet commenced logging in. After doing so the command will exit. This feature might be unsupported on systems without Linux <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7).</p>
<p><b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>--version</b></p>
<p>Display version and exit.</p> <h2>CONFIG FILE ITEMS</h2>
<p><b>agetty</b> reads the <i>/etc/login.defs</i> configuration file (see <b>login.defs</b>(5)). Note that the configuration file could be distributed with another package (usually shadow-utils). The following configuration items are relevant for <b>agetty</b>:</p>
<p><b>LOGIN_PLAIN_PROMPT</b> (boolean)</p>
<p>Tell <b>agetty</b> that printing the hostname should be suppressed in the login: prompt. This is an alternative to the <b>--nohostname</b> command line option. The default value is <i>no</i>.</p> <h2>EXAMPLE</h2>
<p>This section shows examples for the process field of an entry in the <i>/etc/inittab</i> file. You’ll have to prepend appropriate values for the other fields. See <b><a href="/docs/linux/man/5-inittab/">inittab</a></b>(5) for more details.</p>
<p>For a hardwired line or a console tty:</p> <p><b>/sbin/agetty 9600 ttyS1</b> <br/>
</p> <p>For a directly connected terminal without proper carrier-detect wiring (try this if your terminal just sleeps instead of giving you a password: prompt):</p> <p><b>/sbin/agetty --local-line 9600 ttyS1 vt100</b> <br/>
</p> <p>For an old-style dial-in line with a 9600/2400/1200 baud modem:</p> <p><b>/sbin/agetty --extract-baud --timeout 60 ttyS1 9600,2400,1200</b> <br/>
</p> <p>For a Hayes modem with a fixed 115200 bps interface to the machine (the example init string turns off modem echo and result codes, makes modem/computer DCD track modem/modem DCD, makes a DTR drop cause a disconnection, and turns on auto-answer after 1 ring):</p> <p><b>/sbin/agetty --wait-cr --init-string 'ATE0Q1&amp;D2&amp;C1S0=1\015' 115200 ttyS1</b> <br/>
</p> <h2>SECURITY NOTICE</h2>
<p>If you use the <b>--login-program</b> and <b>--login-options</b> options, be aware that a malicious user may try to enter lognames with embedded options, which then get passed to the used login program. <b>agetty</b> does check for a leading &quot;-&quot; and makes sure the logname gets passed as one parameter (so embedded spaces will not create yet another parameter), but depending on how the login binary parses the command line that might not be sufficient. Check that the used login program cannot be abused this way.</p>
<p>Some programs use &quot;--&quot; to indicate that the rest of the command line should not be interpreted as options. Use this feature if available by passing &quot;--&quot; before the username gets passed by \u.</p> <h2>ISSUE FILES</h2>
<p>The default issue file is <i>/etc/issue</i>. If the file exists, then <b>agetty</b> also checks for <i>/etc/issue.d</i> directory. The directory is optional extension to the default issue file and content of the directory is printed after <i>/etc/issue</i> content. If the <i>/etc/issue</i> does not exist, then the directory is ignored. All files <b>with .issue extension</b> from the directory are printed in version-sort order. The directory can be used to maintain 3rd-party messages independently on the primary system <i>/etc/issue</i> file.</p>
<p>Since version 2.35, additional locations for the issue file and directory are supported. <b>agetty</b> checks for the files <i>/run/issue</i> and <i>/run/issue.d</i>, and then for <i>/usr/lib/issue</i> and <i>/usr/lib/issue.d</i>. The directory <i>/etc</i> is expected for host-specific configuration, <i>/run</i> is expected for generated content, and <i>/usr/lib</i> is used for static configuration maintained by the distribution.</p>
<p>Note that in versions 2.35 to 2.40, the additional locations were only read if the default <i>/etc/issue</i> file did not exist. However, since version 2.41, the additional locations are always read, regardless of the existence of the <i>/etc/issue</i> file. This change allows for the generation of issue files by default.</p>
<p>The default paths may be completely overridden by the <b>--issue-file</b> option. In this case the specified path has to be a file or directory and all the default issue file and directory locations are ignored.</p>
<p>The issue file feature can be completely disabled by <b>--noissue</b> option.</p>
<p>It is possible to review the current issue file by <b>agetty --show-issue</b> on the current terminal.</p>
<p>The issue files may contain certain escape codes to display the system name, date, time et cetera. All escape codes consist of a backslash (\) immediately followed by one of the characters listed below.</p>
<p>4 or 4{<i>interface</i>}</p>
<p>Insert the IPv4 address of the specified network interface (for example: \4{eth0}). If the <i>interface</i> argument is not specified, then select the first fully configured (UP, non-LOCALBACK, RUNNING) interface. If no configured interface is found, fall back to the IP address of the machine’s hostname.</p>
<p>6 or 6{<i>interface</i>}</p>
<p>The same as \4 but for IPv6.</p>
<p>a</p>
<p>Insert list of &quot;good&quot; IP addresses for all interfaces. It prints best candidates for remote login IP addresses: global and site addresses; if not available, temporary address with the longest lifetime, if not available, link address. Note that link addresses are printed with local interface name, but they has to be done with the interface name on the machine where they will be used.</p>
<p>A</p>
<p>Insert list of all IP addresses for all interfaces.</p>
<p>b</p>
<p>Insert the baudrate of the current line.</p>
<p>d</p>
<p>Insert the current date.</p>
<p>e or e{<i>name</i>}</p>
<p>Translate the human-readable <i>name</i> to an escape sequence and insert it (for example: \e{red}Alert text.\e{reset}). If the <i>name</i> argument is not specified, then insert \033. The currently supported names are: black, blink, blue, bold, brown, cyan, darkgray, gray, green, halfbright, lightblue, lightcyan, lightgray, lightgreen, lightmagenta, lightred, magenta, red, reset, reverse, yellow and white. All unknown names are silently ignored.</p>
<p>s</p>
<p>Insert the system name (the name of the operating system). Same as 'uname -s'. See also the \S escape code.</p>
<p>S or S{VARIABLE}</p>
<p>Insert the VARIABLE data from <i>/etc/os-release</i>. If this file does not exist then fall back to <i>/usr/lib/os-release</i>. If the VARIABLE argument is not specified, then use PRETTY_NAME from the file or the system name (see \s). This escape code can be used to keep <i>/etc/issue</i> distribution and release independent. Note that \S{ANSI_COLOR} is converted to the real terminal escape sequence.</p>
<p>l</p>
<p>Insert the name of the current tty line.</p>
<p>m</p>
<p>Insert the architecture identifier of the machine. Same as <b>uname -m</b>.</p>
<p>n</p>
<p>Insert the nodename of the machine, also known as the hostname. Same as <b>uname -n</b>.</p>
<p>o</p>
<p>Insert the NIS domainname of the machine. Same as <b>hostname -d</b>.</p>
<p>O</p>
<p>Insert the DNS domainname of the machine.</p>
<p>r</p>
<p>Insert the release number of the OS. Same as <b>uname -r</b>.</p>
<p>t</p>
<p>Insert the current time.</p>
<p>u</p>
<p>Insert the number of current users logged in.</p>
<p>U</p>
<p>Insert the string &quot;1 user&quot; or &quot;&lt;n&gt; users&quot; where &lt;n&gt; is the number of current users logged in.</p>
<p>v</p>
<p>Insert the version of the OS, that is, the build-date and such.</p>
<p>An example. On my system, the following <i>/etc/issue</i> file:</p>
 <pre>This is \n.\o (\s \m \r) \t</pre> <p>displays as:</p>
 <pre>This is thingol.orcan.dk (Linux i386 1.1.9) 18:29:30</pre> <h2>FILES</h2>
<p><i>/var/run/utmp</i></p>
<p>the system status file.</p>
<p><i>/etc/issue</i></p>
<p>printed before the login prompt.</p>
<p><i>/etc/os-release /usr/lib/os-release</i></p>
<p>operating system identification data.</p>
<p><i>/dev/console</i></p>
<p>problem reports (if <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) is not used).</p>
<p><i>/etc/inittab</i></p>
<p><b><a href="/docs/linux/man/8-init/">init</a></b>(8) configuration file for SysV-style init daemon.</p> <h2>CREDENTIALS</h2>
<p><b>agetty</b> supports configuration via systemd credentials (see <i></i> &lt;https://systemd.io/CREDENTIALS/&gt;). <b>agetty</b> reads the following systemd credentials:</p>
<p><b>agetty.autologin</b> (string)</p>
<p>If set, configures <b>agetty</b> to automatically log in the specified user without asking for a username or password, similarly to the <b>--autologin</b> option.</p> <h2>BUGS</h2>
<p>The baud-rate detection feature (the <b>--extract-baud</b> option) requires that <b>agetty</b> be scheduled soon enough after completion of a dial-in call (within 30 ms with modems that talk at 2400 baud). For robustness, always use the <b>--extract-baud</b> option in combination with a multiple baud rate command-line argument, so that BREAK processing is enabled.</p>
<p>The text in the <i>/etc/issue</i> file (or other) and the login prompt are always output with 7-bit characters and space parity.</p>
<p>The baud-rate detection feature (the <b>--extract-baud</b> option) requires that the modem emits its status message <i>after</i> raising the DCD line.</p> <h2>DIAGNOSTICS</h2>
<p>Depending on how the program was configured, all diagnostics are written to the console device or reported via the <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) facility. Error messages are produced if the <i>port</i> argument does not specify a terminal device; if there is no utmp entry for the current process (System V only); and so on.</p> <h2>AUTHORS</h2>
<p><i>Werner Fink</i> &lt;werner@suse.de&gt;, <i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p>
<p>The original <b>agetty</b> for serial terminals was written by <i>W.Z. Venema</i> &lt;wietse@wzv.win.tue.nl&gt; and ported to Linux by <i>Peter Orbaek</i> &lt;poe@daimi.aau.dk&gt;.</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>agetty</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
