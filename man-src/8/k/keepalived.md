---
title: "keepalived(8)"
name: "keepalived"
section: "8"
letter: "k"
url: "/docs/linux/man/8-keepalived/"
description: "keepalived – load-balancing and high-availability service"
---

<p>keepalived &#8211; load-balancing and high-availability service</p>
<h2>Synopsis</h2>
<p><code>keepalived</code> [<code>-f</code>|<code>--use-file</code>=FILE] [<code>-P</code>|<code>--vrrp</code>] [<code>-C</code>|<code>--check</code>] [<code>-l</code>|<code>--log-console</code>] [<code>-D</code>|<code>--log-detail</code>] [<code>-S</code>|<code>--log-facility</code>={0-7}] [<code>-V</code>|<code>--dont-release-vrrp</code>] [<code>-I</code>|<code>--dont-release-ipvs</code>] [<code>-R</code>|<code>--dont-respawn</code>] [<code>-n</code>|<code>--dont-fork</code>] [<code>-d</code>|<code>--dump-conf</code>] [<code>-p</code>|<code>--pid</code>=FILE] [<code>-r</code>|<code>--vrrp_pid</code>=FILE] [<code>-c</code>|<code>--checkers_pid</code>=FILE] [<code>-v</code>|<code>--version</code>] [<code>-h</code>|<code>--help</code>] </p>
<h2>Description</h2>
<p>Keepalived provides simple and robust facilities for load-balancing and high-availability. The load-balancing framework relies on well-known and widely used Linux Virtual Server (IPVS) kernel module providing Layer4 load-balancing. Keepalived implements a set of checkers to dynamically and adaptively maintain and manage load-balanced server pool according their health. Keepalived also implements the VRRPv2 protocol to achieve high-availability with director failover. </p>
<h2>Options</h2>
<dl>
<dt><code> -f, --use-file</code>=FILE</dt>
<dd>Use the specified configuration file. The default configuration file is &quot;/etc/keepalived/keepalived.conf&quot;.</dd>
<dt><code> -P, --vrrp</code></dt>
<dd>Only run the VRRP subsystem. This is useful for configurations that do not use IPVS load balancer.</dd>
<dt><code> -C, --check</code></dt>
<dd>Only run the healthcheck subsystem. This is useful for configurations that use the IPVS load balancer with a single director with no failover.</dd>
<dt><code> -l, --log-console</code></dt>
<dd>Log messages to the local console. The default behavior is to log messages to syslog.</dd>
<dt><code> -D, --log-detail</code></dt>
<dd>Detailed log messages.</dd>
<dt><code> -S, --log-facility</code>=[0-7]</dt>
<dd>Set syslog facility to LOG_LOCAL[0-7]. The default syslog facility is LOG_DAEMON.</dd>
<dt><code> -V, --dont-release-vrrp</code></dt>
<dd>Don&#8217;t remove VRRP VIPs and VROUTEs on daemon stop. The default behavior is to remove all VIPs and VROUTEs when keepalived exits</dd>
<dt><code> -I, --dont-release-ipvs</code></dt>
<dd>Don&#8217;t remove IPVS topology on daemon stop. The default behavior it to remove all entries from the IPVS virtual server table on when keepalived exits.</dd>
<dt><code> -R, --dont-respawn</code></dt>
<dd>Don&#8217;t respawn child processes. The default behavior is to restart the VRRP and checker processes if either process exits.</dd>
<dt><code> -n, --dont-fork</code></dt>
<dd>Don&#8217;t fork the daemon process. This option will cause keepalived to run in the foreground.</dd>
<dt><code> -d, --dump-conf</code></dt>
<dd>Dump the configuration data.</dd>
<dt><code> -p, --pid</code>=FILE</dt>
<dd>Use specified pidfile for parent keepalived process. The default pidfile for keepalived is &quot;/var/run/keepalived.pid&quot;.</dd>
<dt><code> -r, --vrrp_pid</code>=FILE</dt>
<dd>Use specified pidfile for VRRP child process. The default pidfile for the VRRP child process is &quot;/var/run/keepalived_vrrp.pid&quot;.</dd>
<dt><code> -c, --checkers_pid</code>=FILE</dt>
<dd>Use specified pidfile for checkers child process. The default pidfile for the checker child process is &quot;/var/run/keepalived_checkers.pid&quot;.</dd>
<dt><code> -x, --snmp</code></dt>
<dd>Enable SNMP subsystem.</dd>
<dt><code> -v, --version</code></dt>
<dd>Display the version and exit.</dd>
<dt><code> -h, --help</code></dt>
<dd>Display this help message and exit. </dd>
</dl>
<h2>See Also</h2>
<p><code><a href="/docs/linux/man/5-keepalived-conf/">keepalived.conf</a></code>(5), <code><a href="/docs/linux/man/8-ipvsadm/">ipvsadm</a></code>(8) </p>
<h2>Author</h2>
<p>This man page was written by Ryan O&#8217;Hara &lt;rohara [at] redhat.com&gt;</p>
