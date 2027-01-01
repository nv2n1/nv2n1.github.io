---
title: "nsd-control-setup(8)"
name: "nsd-control-setup"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nsd-control-setup/"
description: "nsd-control, nsd-control-setup – NSD remote server control utility."
---

<p><b>nsd-control,</b> <b>nsd-control-setup</b> - NSD remote server control utility.</p> <h2>SYNOPSIS</h2>
<pre><code>nsd-control [-c cfgfile] [-s server] command</code></pre><h2>DESCRIPTION</h2>
<p><b>nsd-control</b> performs remote administration on the <i><a href="/docs/linux/man/8-nsd/">nsd</a></i>(8) DNS server. It reads the configuration file, contacts the nsd server over SSL, sends the command and displays the result. Commands that require a reload are queued and the result indicates the command was accepted.</p>
<p>The available options are:</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show the version and commandline option help.</dd> 
<dt><b>-c <i>cfgfile</i></b></dt> 
<dd>The config file to read with settings. If not given the default config file /etc/nsd/nsd.conf is used.</dd> 
<dt><b>-s <i>server[@port]</i></b></dt> 
<dd>IPv4 or IPv6 address of the server to contact. If not given, the address is read from the config file.</dd>
</dl> <h2>COMMANDS</h2>
<p>There are several commands that the server understands.</p>
<dl> 
<dt><b>start</b></dt> 
<dd>Start the server. Simply execs <i><a href="/docs/linux/man/8-nsd/">nsd</a></i>(8). The nsd executable is not searched for in the <b>PATH</b> set in the environment. Instead the default location relative to the installation prefix specified at compile-time. The executable location can be overridden by setting <i>NSD_PATH</i> in the environment. It is started with the config file specified using <i>-c</i> or the default config file.</dd> 
<dt><b>stop</b></dt> 
<dd>Stop the server. The server daemon exits.</dd> 
<dt><b>reload [&lt;zone&gt;]</b></dt> 
<dd>Reload zonefiles and reopen logfile. Without argument reads changed zonefiles. With argument reads the zonefile for the given zone and loads it.</dd> 
<dt><b>reconfig</b></dt> 
<dd>Reload nsd.conf and apply changes to TSIG keys and configuration patterns, and apply the changes to add and remove zones that are mentioned in the config. Other changes are not applied, such as listening ip address and port and chroot, also per-zone statistics are not applied. The pattern updates means that the configuration options for zones (request-xfr, zonefile, notify, ...) are updated. Also new patterns are available for use with the addzone command.</dd> 
<dt><b>repattern</b></dt> 
<dd>Same as the reconfig option.</dd> 
<dt><b>log_reopen</b></dt> 
<dd>Reopen the logfile, for log rotate that wants to move the logfile away and create a new logfile. The log can also be reopened with kill -HUP (which also reloads all zonefiles).</dd> 
<dt><b>status</b></dt> 
<dd>Display server status. Exit code 3 if not running (the connection to the port is refused), 1 on error, 0 if running.</dd> 
<dt><b>stats</b></dt> 
<dd>Output a sequence of name=value lines with statistics information, requires NSD to be compiled with this option enabled.</dd> 
<dt><b>stats_noreset</b></dt> 
<dd>Same as stats, but does not zero the counters.</dd> 
<dt><b>addzone &lt;zone name&gt; &lt;pattern name&gt;</b></dt> 
<dd>Add a new zone to the running server. The zone is added to the zonelist file on disk, so it stays after a restart. The pattern name determines the options for the new zone. For secondary zones a zone transfer is immediately attempted. For zones with a zonefile, the zone file is attempted to be read in.</dd> 
<dt><b>delzone &lt;zone name&gt;</b></dt> 
<dd>Remove the zone from the running server. The zone is removed from the zonelist file on disk, from the nsd.db file and from the memory. If it had a zonefile, this remains (but may be outdated). Zones configured inside nsd.conf itself cannot be removed this way because the daemon does not write to the nsd.conf file, you need to add such zones to the zonelist file to be able to delete them with the delzone command.</dd> 
<dt><b>changezone &lt;zone name&gt; &lt;pattern name&gt;</b></dt> 
<dd>Change a zone to use the pattern for options. The zone is deleted and added in one operation, changing it to use the new pattern for the zone options. Zones configured in nsd.conf cannot be changed like this, instead edit the nsd.conf (or the included file in nsd.conf) and reconfig.</dd> 
<dt><b>addzones</b></dt> 
<dd>Add zones read from stdin of nsd-control. Input is read per line, with name space patternname on a line. For bulk additions.</dd> 
<dt><b>delzones</b></dt> 
<dd>Remove zones read from stdin of nsd-control. Input is one name per line. For bulk removals.</dd> 
<dt><b>write [&lt;zone&gt;]</b></dt> 
<dd>Write zonefiles to disk, or the given zonefile to disk. Zones that have changed (via AXFR or IXFR) are written, or if the zonefile has not been created yet then it is created. Directory components of the zonefile path are created if necessary. With argument that zone is written if it was modified, without argument, all modified zones are written.</dd> 
<dt><b>notify [&lt;zone&gt;]</b></dt> 
<dd>Send NOTIFY messages to secondary servers. Sends to the IP addresses configured in the 'notify:' lists for the primary zones hosted on this server. Usually NSD sends NOTIFY messages right away when a primary zone serial is updated. If a zone is given, notifies are sent for that zone. These secondary servers are supposed to initiate a zone transfer request later (to this server or another primary), this can be allowed via the 'provide-xfr:' acl list configuration. With argument that zone is processed, without argument, all zones are processed.</dd> 
<dt><b>transfer [&lt;zone&gt;]</b></dt> 
<dd>Attempt to update secondary zones that are hosted on this server by contacting the primaries. The primaries are configured via 'request-xfr:' lists. If a zone is given, that zone is updated. Usually NSD receives a NOTIFY from the primaries (configured via 'allow-notify:' acl list) that a new zone serial has to be transferred. For zones with no content, NSD may have backed off from asking often because the primaries did not respond, but this command will reset the backoff to its initial timeout, for frequent retries. With argument that zone is transferred, without argument, all zones are transferred.</dd> 
<dt><b>force_transfer [&lt;zone&gt;]</b></dt> 
<dd>Force update secondary zones that are hosted on this server. Even if the primary hosts the same serial number of the zone, a full AXFR is performed to fetch it. If you want to use IXFR and check that the serial number increases, use the 'transfer' command. With argument that zone is transferred, without argument, all zones are transferred.</dd> 
<dt><b>zonestatus [&lt;zone&gt;]</b></dt> 
<dd>Print state of the zone, the serial numbers and since when they have been acquired. Also prints the notify action (to which server), and zone transfer (and from which primary) if there is activity right now. The state of the zone is printed as: 'primary' (primary zones), 'ok' (secondary zone is up-to-date), 'expired' (secondary zone has expired), 'refreshing' (secondary zone has transfers active). The serial numbers printed are the 'served-serial' (currently active), the 'commit-serial' (is in reload), the 'notified-serial' (got notify, busy fetching the data). The serial numbers are only printed if such a serial number is available. With argument that zone is printed, without argument, all zones are printed.</dd> 
<dt><b>serverpid</b></dt> 
<dd>Prints the PID of the server process. This is used for statistics (and only works when NSD is compiled with statistics enabled). This pid is not for sending unix signals, use the pid from nsd.pid for that, that pid is also stable.</dd> 
<dt><b>verbosity &lt;number&gt;</b></dt> 
<dd>Change logging verbosity.</dd> 
<dt><b>print_tsig [&lt;key_name&gt;]</b></dt> 
<dd>print the secret and algorithm for the TSIG key with that name. Or list all the tsig keys with their name, secret and algorithm.</dd> 
<dt><b>update_tsig &lt;name&gt; &lt;secret&gt;</b></dt> 
<dd>Change existing TSIG key with name to the new secret. The secret is a base64 encoded string. The changes are only in-memory and are gone next restart, for lasting changes edit the nsd.conf file or a file included from it.</dd> 
<dt><b>add_tsig &lt;name&gt; &lt;secret&gt; [algo]</b></dt> 
<dd>Add a new TSIG key with the given name, secret and algorithm. Without algorithm a default (hmac-sha256) algorithm is used. The secret is a base64 encoded string. The changes are only in-memory and are gone next restart, for lasting changes edit the nsd.conf file or a file included from it.</dd> 
<dt><b>assoc_tsig &lt;zone&gt; &lt;key_name&gt;</b></dt> 
<dd>Associate the zone with the given tsig. The access control lists for notify, allow-notify, provide-xfr and request-xfr are adjusted to use the given key.</dd> 
<dt><b>del_tsig &lt;key_name&gt;</b></dt> 
<dd>Delete the TSIG key with the given name. Prints error if the key is still in use by some zone. The changes are only in-memory and are gone next restart, for lasting changes edit the nsd.conf file or a file included from it.</dd> 
<dt><b>add_cookie_secret &lt;secret&gt;</b></dt> 
<dd>Add or replace a cookie secret persistently. &lt;secret&gt; needs to be an 128 bit hex string. <p>Cookie secrets can be either <i>active</i> or <i>staging</i>. <i>Active</i> cookie secrets are used to create DNS Cookies, but verification of a DNS Cookie succeeds with any of the <i>active</i> or <i>staging</i> cookie secrets. The state of the current cookie secrets can be printed with the <b>print_cookie_secrets</b> command.</p> <p>When there are no cookie secrets configured yet, the &lt;secret&gt; is added as <i>active</i>. If there is already an <i>active</i> cookie secret, the &lt;secret&gt; is added as <i>staging</i> or replacing an existing <i>staging</i> secret.</p> <p>To &quot;roll&quot; a cookie secret used in an anycast set. The new secret has to be added as staging secret to <b>all</b> nodes in the anycast set. When <b>all</b> nodes can verify DNS Cookies with the new secret, the new secret can be activated with the <b>activate_cookie_secret</b> command. After <b>all</b> nodes have the new secret <i>active</i> for at least one hour, the previous secret can be dropped with the <b>drop_cookie_secret</b> command.</p> <p>Persistence is accomplished by writing to a file which if configured with the <b>cookie-secret-file</b> option in the server section of the config file. The default value for that is: /var/lib/nsd/cookiesecrets.txt .</p> </dd> 
<dt><b>drop_cookie_secret</b></dt> 
<dd>Drop the <i>staging</i> cookie secret.</dd> 
<dt><b>activate_cookie_secret</b></dt> 
<dd>Make the current <i>staging</i> cookie secret <i>active</i>, and the current <i>active</i> cookie secret <i>staging</i>.</dd> 
<dt><b>print_cookie_secrets</b></dt> 
<dd>Show the current configured cookie secrets with their status.</dd>
</dl> <h2>EXIT CODE</h2>
<p>The nsd-control program exits with status code 1 on error, 0 on success.</p> <h2>SET UP</h2>
<p>The setup requires a self-signed certificate and private keys for both the server and client. The script <i>nsd-control-setup</i> generates these in the default run directory, or with -d in another directory. If you change the access control permissions on the key files you can decide who can use nsd-control, by default owner and group but not all users. The script preserves private keys present in the directory.</p> <h2>STATISTIC COUNTERS</h2>
<p>The <i>stats</i> command shows a number of statistic counters.</p>
<dl> 
<dt><i>num.queries</i></dt> 
<dd>number of queries received (the tls, tcp and udp queries added up).</dd> 
<dt><i>serverX.queries</i></dt> 
<dd>number of queries handled by the server process. The number of server processes is set with the config statement <b>server-count</b>.</dd> 
<dt><i>time.boot</i></dt> 
<dd>uptime in seconds since the server was started. With fractional seconds.</dd> 
<dt><i>time.elapsed</i></dt> 
<dd>time since the last stats report, in seconds. With fractional seconds. Can be zero if polled quickly and the previous stats command resets the counters, so that the next gets a fully zero, and zero elapsed time, report.</dd> 
<dt><i>size.db.disk</i></dt> 
<dd>size of nsd.db on disk, in bytes.</dd> 
<dt><i>size.db.mem</i></dt> 
<dd>size of the DNS database in memory, in bytes.</dd> 
<dt><i>size.xfrd.mem</i></dt> 
<dd>size of memory for zone transfers and notifies in xfrd process, excludes TSIG data, in bytes.</dd> 
<dt><i>size.config.disk</i></dt> 
<dd>size of zonelist file on disk, excludes the nsd.conf size, in bytes.</dd> 
<dt><i>size.config.mem</i></dt> 
<dd>size of config data in memory, kept twice in server and xfrd process, in bytes.</dd> 
<dt><i>num.type.X</i></dt> 
<dd>number of queries with this query type.</dd> 
<dt><i>num.opcode.X</i></dt> 
<dd>number of queries with this opcode.</dd> 
<dt><i>num.class.X</i></dt> 
<dd>number of queries with this query class.</dd> 
<dt><i>num.rcode.X</i></dt> 
<dd>number of answers that carried this return code.</dd> 
<dt><i>num.edns</i></dt> 
<dd>number of queries with EDNS OPT.</dd> 
<dt><i>num.ednserr</i></dt> 
<dd>number of queries which failed EDNS parse.</dd> 
<dt><i>num.udp</i></dt> 
<dd>number of queries over UDP ip4.</dd> 
<dt><i>num.udp6</i></dt> 
<dd>number of queries over UDP ip6.</dd> 
<dt><i>num.tcp</i></dt> 
<dd>number of connections over TCP ip4.</dd> 
<dt><i>num.tcp6</i></dt> 
<dd>number of connections over TCP ip6.</dd> 
<dt><i>num.tls</i></dt> 
<dd>number of connections over TLS ip4. TLS queries are not part of num.tcp.</dd> 
<dt><i>num.tls6</i></dt> 
<dd>number of connections over TLS ip6. TLS queries are not part of num.tcp6.</dd> 
<dt><i>num.answer_wo_aa</i></dt> 
<dd>number of answers with NOERROR rcode and without AA flag, this includes the referrals.</dd> 
<dt><i>num.rxerr</i></dt> 
<dd>number of queries for which the receive failed.</dd> 
<dt><i>num.txerr</i></dt> 
<dd>number of answers for which the transmit failed.</dd> 
<dt><i>num.raxfr</i></dt> 
<dd>number of AXFR requests from clients (that got served with reply).</dd> 
<dt><i>num.rixfr</i></dt> 
<dd>number of IXFR requests from clients (that got served with reply).</dd> 
<dt><i>num.truncated</i></dt> 
<dd>number of answers with TC flag set.</dd> 
<dt><i>num.dropped</i></dt> 
<dd>number of queries that were dropped because they failed sanity check.</dd> 
<dt><i>zone.primary</i></dt> 
<dd>number of primary zones served. These are zones with no 'request-xfr:' entries. Also output as 'zone.master' for backwards compatibility.</dd> 
<dt><i>zone.secondary</i></dt> 
<dd>number of secondary zones served. These are zones with 'request-xfr' entries. Also output as 'zone.slave' for backwards compatibility.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/nsd/nsd.conf</i></dt> 
<dd>nsd configuration file.</dd> 
<dt><i>/etc/nsd</i></dt> 
<dd>directory with private keys (nsd_server.key and nsd_control.key) and self-signed certificates (nsd_server.pem and nsd_control.pem).</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-nsd-conf/">nsd.conf</a></i>(5), <i><a href="/docs/linux/man/8-nsd/">nsd</a></i>(8), <i><a href="/docs/linux/man/8-nsd-checkconf/">nsd-checkconf</a></i>(8)</p>
