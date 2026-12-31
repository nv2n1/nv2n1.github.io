---

title: "pdns_recursor(1)"
name: "pdns_recursor"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdns_recursor/"
description: "pdns_recursor – The PowerDNS Recursor binary"
---

<p>pdns_recursor – The PowerDNS Recursor binary</p> <h2>SYNOPSIS</h2>
<pre><code>pdns_recursor [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><b>pdns_recursor</b> is a high performance, simple and secure recursing nameserver. It currently powers hundreds of millions internet connections.</p>
<p>The recursor is configured via a configuration file, but each item in that file can be overridden on the command line.</p>
<p>This manpage lists the core set of features needed to get the PowerDNS Recursor working, for full and up to date details head to <i>https://doc.powerdns.com/</i>.</p> <h2>EXAMPLES</h2>
<p>To listen on 192.0.2.53 and allow the 192.0.2.0/24 subnet to recurse, and run as in the background, execute:</p> 
<pre># pdns_recursor --local-address=192.0.2.53 --allow-from=192.0.2.0/24 --daemon
</pre>
<p>To stop the recursor by hand, run:</p> 
<pre># rec_control quit-nicely
</pre>
<p>However, the recommended way of starting and stopping the recursor is to use <b><a href="/docs/linux/man/1-systemctl/">systemctl</a>(1)</b> or the init.d script.</p> <h2>OPTIONS</h2>
<p>For authoritative listing of options, consult the online documentation at <i>&lt;https://doc.powerdns.com/&gt;</i></p> <dl> 
<dt><b>--allow-from<b>=</b></b><i><b>&lt;networks&gt;</b></i></dt> 
<dd>If set, only allow these comma separated <i>networks</i>, with network mask to recurse. For example: 192.0.2.0/24,203.0.113.128/25.</dd> 
<dt><b>--auth-zones<b>=</b></b><i><b>&lt;authzones&gt;</b></i></dt> 
<dd>Where <i>authzone</i> is &lt;zonename&gt;=&lt;filename&gt;. Serve <i>zonename</i> from <i>filename</i> authoritatively. For example: ds9a.nl=/var/zones/ds9a.nl,powerdns.com=/var/zones/powerdns.com.</dd> 
<dt><b>--chroot<b>=</b></b><i><b>&lt;directory&gt;</b></i></dt> 
<dd>chroot the process to <i>directory</i>.</dd> 
<dt><b>--client-tcp-timeout<b>=</b></b><i><b>&lt;num&gt;</b></i></dt> 
<dd>Timeout in seconds when talking to TCP clients.</dd> 
<dt><b>--config</b></dt> 
<dd>Show the current configuration. Since 4.8.0 there are three optional values: <b>--config=default</b> to show the default configuration. <b>--config=diff</b> show modified options in the current configuration. <b>--config=check</b> to check the current configuration for errors.</dd> 
<dt><b>--config-dir<b>=</b></b><i><b>&lt;directory&gt;</b></i></dt> 
<dd>Location of configuration directory (recursor.conf), the default depends on the SYSCONFDIR option at build-time, which is usually /etc/powerdns. The default can be found with <b>pdns_recursor --config | grep ' config-dir='</b>.</dd> 
<dt><b>--daemon</b></dt> 
<dd>Operate as a daemon.</dd> 
<dt><b>--export-etc-hosts</b></dt> 
<dd>If set, this flag will export the hostnames and IP addresses mentioned in /etc/hosts.</dd> 
<dt><b>--forward-zones<b>=</b></b><i><b>&lt;forwardzones&gt;</b></i></dt> 
<dd>Where <i>forwardzone</i> is &lt;zonename&gt;=&lt;address&gt;. Queries for <i>zonename</i> will be forwarded to <i>address</i>. <i>address</i> should be an IP address, not a hostname (to prevent chicken and egg problems). Example: forward-zones= ds9a.nl=213.244.168.210, powerdns.com=127.0.0.1.</dd> 
<dt><b>--forward-zones-file<b>=</b></b><i><b>&lt;filename&gt;</b></i></dt> 
<dd>Similar to <i>--forward-zones</i>, but read the options from <i>filename</i>. <i>filename</i> should contain one zone per line, like: ds9a.nl=213.244.168.210.</dd> 
<dt><b>--help</b></dt> 
<dd>Show a summary of options.</dd> 
<dt><b>--hint-file<b>=</b></b><i><b>&lt;filename&gt;</b></i></dt> 
<dd>Load root hints from this <i>filename</i></dd> 
<dt><b>--local-address<b>=</b></b><i><b>&lt;address&gt;</b></i></dt> 
<dd>Listen on <i>address</i>, separated by spaces or commas. Addresses specified can include port numbers; any which do not include port numbers will listen on <i>--local-port</i>.</dd> 
<dt><b>--local-port<b>=</b></b><i><b>&lt;port&gt;</b></i></dt> 
<dd>Listen on <i>port</i>.</dd> 
<dt><b>--log-common-errors</b></dt> 
<dd>If we should log rather common errors.</dd> 
<dt><b>--max-cache-entries<b>=</b></b><i><b>&lt;num&gt;</b></i></dt> 
<dd>Maximum number of entries in the main cache.</dd> 
<dt><b>--max-negative-ttl<b>=</b></b><i><b>&lt;num&gt;</b></i></dt> 
<dd>maximum number of seconds to keep a negative cached entry in memory.</dd> 
<dt><b>--max-tcp-clients<b>=</b></b><i><b>&lt;num&gt;</b></i></dt> 
<dd>Maximum number of simultaneous TCP clients.</dd> 
<dt><b>--max-tcp-per-client<b>=</b></b><i><b>&lt;num&gt;</b></i></dt> 
<dd>If set, maximum number of TCP sessions per client (IP address).</dd> 
<dt><b>--query-local-address<b>=</b></b><i><b>&lt;address[,address...]&gt;</b></i></dt> 
<dd>Use <i>address</i> as Source IP address when sending queries.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Suppress logging of questions and answers.</dd> 
<dt><b>--server-id<b>=</b></b><i><b>&lt;text&gt;</b></i></dt> 
<dd>Return <i>text</i> WHen queried for 'id.server' TXT, defaults to hostname.</dd> 
<dt><b>--serve-rfc1918</b></dt> 
<dd>On by default, this makes the server authoritatively aware of: 10.in-addr.arpa, 168.192.in-addr.arpa and 16-31.172.in-addr.arpa, which saves load on the AS112 servers. Individual parts of these zones can still be loaded or forwarded.</dd> 
<dt><b>--setgid<b>=</b></b><i><b>&lt;gid&gt;</b></i></dt> 
<dd>If set, change group id to <i>gid</i> for more security.</dd> 
<dt><b>--setuid<b>=</b></b><i><b>&lt;uid&gt;</b></i></dt> 
<dd>If set, change user id to <i>uid</i> for more security.</dd> 
<dt><b>--single-socket</b></dt> 
<dd>If set, only use a single socket for outgoing queries.</dd> 
<dt><b>--socket-dir<b>=</b></b><i><b>&lt;directory&gt;</b></i></dt> 
<dd>The controlsocket will live in <i>directory</i>.</dd> 
<dt><b>--spoof-nearmiss-max<b>=</b></b><i><b>&lt;num&gt;</b></i></dt> 
<dd>If non-zero, assume spoofing after this many near misses.</dd> 
<dt><b>--trace</b></dt> 
<dd>if we should output heaps of logging.</dd> 
<dt><b>--version-string<b>=</b></b><i><b>&lt;text&gt;</b></i></dt> 
<dd><i>text</i> WILL be reported on version.pdns or version.bind queries.</dd>
</dl><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rec_control/">rec_control</a>(1)</b> <b><a href="/docs/linux/man/1-systemctl/">systemctl</a>(1)</b> <i>https://docs.powerdns.com/recursor</i></p> <h2>AUTHOR</h2>
<p>PowerDNS.COM BV</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV</p>
