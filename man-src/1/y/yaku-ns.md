---
title: "yaku-ns(1)"
name: "yaku-ns"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yaku-ns/"
description: "yaku-ns – small and simple DNS server"
---

<p>yaku-ns – small and simple DNS server</p> <h2>SYNOPSIS</h2>
<pre><code>yaku-ns [-p &lt;port&gt;] [-P &lt;port&gt;] [-f &lt;port&gt;] [-C &lt;max&gt;] [-F &lt;max&gt;] [-T &lt;forward_timeout&gt;] [-c &lt;config_file&gt;] [-l &lt;logfile&gt;] [-r &lt;chroot jail&gt;] [-u owner] [-b &lt;addr&gt;] [-xdhV]</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple and small DNS server. Major features are: <br/> - Support for A, MX, NS, TXT, PTR, SOA in local resource records <br/> - Additional RRs handling <br/> - Responses cache, with optional TTL expiration <br/> - Forwarding to multiple exteral DNS servers, with simultaneous or <br/> time-driven query <br/> - Optional TCP zone transfer <br/> - A in RRs shuffling <br/> - Built-in ACL rules <br/> - Root privileges squashing <br/> - Chroot jail under unix systems <br/> - Secure DNS IDs to prevent DNS forget <br/> - Logging <br/> - Very simple config file</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b> &lt;port&gt;</dt> 
<dd>Use the UDP port &lt;port&gt; for the DNS service.</dd> 
<dt><b>-P</b> &lt;port&gt;</dt> 
<dd>Use the TCP port &lt;port&gt; for the DNS under TCP service. The only two requests accepted under TCP are IN/AXFR and IN/SOA.</dd> 
<dt><b>-f</b> &lt;port&gt;</dt> 
<dd>Query the external DNS servers to the port &lt;port&gt;.</dd> 
<dt><b>-C</b> &lt;size&gt;</dt> 
<dd>Use a cache of size &lt;size&gt;, 0 is no-cache.</dd> 
<dt><b>-F</b> &lt;max&gt;</dt> 
<dd>Use a forwarded request queue of size &lt;size&gt;, 0 turn off the forwarding.</dd> 
<dt><b>-T</b> &lt;timeout&gt;</dt> 
<dd>Forwarded requets expire in &lt;timeout&gt; seconds.</dd> 
<dt><b>-c</b> &lt;file&gt;</dt> 
<dd>Use the config file &lt;file&gt;: WARNING you must specify the absolute path here, since the server chdir() to &quot;/&quot;. Also note that this path is relative to the chroot jail. Use &quot;-&quot; as filename to provide the configuration from the standard input.</dd> 
<dt><b>-l</b> &lt;file&gt;</dt> 
<dd>Use the &lt;file&gt; for yaku-ns logs. Remember to use an absolute path, relative to the chroot (if used).</dd> 
<dt><b>-r</b> &lt;directory&gt;</dt> 
<dd>Chroot to &lt;directory&gt;.</dd> 
<dt><b>-u</b> &lt;username&gt;</dt> 
<dd>Run as &lt;username&gt; (default is nobody, not so secure).</dd> 
<dt><b>-b</b> &lt;address&gt;</dt> 
<dd>Bind only the interface with IP address &lt;address&gt;.</dd> 
<dt><b>-x</b></dt> 
<dd>Enable the TCP services.</dd> 
<dt><b>-d</b></dt> 
<dd>Demonize.</dd> 
<dt><b>-h</b></dt> 
<dd>Show some help.</dd> 
<dt><b>-V</b></dt> 
<dd>Verbosity level: -V: low level, -VV medium level, -VVV high level of verbosity. -VVV is raccomanded for new users.</dd>
</dl> <h2>SIGNALS</h2>
<p>The DNS server yaku-ns performs different action if some signal is received: <br/> SIGHUP Reload the configuration (use on record updates) <br/> SIGUSR1 Force yaku-ns to log some debugging information <br/> SIGUSR2 Switch the forwarding ON/OFF</p> <h2>SEE ALSO</h2>
<p><b>yaku-getzone</b>(1).</p> <h2>AUTHOR</h2>
<p>yaku-ns was written by Salvatore Sanfilippo &lt;antirez@gmail.com&gt;.</p>
<p>This manual page was written by Gürkan Myczko &lt;alex@aiei.ch&gt;, for the Debian project (but may be used by others).</p>
