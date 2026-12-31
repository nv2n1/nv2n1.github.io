---

title: "procenv(1)"
name: "procenv"
section: "1"
letter: "p"
url: "/docs/linux/man/1-procenv/"
description: "procenv – display process environment details"
---

<p>procenv – display process environment details</p> <h2>SYNOPSIS</h2>
<pre><code>procenv [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>Display details of the process environment in a parseable format.</p> <h2>OPTIONS</h2>
<p>Options shown with a bracketed asterisk '(*)' are non-display options and must preceed any other (display) options.</p>

<dl> 
<dt><b>-a</b>, <b>--meta</b></dt> 
<dd>Display meta details.</dd> 
<dt><b>-A</b>, <b>--arguments</b></dt> 
<dd>Display program arguments.</dd> 
<dt><b>-b</b>, <b>--libs</b></dt> 
<dd>Display details of linked libraries. See <b><a href="/docs/linux/man/3-dl_iterate_phdr/">dl_iterate_phdr</a></b>(3)<b></b>.</dd> 
<dt><b>-B</b>, <b>--libc</b></dt> 
<dd>Display standard library details. See <b><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></b>(7)<b></b> (Linux).</dd> 
<dt><b>-c</b>, <b>--cgroups</b></dt> 
<dd>Display cgroup details (Linux only). See <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)<b></b>.</dd> 
<dt><b>-C</b>, <b>--cpu</b></dt> 
<dd>Display CPU and scheduler details. See <b>kvm_getprocs</b>(3)<b></b> (BSD), <b><a href="/docs/linux/man/3-pthread_getaffinity_np/">pthread_getaffinity_np</a></b>(3)<b>, </b> <b><a href="/docs/linux/man/3-sched_getcpu/">sched_getcpu</a></b>(3)<b></b> (Linux)<b></b>.</dd> 
<dt><b>--crumb-separator=</b><i>str</i> (*)</dt> 
<dd>Specify string <i>str</i> as alternate delimiter for crumb format output (default=':').</dd> 
<dt><b>-d</b>, <b>--compiler</b></dt> 
<dd>Display compiler details. See <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1)<b></b>, <b><a href="/docs/linux/man/1-cc/">cc</a></b>(1)<b></b> and <b><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></b>(7)<b></b> (Linux).</dd> 
<dt><b>-e</b>, <b>--environment</b></dt> 
<dd>Display environment variables. See <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7)<b></b>.</dd> 
<dt><b>-E</b>, <b>--semaphores</b></dt> 
<dd>Display semaphore details (not queryable on BSD). See <b><a href="/docs/linux/man/2-semctl/">semctl</a></b>(2)<b></b>.</dd> 
<dt><b>--exec</b> (*)</dt> 
<dd>Treat non-option arguments as program to execute after running <b>procenv</b>. See <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3)<b></b>.</dd> 
<dt><b>-f</b>, <b>--fds</b></dt> 
<dd>Display file descriptor details. Under FreeBSD, file descriptor capabilities will also be displayed assuming the kernel has Capsicum support. See <b>cap_getmode</b>(2)<b></b> (BSD)<b></b>, <b>cap_rights_get</b>(2)<b></b> (BSD)<b></b>, <b>cap_rights_is_set</b>(3)<b></b> (BSD)<b></b>, <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)<b></b>, <b>isatty</b>(5)<b></b>.</dd> 
<dt><b>-F</b>, <b>--namespaces</b></dt> 
<dd>Display namespace details (Linux only). See <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)<b></b>.</dd> 
<dt><b>--file=</b><i>FILE</i> (*)</dt> 
<dd>Send output to file <i>FILE</i> (implies <b>--output=file</b>).</dd> 
<dt><b>--file-append</b> (*)</dt> 
<dd>If <b>--file</b> is specifed, append to it rather than overwriting it.</dd> 
<dt><b>--format=</b><i>FORMAT</i> (*)</dt> 
<dd>Specify output format. <i>FORMAT</i> may be one of:</dd>
</dl> <ul> <li><i>crumb</i> (&quot;breadcrumbs&quot;).</li> <li><i>json</i> (JavaScript Object Notation).</li> <li><i>text</i> (plain ASCII text) [default].</li> <li><i>xml</i> (Extensible Markup Language).</li>
</ul> <dl> 
<dt><b>-g</b>, <b>--sizeof</b></dt> 
<dd>Display sizes of data types.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>This help text.</dd> 
<dt><b>-i</b>, <b>--misc</b></dt> 
<dd>Display miscellaneous details. See <b>umask</b>(P)<b></b>, <b><a href="/docs/linux/man/3-getcwd/">getcwd</a></b>(3)<b></b>, <b><a href="/docs/linux/man/2-personality/">personality</a></b>(2)<b></b> (Linux), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)<b></b>, <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2)<b></b>, <b>aa_getcon</b>(2)<b></b> (Linux), <b><a href="/docs/linux/man/3-getpidcon/">getpidcon</a></b>(3)<b></b> (Linux), <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3)<b></b>, <b>kvm_getprocs</b>(3)<b></b> (BSD), <b><a href="/docs/linux/man/2-getpriority/">getpriority</a></b>(2)<b></b>.</dd> 
<dt><b>--indent</b> (*)</dt> 
<dd>Number of indent characters to use for each indent (default=2).</dd> 
<dt><b>--indent-char=</b><i>c</i> (*)</dt> 
<dd>Use character <i>c</i> for indenting (default=' ' (space)).</dd> 
<dt><b>-j</b>, <b>--uname</b></dt> 
<dd>Display uname details. See <b><a href="/docs/linux/man/2-uname/">uname</a></b>(2)<b></b>.</dd> 
<dt><b>-k</b>, <b>--clocks</b></dt> 
<dd>Display clock details. See <b><a href="/docs/linux/man/2-clock_getres/">clock_getres</a></b>(2)<b></b>.</dd> 
<dt><b>-l</b>, <b>--limits</b></dt> 
<dd>Display limits. See <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2)<b></b>.</dd> 
<dt><b>-L</b>, <b>--locale</b></dt> 
<dd>Display locale details. See <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3)<b></b> and <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7)<b></b>.</dd> 
<dt><b>-m</b>, <b>--mounts</b></dt> 
<dd>Display mount details. See <b><a href="/docs/linux/man/3-getmntent/">getmntent</a></b>(3)<b></b> and <b><a href="/docs/linux/man/2-statfs/">statfs</a></b>(2)<b></b> (Linux), and <b>getmntinfo</b>(3)<b></b> (BSD).</dd> 
<dt><b>-M</b>, <b>--message-queues</b></dt> 
<dd>Display message queue details (not queryable on BSD). See <b><a href="/docs/linux/man/2-msgctl/">msgctl</a></b>(2)<b></b>.</dd> 
<dt><b>-n</b>, <b>--confstr</b></dt> 
<dd>Display confstr details. See <b>confstr</b>(5)<b></b>.</dd> 
<dt><b>-N</b>, <b>--network</b></dt> 
<dd>Display network details. See <b><a href="/docs/linux/man/3-getifaddrs/">getifaddrs</a></b>(3)<b></b>, <b><a href="/docs/linux/man/3-getnameinfo/">getnameinfo</a></b>(3)<b></b>, <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)<b></b>, <b><a href="/docs/linux/man/7-netdevice/">netdevice</a></b>(7)<b></b>, and <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2)<b> (Linux)</b>.</dd> 
<dt><b>-o</b>, <b>--oom</b></dt> 
<dd>Display out-of-memory manager details (Linux only). See <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)<b></b>.</dd> 
<dt><b>--output=</b><i>TYPE</i> (*)</dt> 
<dd>Send output to alternative location. <i>TYPE</i> can be one of:</dd>
</dl> <ul> <li><i>file</i> (send output to a file).</li> <li><i>stderr</i> (write to standard error).</li> <li><i>stdout</i> (write to standard output (default)).</li> <li><i>syslog</i> (write to the system log file).</li> <li><i>terminal</i> (write to terminal).</li>
</ul> <dl> 
<dt><b>-p</b>, <b>--process</b></dt> 
<dd>Display process details. See <b><a href="/docs/linux/man/2-getpid/">getpid</a></b>(2)<b></b>, <b><a href="/docs/linux/man/2-getppid/">getppid</a></b>(2)<b></b>, <b><a href="/docs/linux/man/2-getresuid/">getresuid</a></b>(2)<b></b>, <b><a href="/docs/linux/man/2-getresgid/">getresgid</a></b>(2)<b></b>, <b><a href="/docs/linux/man/2-getuid/">getuid</a></b>(2)<b></b>, <b><a href="/docs/linux/man/2-geteuid/">geteuid</a></b>(2)<b></b>, <b><a href="/docs/linux/man/2-getgid/">getgid</a></b>(2)<b></b>, <b><a href="/docs/linux/man/2-getegid/">getegid</a></b>(2)<b></b>, <b><a href="/docs/linux/man/2-getsid/">getsid</a></b>(2)<b></b>, <b><a href="/docs/linux/man/3-getlogin/">getlogin</a></b>(3)<b></b>, <b><a href="/docs/linux/man/2-getpgrp/">getpgrp</a></b>(2)<b></b>, <b><a href="/docs/linux/man/3-ctermid/">ctermid</a></b>(3)<b></b>, <b><a href="/docs/linux/man/3-tcgetpgrp/">tcgetpgrp</a></b>(3)<b></b>, <b><a href="/docs/linux/man/3-tcgetsid/">tcgetsid</a></b>(3)<b></b>, <b><a href="/docs/linux/man/3-getpwuid/">getpwuid</a></b>(3)<b></b> and <b><a href="/docs/linux/man/2-getgroups/">getgroups</a></b>(2)<b></b>.</dd> 
<dt><b>-P</b>, <b>--platform</b></dt> 
<dd>Display platform details.</dd> 
<dt><b>-q</b>, <b>--time</b></dt> 
<dd>Display time details. See <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2)<b></b>, <b><a href="/docs/linux/man/3-localtime/">localtime</a></b>(3)<b></b> and <b><a href="/docs/linux/man/3-asctime/">asctime</a></b>(3)<b></b>.</dd> 
<dt><b>-r</b>, <b>--ranges</b></dt> 
<dd>Display range of data types. See <b>limits.h</b>(P)<b></b>.</dd> 
<dt><b>-s</b>, <b>--signals</b></dt> 
<dd>Display signal details. See <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2)<b></b>.</dd> 
<dt><b>-S</b>, <b>--shared-memory</b></dt> 
<dd>Display shared memory details (not queryable on BSD). See <b><a href="/docs/linux/man/2-shmctl/">shmctl</a></b>(2)<b></b>.</dd> 
<dt><b>--separator=</b><i>str</i> (*)</dt> 
<dd>Specify string <i>str</i> as alternate delimiter for text format output (default=': ').</dd> 
<dt><b>-t</b>, <b>--tty</b></dt> 
<dd>Display terminal details. On Linux, will also show if any attributes are locked when running as <i>root</i>. See <b><a href="/docs/linux/man/3-tcgetattr/">tcgetattr</a></b>(3)<b></b> and <b></b> <b><a href="/docs/linux/man/4-tty_ioctl/">tty_ioctl</a></b>(4)<b></b> (Linux).</dd> 
<dt><b>-T</b>, <b>--threads</b></dt> 
<dd>Display thread details. See <b><a href="/docs/linux/man/3-pthread_attr_getstacksize/">pthread_attr_getstacksize</a></b>(3)<b></b>, <b><a href="/docs/linux/man/3-pthread_attr_getstacksize/">pthread_attr_getstacksize</a></b>(3)<b></b> and <b><a href="/docs/linux/man/3-pthread_attr_getguardsize/">pthread_attr_getguardsize</a></b>(3)<b></b>.</dd> 
<dt><b>-u</b>, <b>--stat</b></dt> 
<dd>Display stat details. See <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2)<b></b>.</dd> 
<dt><b>-U</b>, <b>--rusage</b></dt> 
<dd>Display rusage details. See <b><a href="/docs/linux/man/2-getrusage/">getrusage</a></b>(2)<b></b>.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display version details.</dd> 
<dt><b>-w</b>, <b>--capabilities</b></dt> 
<dd>Display Linux capability details. For FreeBSD file descriptor capabilities, see <b>--file-descriptors</b>. See <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2)<b></b> (Linux)<b></b>, <b><a href="/docs/linux/man/3-libcap/">libcap</a></b>(3)<b></b> (Linux)<b></b>.</dd> 
<dt><b>-x</b>, <b>--pathconf</b></dt> 
<dd>Display pathconf details. See <b><a href="/docs/linux/man/3-pathconf/">pathconf</a></b>(3)<b></b>.</dd> 
<dt><b>-y</b>, <b>--sysconf</b></dt> 
<dd>Display sysconf details. See <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3)<b></b> and <b><a href="/docs/linux/man/7-posixoptions/">posixoptions</a></b>(7)<b></b> (Linux).</dd> 
<dt><b>-Y</b>, <b>--memory</b></dt> 
<dd>Display memory details. See <b><a href="/docs/linux/man/2-getpagesize/">getpagesize</a></b>(2)<b></b>, <b><a href="/docs/linux/man/3-numa/">numa</a></b>(3)<b></b> (Linux) and <b><a href="/docs/linux/man/7-numa/">numa</a></b>(7)<b></b> (Linux).</dd> 
<dt><b>-z</b>, <b>--timezone</b></dt> 
<dd>Display timezone details. See <b><a href="/docs/linux/man/3-tzset/">tzset</a></b>(3)<b></b>.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables may be used as aliases to their command-line counterparts:</p>
<dl> 
<dt><b>PROCENV_CRUMB_SEPARATOR</b></dt> 
<dd>Alternative to <b>--crumb-separator</b>.</dd> 
<dt><b>PROCENV_EXEC</b></dt> 
<dd>Alternative to <b>--exec</b>.</dd> 
<dt><b>PROCENV_FILE</b></dt> 
<dd>Alternative to <b>--file</b>.</dd> 
<dt><b>PROCENV_FILE_APPEND</b></dt> 
<dd>Alternative to <b>--file-append</b>.</dd> 
<dt><b>PROCENV_FORMAT</b></dt> 
<dd>Alternative to <b>--format</b>.</dd> 
<dt><b>PROCENV_INDENT</b></dt> 
<dd>Alternative to <b>--indent</b>.</dd> 
<dt><b>PROCENV_INDENT_CHAR</b></dt> 
<dd>Alternative to <b>--indent-char</b>.</dd> 
<dt><b>PROCENV_SEPARATOR</b></dt> 
<dd>Alternative to <b>--separator</b>.</dd> 
<dt><b>PROCENV_OUTPUT</b></dt> 
<dd>Alternative to <b>--output</b>.</dd>
</dl> <h2>NOTES</h2>
<ul> <li>Options are considered in order, so <b>--output</b> should precede any other option.</li> <li>If no display option is specified, all details are displayed.</li> <li>Only one display option may be specified.</li> <li>Command-line options take priority over environment variables.</li> <li>All values for <b>--indent-char</b> are literal except '\t' which can be used to specify a tab character. The same is true for <b>--separator-char</b> and <b>--crumb-separator</b> but only if it is the first character specified.</li> <li>Specifying a visible indent-char is only (vaguely) meaningful for text output.</li> <li>If <b>--exec</b> is specified, atleast one non-option argument must also be specified.</li> <li>Any long option name may be shortened as long as it remains unique.</li> <li>The <i>crumb</i> output format is designed for easy parsing: it displays the data in a flattened format with each value on a separate line preceded by all appropriate headings which are separated by the current separator.</li> <li>The <b>--message-queues</b>, <b>--semaphores</b> and <b>--shared-memory</b> options are not available on BSD since although the values are queryable, there is no documented method to do so.  </li>
</ul> <h2>EXAMPLES</h2>
<pre> # Show limits
 procenv -l
 # Send compiler information to syslog (note the order of the options).
 procenv --output=syslog --compiler
 # Write compiler details direct to the terminal
 procenv --output=terminal --compiler
 # Run a command ('mycmd --arg1 --foo=bar') without creating a new
 # process, but have procenv run first and log its output to a
 # regular file.
 exec procenv --file=/tmp/procenv.log --exec -- mycmd --arg1 --foo=bar
 # The following kernel command-line snippet will cause procenv to
 # write output to first serial tty device and then execute init(8)
 # in debug mode to allow early boot environment to be examined.
 init=/usr/bin/procenv PROCENV_FILE=/dev/ttyS0 PROCENV_EXEC=&quot;/sbin/init --debug&quot;
 # Display all data in JSON format using an indent of 4 spaces
 procenv --format=json --indent=4
 # Display all data in XML format using tabs for indents
 procenv --format=xml --indent-char=&quot;\t&quot;
 # Display signal details in XML format
 procenv --format=xml --signals
 # Display resource limits in easily-parseable format
 procenv --format=crumb --limits
 # Produce output suitable for importing into a spreadsheet
 procenv --format=crumb --crumb-separator=',' --separator=',' --limits
 # Produce stylised output
 procenv --format=crumb --crumb-separator=' → ' --separator='='
</pre><h2>LIMITATIONS</h2>
<ul> <li>Spaces within the value of <b>PROCENV_EXEC</b> are treated as delimiters meaning that any spaces within a string argument for example will result in incorrect behaviour.</li> <li>The separator character must be chosen carefully since no check is performed on the data to see if <i>it itself</i> contains instances of the separator character.</li>
</ul> <h2>AUTHORS</h2>
<p>Written by James Hunt &lt;<b>jamesodhunt@ubuntu.com</b>&gt; and Kees Cook &lt;<b>kees@ubuntu.com</b>&gt;<b></b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2012-2016 James Hunt &lt;<b>jamesodhunt@ubuntu.com</b>&gt; and Kees Cook &lt;<b>kees@ubuntu.com</b>&gt;<b></b>. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>LICENSE</h2>
<p>GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)<b></b> (Linux), <b>capsicum</b>(4)<b></b> (BSD)<b></b>, <b><a href="/docs/linux/man/1-cc/">cc</a></b>(1)<b></b>, <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7)<b></b>, <b><a href="/docs/linux/man/1-date/">date</a></b>(1)<b></b>, <b><a href="/docs/linux/man/1-env/">env</a></b>(1)<b></b>, <b>exec</b>(P)<b></b>, <b><a href="/docs/linux/man/1-getconf/">getconf</a></b>(1)<b></b>, <b><a href="/docs/linux/man/1-groups/">groups</a></b>(1)<b></b>, <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8)<b></b>, <b>ip</b>(9)<b></b>, <b><a href="/docs/linux/man/1-ipcs/">ipcs</a></b>(1)<b></b>, <b><a href="/docs/linux/man/1-kill/">kill</a></b>(1)<b></b>, <b><a href="/docs/linux/man/1-ldd/">ldd</a></b>(1)<b></b>, <b><a href="/docs/linux/man/1-locale/">locale</a></b>(1)<b></b>, <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1)<b></b>, <b><a href="/docs/linux/man/1-mount/">mount</a></b>(1)<b></b>, <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)<b></b>, <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1)<b></b>, <b>rights</b>(4)<b></b>(BSD), <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1)<b></b>, <b><a href="/docs/linux/man/1-stat/">stat</a></b>(1)<b></b>, <b><a href="/docs/linux/man/1-stty/">stty</a></b>(1)<b></b>, <b>umask</b>(P)<b></b>, <b><a href="/docs/linux/man/1-uname/">uname</a></b>(1)</p>
