---
title: "ipsec-pluto(8)"
name: "ipsec-pluto"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipsec-pluto/"
description: "ipsec-pluto, pluto – Internet Key Exchange daemon"
---

<p>ipsec-pluto, pluto – Internet Key Exchange daemon</p> <h2>SYNOPSIS</h2>
<pre><code>ipsec pluto [--help] [--version]
  
  [--nofork] [--rundir path] [--leak-detective] [--efence-protect]
  
  [--stderrlog] [--logfile filename] [--log-no-time]
    [--log-no-append] [--log-no-ip] [--log-no-audit]
  
  [--config filename] [--secretsfile secrets-file]
    [--ipsecdir dirname] [--nssdir dirname]
    [--coredir dirname]
  
  [--vendorid VID] [--uniqueids]
    [--virtual-private network_list]
    [--keep-alive delay_sec] [--force-busy] [--crl-strict]
    [--crlcheckinterval] [--listen ipaddr]
    [--nhelpers number] [--seedbits numbits]
    [--statsbin filename]
    [--secctx-attr-type number]
  
  [--use-xfrm] [--use-bsdkame]</code></pre><h2>DESCRIPTION</h2>
<p><b>pluto</b> is Libreswan's Internet Key Exchange (IKE) daemon.</p>
<p><b>pluto</b> is not normally run directly. Instead the daemon is controlled the hosts <b><a href="/docs/linux/man/8-init/">init</a></b>(8) system (such as <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) or <b><a href="/docs/linux/man/8-rc/">rc</a></b>(8)) or the command <b>ipsec</b> (see <b><a href="/docs/linux/man/8-ipsec/">ipsec</a></b>(8)).</p>
<p>For more general information on Libreswan see <b><a href="/docs/linux/man/7-libreswan/">libreswan</a></b>(7).</p>
<p>For information on how to configure Libreswan and the <b>pluto</b> daemon see <b>ipsec.conf</b>(5).</p> <h3>Help Options</h3>
<p><b>--help</b></p>
<p>show <b>pluto's</b> usage message</p>
<p><b>--version</b></p>
<p>show Libreswan's version details</p> <h3>Starting pluto</h3>
<p>When starting, <b>pluto</b> attempts to create a lockfile with the name /run/pluto/pluto.pid. If the lockfile cannot be created, <b>pluto</b> exits - this prevents multiple <b>pluto</b>s from competing. Any &quot;leftover&quot; lockfile must be manually removed before <b>pluto</b> will run. <b>pluto</b> then writes its <i>PID</i> into this file so that scripts can find it. <b>pluto</b> then forks and the parent exits (this is the conventional &quot;daemon fork&quot;).</p>
<p>The following options alter how <b>pluto</b> starts:</p>
<p><b>--nofork</b></p>
<p>disable &quot;daemon fork&quot;</p><p>In addition, after the lock file and control socket are created, print the line &quot;Pluto initialized&quot; to standard out.</p> <p><b>--rundir </b><b></b><i>path</i></p>
<p>change the run directory from the default /run/pluto)</p><p>The run directory contains:</p>
<p><i>path</i>/pluto.ctl</p>
<p>the socket through which <b>whack</b> communicates with <b>pluto</b></p>
<p><i>path</i>/pluto.pid</p>
<p>the lockfile to prevent multiple <b>pluto</b> instances</p>
 <p><b>--leak-detective</b></p>
<p>enable leak detective</p>
<p><b>--efence-protect</b></p>
<p>enable efence protection</p> <h3>Logging</h3>
<p>All logging, including diagnostics, are sent to <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) with facility=authpriv; it decides where to put these messages. The following options alter this behaviour:</p>
<p><b>--stderrlog</b></p>
<p>direct logging to standard error instead of a log file</p><p>Often combined with <b>--nofork</b> debugging <b>pluto</b>.</p> <p><b>--logfile </b><b></b><i>filename</i></p>
<p>direct logging to <i>filename</i> instead of <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3)</p><p>See <b>ipsec.conf</b>(5) and logfile=<i>filename</i>.</p> <p><b>--log-no-time</b></p>
<p>do not include a timestamp prefix when logging to a file</p><p>See <b>ipsec.conf</b>(5) and logtime=no.</p> <p><b>--log-no-append</b></p>
<p>do not append to the end of an existing log file</p><p>See <b>ipsec.conf</b>(5) and logappend=no.</p> <p><b>--log-no-ip</b></p>
<p>do not include IP addresses when logging</p><p>See <b>ipsec.conf</b>(5) and logip=no.</p> <p><b>--log-no-audit</b></p>
<p>do not generate audit logs (on systems that support Linux Auditing)</p><p>See <b>ipsec.conf</b>(5) and audit-log=no.</p> <h3>Configuration Files</h3>
<p>The following options overide <b>pluto's</b> default configuration parameters:</p>
<p><b>--config </b><b></b><i>filename</i></p>
<p>specify a <b>ipsec.conf</b>(5) file containing additional configuration parameters</p><p>The &quot;config&quot; section of <i>filename</i> will be loaded.</p>
<p>Normally, <b>pluto</b> is started using <b>ipsec start</b>, and that passes the parameter <b>--config </b><b>/etc/ipsec.conf</b> so that the default configuration is read.</p> <p><b>--secretsfile </b><b></b><i>secrets-file</i></p>
<p>specify the file for authentication secrets</p><p>This name is subject to &quot;globbing&quot; as in <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), so every file with a matching name is processed. Quoting is generally needed to prevent the shell from doing the globbing.</p>
<p>Default is /etc/ipsec.secrets. See <b>ipsec.secrets</b>(5).</p> <p><b>--ipsecdir </b><b></b><i>dirname</i></p>
<p>the directory containing additional configuration files</p><p>Default is /etc/ipsec.d.</p> <p><b>--nssdir </b><b></b><i>dirname</i></p>
<p>the directory containing the NSS trust store</p><p>Default is /var/lib/ipsec/nss.</p> <p><b>--coredir </b><b></b><i>dirname</i></p>
<p>the directory to write a core file should <b>pluto</b> abort</p><p>Default is /run/pluto.</p> <h3>Other Options</h3>
<p>The following options tweak <b>pluto's</b> behaviour:</p>
<p><b>--vendorid </b><b></b><i>VID</i></p>

<p><b>--uniqueids</b></p>
<p>require all connections to have a unique identifier</p><p>If this option has been selected, whenever a new ISAKMP SA is established, any connection with the same Peer ID but a different Peer IP address is unoriented (causing all its SAs to be deleted). This helps clean up dangling SAs when a connection is lost and then regained at another IP address.</p> <p><b>--virtual-private </b><b></b><i>network_list</i></p>
<p>Pluto supports RFC 3947 NAT-Traversal. The allowed range behind the NAT routers is submitted using the <b>--virtual-private</b> option.</p><p>See <b>ipsec.conf</b>(5) for the syntax</p> <p><b>--keep-alive </b><b></b><i>delay_sec</i></p>
<p>The <b>--keep-alive</b> sets the delay (in seconds) of these keep-alive packets. The newer NAT-T standards support <i>port floating</i>, and Libreswan enables this per default.</p>
<p><b>--force-busy</b></p>
<p>If this option has been selected, pluto will be forced to be &quot;busy&quot;. In this state, which happens when there is a Denial of Service attack, will force pluto to use cookies before accepting new incoming IKE packets. Cookies are send and required in ikev1 Aggressive Mode and in ikev2. This option is mostly used for testing purposes, but can be selected by paranoid administrators as well.</p>
<p><b>--crl-strict</b></p>
<p>reject authentication using X.509 until a valid certificate revocation list has been loaded</p>
<p><b>--crlcheckinterval</b></p>

<p><b>--listen </b><b></b><i>ipaddr</i></p>

<p><b>--nhelpers </b><b></b><i>number</i></p>
<p>specify the number of threads to use when offloading cryptographic operations</p><p>Pluto can also use helper children to off-load cryptographic operations. This behavior can be fine tuned using the <b>--nhelpers</b>. Pluto will start <i>(n-1)</i> of them, where <i>n</i> is the number of CPU's you have (including hypherthreaded CPU's). A value of <i>0</i> forces pluto to do all operations in the main process. A value of <i>-1</i> tells pluto to perform the above calculation. Any other value forces the number to that amount.</p>
<p>See <b>ipsec.conf</b>(5) and nhelpers=<i>number</i>.</p> <p><b>--seedbits </b><b></b><i>numbits</i></p>
<p>specify the number of seed bits to read from the RNG before starting</p><p>Pluto uses the NSS crypto library as its random source. Some government Three Letter Agency requires that pluto reads 440 bits from /dev/random and feed this into the NSS RNG before drawing random from the NSS library, despite the NSS library itself already seeding its internal state. As this process can block pluto for an extended time, the default is to not perform this redundant seeding. The <b>--seedbits</b> option can be used to specify the number of bits that will be pulled from /dev/random and seeded into the NSS RNG.</p>
<p>See <b>ipsec.conf</b>(5) and seedbits=<i>number</i>.</p>
<p>This option should not be used by most people.</p> <p><b>--statsbin </b><b></b><i>filename</i></p>

<p><b>--secctx-attr-type </b><b></b><i>number</i></p>

<p><b>Libreswan</b> supports different IPstacks on different operating systems. Since most IPstacks have died the list is very short:</p>
<p><b>--use-xfrm</b></p>
<p>linux only</p>
<p><b>--use-bsdkame</b></p>
<p>BSD only</p> <h3>Debugging</h3>
<p>When running <b>pluto</b> under a debugger, the options <b>--nofork</b> and <b>--stderrlog</b> are recommended.</p>
<p><b>pluto</b> is willing to produce a prodigious amount of debugging information. There are several classes of debugging output, and <b>pluto</b> may be directed to produce a selection of them. All lines of debugging output are prefixed with &quot;|&quot; to distinguish them from normal diagnostic messages.</p>
<p>See <b>ipsec.conf</b>(5) and plutodebug=<i>options</i>.</p>
<p>Very occasionally it is necessary to enable debugging early in <b>pluto's</b> startup process. The follow options enable this:</p>
<p><b>--debug help</b> (whack only)</p>
<p>List the debugging classes recognised by <b>pluto</b>.</p>
<p><b>--debug none</b></p>
<p>Disable logging for all debugging classes.</p>
<p><b>--debug base</b></p>
<p>Enable debug-logging.</p>
<p><b>--debug cpu-usage</b></p>
<p>Enable cpu-usage logging.</p>
<p><b>--debug </b><b></b><i>class</i>, <b>--no-debug </b><b></b><i>class</i>, <b>--debug no-</b><b></b><i>class</i></p>
<p>Enable (disable) logging of the specified debugging <i>class</i> (<b>--debug help</b> lists debugging classes supported by this version of <b>pluto</b>).</p> <h2>SIGNALS</h2>
<p><b>pluto</b> responds to <b>SIGHUP</b> by issuing a suggestion that <b>ipsec listen</b> might have been intended.</p>
<p><b>pluto</b> exits when it receives <b>SIGTERM</b>.</p> <h2>EXIT STATUS</h2>
<p><b>pluto</b> normally forks a daemon process, so the exit status is a very preliminary result.</p>
<p><b>0</b></p>
<p>means that all is OK so far.</p>
<p><b>1</b></p>
<p>means that something was wrong.</p>
<p><b>10</b></p>
<p>means that the lock file already exists.</p> <h2>FILES</h2>
<p>/run/pluto/pluto.pid /run/pluto/pluto.ctl /etc/ipsec.secrets /etc/ipsec.conf</p> <h2>ENVIRONMENT</h2>
<p><b>pluto</b> does not use any environment variables.</p> <h2>SEE ALSO</h2>
<p>The rest of the Libreswan distribution, in particular <b><a href="/docs/linux/man/7-libreswan/">libreswan</a></b>(7).</p> <h2>HISTORY</h2>
<p>This code is released under the GPL terms. See the accompanying files CHANGES COPYING and CREDITS.* for more details.</p>
<p>Detailed history (including FreeS/WAN and Openswan) can be found in the docs/ directory.</p> <h2>BUGS</h2>
<p>Please see <b>https://github.com/libreswan/libreswan/issues</b> for a list of currently known bugs and missing features.</p> <h2>AUTHOR</h2>
<p>Paul Wouters Andrew Cagney</p>
