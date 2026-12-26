---
title: "named(8)"
name: "named"
section: "8"
letter: "n"
url: "/docs/linux/man/8-named/"
description: "named – Internet domain name server"
---

<p>named – Internet domain name server</p> <h2>SYNOPSIS</h2>
<pre><code>named [ [-4] | [-6] ] [-c config-file]
    [-C] [-d debug-level] [-D string] [-E
    engine-name] [-f] [-g] [-L logfile] [-M option]
    [-m flag] [-n #cpus] [-p port] [-s] [-t
    directory] [-u user] [-v] [-V] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>named</b> is a Domain Name System (DNS) server, part of the BIND 9 distribution from ISC. For more information on the DNS, see <b>RFC 1033</b> &lt;https://datatracker.ietf.org/doc/html/rfc1033.html&gt;, <b>RFC 1034</b> &lt;https://datatracker.ietf.org/doc/html/rfc1034.html&gt;, and <b>RFC 1035</b> &lt;https://datatracker.ietf.org/doc/html/rfc1035.html&gt;.</p>
<p>When invoked without arguments, <b>named</b> reads the default configuration file <b>/etc/bind/named.conf</b>, reads any initial data, and listens for queries.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-4</b></dt> 
<dd>This option tells <b>named</b> to use only IPv4, even if the host machine is capable of IPv6. <b>-4</b> and <b>-6</b> are mutually exclusive.</dd>
</dl><dl> 
<dt><b>-6</b></dt> 
<dd>This option tells <b>named</b> to use only IPv6, even if the host machine is capable of IPv4. <b>-4</b> and <b>-6</b> are mutually exclusive.</dd>
</dl><dl> 
<dt><b>-c config-file</b></dt> 
<dd>This option tells <b>named</b> to use <b>config-file</b> as its configuration file instead of the default, <b>/etc/bind/named.conf</b>. To ensure that the configuration file can be reloaded after the server has changed its working directory due to to a possible <b>directory</b> option in the configuration file, <b>config-file</b> should be an absolute pathname.</dd>
</dl><dl> 
<dt><b>-C</b></dt> 
<dd>This option prints out the default built-in configuration and exits. <p>NOTE: This is for debugging purposes only and is not an accurate representation of the actual configuration used by <b>named</b> at runtime.</p> </dd>
</dl><dl> 
<dt><b>-d debug-level</b></dt> 
<dd>This option sets the daemon's debug level to <b>debug-level</b>. Debugging traces from <b>named</b> become more verbose as the debug level increases.</dd>
</dl><dl> 
<dt><b>-D string</b></dt> 
<dd>This option specifies a string that is used to identify a instance of <b>named</b> in a process listing. The contents of <b>string</b> are not examined.</dd>
</dl><dl> 
<dt><b>-E engine-name</b></dt> 
<dd>When applicable, this option specifies the hardware to use for cryptographic operations, such as a secure key store used for signing. <p>When BIND 9 is built with OpenSSL, this needs to be set to the OpenSSL engine identifier that drives the cryptographic accelerator or hardware service module (usually <b>pkcs11</b>).</p> </dd>
</dl><dl> 
<dt><b>-f</b></dt> 
<dd>This option runs the server in the foreground (i.e., do not daemonize).</dd>
</dl><dl> 
<dt><b>-F</b></dt> 
<dd>This options turns on FIPS (US Federal Information Processing Standards) mode if the underlying crytographic library supports running in FIPS mode.</dd>
</dl><dl> 
<dt><b>-g</b></dt> 
<dd>This option runs the server in the foreground and forces all logging to <b>stderr</b>.</dd>
</dl><dl> 
<dt><b>-L logfile</b></dt> 
<dd>This option sets the log to the file <b>logfile</b> by default, instead of the system log.</dd>
</dl><dl> 
<dt><b>-M option</b></dt> 
<dd>This option sets the default (comma-separated) memory context options. The possible flags are:</dd>
</dl> <ul> <li><b>fill</b>: fill blocks of memory with tag values when they are allocated or freed, to assist debugging of memory problems; this is the implicit default if <b>named</b> has been compiled with <b>--enable-developer</b>.</li> <li><b>nofill</b>: disable the behavior enabled by <b>fill</b>; this is the implicit default unless <b>named</b> has been compiled with <b>--enable-developer</b>.</li>
</ul>
<dl> 
<dt><b>-m flag</b></dt> 
<dd>This option turns on memory usage debugging flags. Possible flags are <b>usage</b>, <b>trace</b> and <b>record</b>. These correspond to the <b>ISC_MEM_DEBUGXXXX</b> flags described in <b>&lt;isc/mem.h&gt;</b>.</dd>
</dl><dl> 
<dt><b>-n #cpus</b></dt> 
<dd>This option creates <b>#cpus</b> worker threads to take advantage of multiple CPUs. If not specified, <b>named</b> tries to determine the number of CPUs present and creates one thread per CPU. If it is unable to determine the number of CPUs, a single worker thread is created.</dd>
</dl><dl> 
<dt><b>-p value</b></dt> 
<dd>This option specifies the port(s) on which the server will listen for queries. If <b>value</b> is of the form <b>&lt;portnum&gt;</b> or <b>dns=&lt;portnum&gt;</b>, the server will listen for DNS queries on <b>portnum</b>; if not not specified, the default is port 53. If <b>value</b> is of the form <b>tls=&lt;portnum&gt;</b>, the server will listen for TLS queries on <b>portnum</b>; the default is 853. If <b>value</b> is of the form <b>https=&lt;portnum&gt;</b>, the server will listen for HTTPS queries on <b>portnum</b>; the default is 443. If <b>value</b> is of the form <b>http=&lt;portnum&gt;</b>, the server will listen for HTTP queries on <b>portnum</b>; the default is 80.</dd>
</dl><dl> 
<dt><b>-s</b></dt> 
<dd>This option writes memory usage statistics to <b>stdout</b> on exit.</dd>
</dl><p><b>Note:</b></p> <p>This option is mainly of interest to BIND 9 developers and may be removed or changed in a future release.</p><dl> 
<dt><b>-t directory</b></dt> 
<dd>This option tells <b>named</b> to chroot to <b>directory</b> after processing the command-line arguments, but before reading the configuration file.</dd>
</dl><p><b>Warning:</b></p> <p>This option should be used in conjunction with the <b>-u</b> option, as chrooting a process running as root doesn't enhance security on most systems; the way <b>chroot</b> is defined allows a process with root privileges to escape a chroot jail.</p><dl> 
<dt><b>-U #listeners</b></dt> 
<dd>This option has been removed. Attempts to use it now result in a warning.</dd>
</dl><dl> 
<dt><b>-u user</b></dt> 
<dd>This option sets the setuid to <b>user</b> after completing privileged operations, such as creating sockets that listen on privileged ports.</dd>
</dl><p><b>Note:</b></p> <p>On Linux, <b>named</b> uses the kernel's capability mechanism to drop all root privileges except the ability to <b>bind</b> to a privileged port and set process resource limits. Unfortunately, this means that the <b>-u</b> option only works when <b>named</b> is run on kernel 2.2.18 or later, or kernel 2.3.99-pre3 or later, since previous kernels did not allow privileges to be retained after <b>setuid</b>.</p><dl> 
<dt><b>-v</b></dt> 
<dd>This option reports the version number and exits.</dd>
</dl><dl> 
<dt><b>-V</b></dt> 
<dd>This option reports the version number, build options, supported cryptographics algorithms, and exits.</dd>
</dl><dl> 
<dt><b>-X lock-file</b></dt> 
<dd>This option has been removed and using it will cause a fatal error.</dd>
</dl><h2>SIGNALS</h2>
<p>In routine operation, signals should not be used to control the nameserver; <b>rndc</b> &lt;#std-iscman-rndc&gt; should be used instead.</p> <dl> 
<dt><b>SIGHUP</b></dt> 
<dd>This signal forces a reload of the server.</dd> 
<dt><b>SIGINT, SIGTERM</b></dt> 
<dd>These signals shut down the server.</dd>
</dl><p>The result of sending any other signals to the server is undefined.</p> <h2>CONFIGURATION</h2>
<p>The <b>named</b> configuration file is too complex to describe in detail here. A complete description is provided in the BIND 9 Administrator Reference Manual.</p>
<p><b>named</b> inherits the <b>umask</b> (file creation mode mask) from the parent process. If files created by <b>named</b>, such as journal files, need to have custom permissions, the <b>umask</b> should be set explicitly in the script used to start the <b>named</b> process.</p> <h2>FILES</h2> <dl> 
<dt><b><b>/etc/bind/named.conf</b></b></dt> 
<dd>The default configuration file.</dd> 
<dt><b><b>/run/named.pid</b></b></dt> 
<dd>The default process-id file.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>RFC 1033</b> &lt;https://datatracker.ietf.org/doc/html/rfc1033.html&gt;, <b>RFC 1034</b> &lt;https://datatracker.ietf.org/doc/html/rfc1034.html&gt;, <b>RFC 1035</b> &lt;https://datatracker.ietf.org/doc/html/rfc1035.html&gt;, <b><a href="/docs/linux/man/8-named-checkconf/">named-checkconf</a>(8)</b> &lt;#std-iscman-named-checkconf&gt;, <b><a href="/docs/linux/man/8-named-checkzone/">named-checkzone</a>(8)</b> &lt;#std-iscman-named-checkzone&gt;, <b><a href="/docs/linux/man/8-rndc/">rndc</a>(8)</b> &lt;#std-iscman-rndc&gt;, <b><a href="/docs/linux/man/5-named-conf/">named.conf</a>(5)</b> &lt;#std-iscman-named.conf&gt;, BIND 9 Administrator Reference Manual.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
