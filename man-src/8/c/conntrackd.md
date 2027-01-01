---
title: "conntrackd(8)"
name: "conntrackd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-conntrackd/"
description: "conntrackd – netfilter connection tracking user-space daemon"
---

<p>conntrackd – netfilter connection tracking user-space daemon</p>
 <h2>SYNOPSIS</h2>
<pre><code>conntrackd [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>conntrackd</b> is the user-space daemon for the netfilter connection tracking system. This daemon synchronizes connection tracking states between several replica firewalls. Thus, <b>conntrackd</b> can be used to deploy highly available stateful firewalls.</p>
<p>The daemon supports Primary-Backup and Multiprimary setups and can also be used as statistics collector.</p>
 <h2>OPTIONS</h2>
<p>The options recognized by <b>conntrackd</b> can be divided into two different groups.</p>
 <h3>GEMERAL OPTIONS</h3>
<p>General options for the <b>conntrackd</b> daemon.</p>

<dl> 
<dt><b>-d</b></dt> 
<dd>Run <b>conntrackd</b> in daemon mode (fork to background).  </dd> 
<dt><b>-C &lt;path&gt;</b></dt> 
<dd>Load config file specified in <i>path</i>. See <b>conntrackd.conf(5)</b> for details.  </dd> 
<dt><b>-v</b></dt> 
<dd>Display version information.  </dd> 
<dt><b>-h</b></dt> 
<dd>Display help information.  </dd>
</dl> <h3>CLIENT COMMANDS</h3>
<p><b>conntrackd</b> can be used in client mode to request several information and operations to a running instance of the daemon.</p>

<dl> 
<dt><b>-i [ct|expect]</b></dt> 
<dd>Dump the internal cache, i.e. show local states  </dd> 
<dt><b>-e [ct|expect]</b></dt> 
<dd>Dump the external cache, i.e. show foreign states  </dd> 
<dt><b>-x</b></dt> 
<dd>Display output in XML format. This option is only valid in combination with <b>-i</b> and <b>-e</b> parameters.  </dd> 
<dt><b>-f [internal|external]</b></dt> 
<dd>Flush the internal and/or external cache  </dd> 
<dt><b>-F [ct|expect]</b></dt> 
<dd>Flush the kernel conntrack table (if you use a Linux kernel &gt;= 2.6.29, this option will not flush your internal and external cache).</dd> 
<dt><b>-c</b></dt> 
<dd>Commit external cache to conntrack table.</dd> 
<dt><b>-B</b></dt> 
<dd>Force a bulk send to other replica firewalls. With this command, you will ask conntrackd to send the state-entries that it owns to others.</dd> 
<dt><b>-n</b></dt> 
<dd>Request resync with other node (only FT-FW and NOTRACK modes).</dd> 
<dt><b>-k</b></dt> 
<dd>Kill the daemon</dd> 
<dt><b>-s [network|cache|runtime|link|rsqueue|process|queue|ct|expect]</b></dt> 
<dd>Dump statistics. If no parameter is passed, it displays the general statistics. <br/> If &quot;network&quot; is passed as parameter it displays the networking statistics. <br/> If &quot;cache&quot; is passed as parameter, it shows the extended cache statistics. <br/> If &quot;runtime&quot; is passed as parameter, it shows the run-time statistics. <br/> If &quot;process&quot; is passed as parameter, it shows existing child processes (if any). <br/> If &quot;queue&quot; is passed as parameter, it shows queue statistics. <br/> If &quot;ct&quot; is passed, it displays the general statistics. <br/> If &quot;expect&quot; is passed as parameter, it shows expectation statistics.</dd> 
<dt><b>-R [ct|expect]</b></dt> 
<dd>Force a resync against the kernel connection tracking table</dd> 
<dt><b>-t</b></dt> 
<dd>Reset the in-kernel timers (See PurgeTimeout clause)  </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The exit code is 0 for correct function. Errors cause an exit code of 1.</p>
 <h2>EXAMPLES</h2>
<p>The following example are illustrative, for a real use in a firewall fail-over, check the primary-backup.sh script that comes with the sources.</p>
<dl> 
<dt><b>conntrackd -d</b></dt> 
<dd>Runs conntrackd in daemon and synchronization mode</dd> 
<dt><b>conntrackd -i</b></dt> 
<dd>Dumps the states held in the internal cache, i.e. those handled by this firewall</dd> 
<dt><b>conntrackd -e</b></dt> 
<dd>Dumps the states held in the external cache, i.e. those handled by other replica firewalls</dd> 
<dt><b>conntrackd -c</b></dt> 
<dd>Commits the external cache into the kernel connection tracking system. This is used to inject the state so that the connections can be recovered during the failover.  </dd>
</dl> <h2>DEPENDENCIES</h2>
<p>This daemon requires a Linux kernel version &gt;= 2.6.18. TCP window tracking support requires &gt;= 2.6.22, otherwise you have to disable it. Helpers are fully supported since &gt;= 2.6.25, however, if you use any previous version, depending on the protocol helper and your setup (e.g. if you setup performs NAT sequence adjustments or not), your help connection may be successfully recovered.</p>
<p>There are several unsupported stateful iptables matches such as recent, connbytes and the quota matches which gather internal information to operate. Since that information does not belong to the domain of the connection tracking system, connections affected by those matches may not be fully recovered during the takeover.</p>
<p>The daemon requires a Linux kernel version &gt;= 2.6.26 to support kernel-space event filtering. Otherwise, all the event filtering is done in userspace with the corresponding extra overhead. If you are not using the Filter clause in the configuration file, ignore this notice.</p>
 <h2>SYSTEMD INTEGRATION</h2>
<p>Starting with the 1.4.4 release, <b>conntrackd</b> includes integration with <b><a href="/docs/linux/man/1-systemd/">systemd</a>(1)</b> to use an unit file of <i>Type=notify</i> and watchdog support.</p>
 <h2>INCOMPATIBILITIES</h2>
<p>During the 0.9.9 development, some important changes in the replication message format were introduced. Therefore, <b>conntrackd</b> &gt;= 0.9.9 will not work appropriately with <b>conntrackd</b> &lt;= 0.9.8.</p>
<p>This should not be a problem if you use the same conntrackd version in all the firewall replica nodes.</p>
 <h2>SEE ALSO</h2>
<p><b>conntrackd.conf(5)</b> <b><a href="/docs/linux/man/8-conntrack/">conntrack</a>(8)</b> <b><a href="/docs/linux/man/8-iptables/">iptables</a>(8)</b> <b><a href="/docs/linux/man/8-nft/">nft</a>(8)</b> <br/> <b>http://conntrack-tools.netfilter.org</b></p>
 <h2>BUGS</h2>
<p>Please, report them to netfilter-devel@vger.kernel.org (subscription required) or file a bug in Netfilter's bugzilla (https://bugzilla.netfilter.org).</p>
 <h2>AUTHORS</h2>
<p>Pablo Neira Ayuso wrote and maintains the conntrackd tool</p>
<p>Man page written by Pablo Neira Ayuso &lt;pablo@netfilter.org&gt;.</p>
