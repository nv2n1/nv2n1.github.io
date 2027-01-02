---
title: "ftp-proxy(8)"
name: "ftp-proxy"
section: "8"
letter: "f"
url: "/docs/linux/man/8-ftp-proxy/"
description: "ftp-proxy – application level proxy for the FTP protocol"
---

<p>ftp-proxy – application level proxy for the FTP protocol</p> <h2>SYNOPSIS</h2>
<pre><code>ftp-proxy [-c] [-d|-i] [-f file] [-n] [-v level] [-V]</code></pre><h2>DESCRIPTION</h2>
<p><b>FTP-Proxy</b> acts as an application level gateway between FTP clients and servers. Its main purpose is to secure local FTP servers against possibly insecure clients or malicious attacks. FTP-Proxy is believed to be immune against current known attacks based on the FTP protocol.</p>
<p>FTP-Proxy can be started from the inetd (or xinetd, or any other) internet super daemon or executed on its own as a standalone daemon, in which case it will fork child processes to handle connections. The behaviour depends on the <b>ftp-proxy.conf(5)</b> configuration option <b>ServerType</b> or the <b>-i</b> and <b>-d</b> command line switches, where the latter two take precedence.</p>
<p>FTP-Proxy features a rich set of auditing and command restriction capabilities and is specifically suited for deployment in firewall environments.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b></dt> 
<dd>Print the program's version information and terminate with exit code 0.</dd> 
<dt><b>-c</b></dt> 
<dd>Read the configuration file, output its contents sorted by section and option name to standard output, and terminate with exit code 0. This option is mostly interesting for diagnostic purposes.</dd> 
<dt><b>-d</b></dt> 
<dd>Force FTP-Proxy to run in standalone (daemon) mode, even if a <b>ServerType inetd</b> directive exists in the configuration file.</dd> 
<dt><b>-i</b></dt> 
<dd>Force FTP-Proxy to run in inetd mode, even if a <b>ServerType standalone</b> directive exists in the configuration file.</dd> 
<dt><b>-f <i>filename</i></b></dt> 
<dd>Specify an alternate configuration file to be read instead of the standard <b>/etc/proxy-suite/ftp-proxy.conf</b> file. <p>Please note that the default path for the configuration file is a compile time option. It can be changed using the <b>--prefix</b> and <b>--sysconfdir</b> options when running the <b>configure</b> script - see also the <b>INSTALL</b> file for usage description.</p> </dd> 
<dt><b>-n</b></dt> 
<dd>Do not detach from the controlling terminal. This prevents the default of becoming a daemon and is ignored if running in <b>inetd</b> mode. The main purpose of this option is to support the AIX System Resource Controller or similar setups, where several daemons are controlled by a master daemon.</dd> 
<dt><b>-v <i>level</i></b></dt> 
<dd>Enable diagnostic output to be sent to the file <b>/tmp/ftp-proxy.debug</b>. The given level must be in the range from 0 (no output at all) to 4 (maximum verbosity). See also <b>DIAGNOSTICS</b> bellow.</dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGTERM, SIGQUIT, SIGINT</b></dt> 
<dd>These signals instruct FTP-Proxy to abort any existing transfer, close all connections and terminate the process. If the target of the signal is a running FTP-Proxy daemon, all current child processes wil also be terminated.</dd> 
<dt><b>SIGHUP</b></dt> 
<dd>This signal will be accepted if running in daemon mode and ignored in inetd mode. <br/> It causes the FTP-Proxy to reread its configuration file and to reopen the log destination if it was changed in the configuration file, or rotated if it is a log file. <br/> See also dedicated rotation singnal <b>SIGUSR1</b> bellow.</dd> 
<dt><b>SIGUSR1</b></dt> 
<dd>This signal will be accepted if running in daemon mode and ignored in inetd mode. <br/> It causes the FTP-Proxy to close its current logfile, rename it to a date and time derived value, and open a new logfile. This procedure is also known as <i>Logfile Rotation</i>. Child processes forked before the reception of this signal and processes run from <b>inetd</b> will not be affected. <br/> See also the <b>ServerRoot</b> configuration option in <b>ftp-proxy.conf(5).</b></dd>
</dl> <h2>NOTES</h2>
<p>When running FTP-Proxy in <b>inetd</b> mode, it is always an excellent idea to check that the inetd configuration file includes a line that invokes FTP-Proxy. An example for a line in <b>/etc/inetd.conf</b> follows:</p>
<p><b>ftp stream tcp nowait root /usr/sbin/ftp-proxy -i</b></p>
<p>Please note that this is just an example and does not provide much security, like running as a non-privileged user or using the <b>TCP Wrapper</b> functionality.</p> <h2>DIAGNOSTICS</h2>
<p>The <b>-v</b> option is is only available if enabled using the <b>--enable-debug</b> option when running the configure script - see also the <b>INSTALL</b> file for usage description. This option should be used with great care only. It is strongly recommended to not to use it in production environments.</p>
<p>If debugging is activated, it always adds output to the file <b>/tmp/ftp-proxy.debug</b> which is created with <b>0666</b> mode. This allows child processes to open and write the file after they have given up their root privileges.</p>
<p>If the configuration file contains a <b>ServerRoot</b> directive, child processes and processes run from <b>inetd</b> will try to open the file within their <b><a href="/docs/linux/man/2-chroot/">chroot</a>(2)</b> environment. If this fails, e.g. because there is no <b>/tmp</b> directory, it is silently ignored and no debug output is generated.</p>
<p>Please note that the program makes no attempt to erase the debug file after use. Thus it will stay around with world writeability until the operator manually removes it!</p> <h2>FILES</h2>
<p>/etc/proxy-suite/ftp-proxy.conf <br/> /usr/sbin/ftp-proxy</p> <h2>SEE ALSO</h2>
<p>ftp-proxy.conf(5)</p>
<p>The <b>SuSE Proxy-Suite</b> documentation included in the <b>doc</b> subdirectory of the package.</p> <h2>AUTHORS</h2>
<p>Jens-Gero Boehm &lt;jens-gero.boehm@suse.de&gt; <br/> Pieter Hollants &lt;pieter.hollants@suse.de&gt; <br/> Volker Wiegand &lt;volker.wiegand@suse.de&gt; <br/> Marius Tomaschewski &lt;mt@suse.de&gt;</p> <h2>COPYRIGHT</h2>
<p>The whole <b>SuSE Proxy-Suite</b> is released under the <br/> <b>GNU General Public License (GPL).</b></p>
