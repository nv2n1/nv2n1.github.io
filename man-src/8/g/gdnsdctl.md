---
title: "gdnsdctl(8)"
name: "gdnsdctl"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gdnsdctl/"
description: "gdnsdctl – Control socket client for gdnsd"
---

<p>gdnsdctl – Control socket client for gdnsd</p> <h2>SYNOPSIS</h2>
<pre><code>  Usage: gdnsdctl [-c /etc/gdnsd] [-s &lt;IP:port&gt;] [-D] [-l] [-t 47] [-o] [-i] &lt;action&gt; [...]
    -c - Configuration directory (def /etc/gdnsd), for finding UNIX control socket path
    -s - TCP control socket address
    -D - Enable verbose debug output
    -l - Send logs to syslog rather than stderr
    -t - Timeout in seconds (def 47, range 5 - 300)
    -o - One-shot mode: do not retry soft failures (comms errors, replace-in-progress)
    -i - Ignore lack of a running daemon for stop, reload-zones, replace,
         and acme-dns-01-flush, reporting success instead of failure in those cases.
  Actions:
    stop - Stops the running daemon
    reload-zones - Reload the running daemon's zone data
    replace - Ask daemon to spawn a takeover replacement of itself (updates code, config, zone data)
    status - Checks the running daemon's status
    stats - Dumps JSON statistics from the running daemon
    states - Dumps JSON monitored states
    acme-dns-01 - Create ACME DNS-01 payloads from additional arguments:
                  &lt;name&gt; &lt;payload&gt; &lt;name&gt; &lt;payload&gt; ... [max %u payloads]
    acme-dns-01-flush - Flush (remove) all ACME DNS-01 payloads added above</code></pre><h2>DESCRIPTION</h2>
<p><b>gdnsdctl</b> is the canonical control socket client for <b>gdnsd</b>. All operations described above are synchronous and report success by exiting with exit status zero, or failure by non-zero.</p>
<p>In general gdnsd and gdnsdctl support concurrent execution of disparate actions from multiple actors against a single daemon, and everything should eventually faithfully report success without any bugs caused by races, if there are no other issues.</p>
<p>That is to say, for example, things should be reliable if your configuration management is routinely executing &quot;gdnsdctl replace&quot; for configuration updates, and another tool is independently routinely executing &quot;gdnsdctl reload-zones&quot; as it updates zonefile data, while a third set of tooling is doing &quot;gdnsdctl acme-dns-01&quot; commands, even if all 3 commands collide with near-perfect timing. Eventually all 3 &quot;gdnsdctl&quot; commands will exit, and the resulting state will have all of the configuration, zone data, and challenge updates.</p>
<p>This is also true of multiple independent and overlapping executions of the same action, such as multiple &quot;reload-zones&quot; requests proceeding in parallel, or multiple &quot;acme-dns-01&quot; requests.</p> <h2>COMMANDLINE OPTION FLAGS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Set the configuration directory, defaults to <i>/etc/gdnsd</i>. This is used to find the main daemon's configuration file and parse it, in case it sets a non-default &quot;run_dir&quot;, which would change the location of the daemon's UNIX control socket path.</dd> 
<dt><b>-s</b></dt> 
<dd>This tells gdnsdctl to connect to the daemon over a TCP control socket instead of the usual local UNIX domain socket. See the <b>gdnsd.config</b>(5) docs about &quot;tcp_control&quot; for more information about configuring the server side of this.</dd> 
<dt><b>-D</b></dt> 
<dd>Enables additional debug-level log output as appropriate.</dd> 
<dt><b>-l</b></dt> 
<dd>Sends log output to syslog rather than the default stderr.</dd> 
<dt><b>-t</b></dt> 
<dd>Sets the timeout in seconds (default 47) for the entire execution. This is enforced via a process-level SIGALRM timer, but it can run slightly over time in corner cases.</dd> 
<dt><b>-o</b></dt> 
<dd>One-shot mode. Normally, gdnsdctl will persistently retry to execute the action under soft failure conditions. The soft failure conditions happen when the daemon is in the midst of a &quot;replace&quot; operation, or when a communications error occurs after the connection is initially established (which could be the racy result of catching bad timing with the old daemon shutting down during a &quot;replace&quot; operation). This disables the retries and upgrades all soft (retryable) errors to hard (immediately-fatal) errors.</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore-dead-daemon mode. Normally, all actions fail if no daemon is currently running. With this flag set, if the daemon is not currently running, but the action is one of the limited set where the intent would be accurately reflected by a future start of the daemon, gdnsdctl will return a successful exit value in spite of the lack of a running daemon. <p>The set of commands which currently honor &quot;-i&quot; are: &quot;reload-zones&quot;, &quot;stop&quot;, &quot;acme-dns-01-flush&quot;, and &quot;replace&quot;.</p> </dd>
</dl> <h2>Actions</h2>
<dl> 
<dt><b>stop</b></dt> 
<dd>Synchronously stops the running daemon. Exit status zero means the daemon was observed to stop as commanded. <p>With &quot;-i&quot;, exit status zero can also mean the daemon was already not running, which makes &quot;gdnsdctl -i stop&quot; an idempotent stop.</p> </dd> 
<dt><b>reload-zones</b></dt> 
<dd>Synchronously reloads the daemon's zonefiles. Exit status zero indicates the operation completed successfully and the new data is visible to clients. <p>With &quot;-i&quot;, exit status zero can also mean the daemon was not running (if it's started in the future, the recently-updated zonefiles would be in effect).</p> </dd> 
<dt><b>replace</b></dt> 
<dd>Asks the running daemon to spawn a replacement instance of itself. This can be used for daemon code upgrades and/or configuration changes. The &quot;replace&quot; sequence is intended to have minimal operational impact from most points of view: it's race-free, requests are not lost or dropped and there is no pause in processing requests. Stats data is handed off seamlessly from the old instance to the new one, as is any ephemeral ACME DNS-01 challenge data. The control socket remains available for new connections at all times, but the actual processing of new connections is delayed for a short span of time. <p>Commands from already-connected control socket clients (like gdnsdctl) can be denied with a soft failure response during critical time windows of the replace sequence, but gdnsdctl will wait and retry them afterwards.</p> <p>The replacement daemon is initially executed as a child of the running daemon and thus inherits many attributes of its execution environment. The old and new daemons coordinate a handoff process over an inter-daemon control socket connection. The handoff process does its best to ensure that if the new daemon fails at any stage of startup, the old daemon can continue operations as it was before.</p> <p>DNS listening sockets are handed off in an overlapped fashion: there will be a brief window of time where client requests can be routed to either daemon randomly, but there should never be a window where service is unavailable. The control socket itself is handed off synchronously: the old daemon stops accepting new connections before the new daemon begins accepting them, and the old daemon re-starts accepting if the new daemon fails to succeed completely.</p> <p>Once the old daemon claims the replacement process was successful, gdnsdctl will monitor the old daemon's exit and then make a fresh connection to the control socket of the new daemon and check its status. If all of this is successful, the replace command will finally exit with status zero. It will exit with a non-zero status if any part of this operation fails for any reason, which should in most conceivable cases leave the existing daemon fully functional.</p> <p>All other daemon-state-changing gdnsdctl operations (anything but the readonly actions &quot;status&quot;, &quot;stats&quot;, and &quot;states&quot;) which might be initiated separately and concurrently are explicitly blocked by the daemon while the critical part of the replace handoff sequence is in progress. gdnsdctl will, by default, retry an action repeatedly until the replace finishes and lets the action through or it reaches the &quot;-t&quot; timeout. The &quot;-o&quot; flag disables these retries, which will cause the state-changing gdnsdctl actions to immediately fail during the critical replace window.</p> <p>Normally, this command will fail if there is no running daemon. However, with &quot;-i&quot;, exit status zero can also mean the daemon was not running (if it's started in the future, the recently-updated configuration or binary that triggered wanting to execute the &quot;replace&quot; request would then be in effect).</p> <p>The retry system works for &quot;replace&quot; vs &quot;replace&quot; as well: if you concurrently execute several &quot;gdnsdctl replace&quot; commands, one will proceed first and the rest will wait in retry loops to each take their turn replacing the daemon serially until they've all done so successfully, unless their gdnsdctl &quot;-t&quot; timeout expires first (each new daemon will take some time to start, depending on the zonefile count and configuration complexity).</p> </dd> 
<dt><b>status</b></dt> 
<dd>Checks the running daemon's status, reporting its PID and version to stderr.</dd> 
<dt><b>stats</b></dt> 
<dd>Dumps JSON statistics from the running daemon to stdout.</dd> 
<dt><b>states</b></dt> 
<dd>Dumps JSON monitored states from any configured service health monitors.</dd> 
<dt><b>acme-dns-01</b></dt> 
<dd>Injects temporary ACME DNS-01 challenge response payloads as defined by &lt;https://tools.ietf.org/html/draft-ietf-acme-acme-14&gt; into the running daemon. This is intended for integration with scripts or services which generate signed certificates from an ACME-capable certificate authority. <p>Two or more additional commandline arguments are required, in pairs of &quot;name&quot; and &quot;payload&quot;, where &quot;name&quot; is a valid domainname and &quot;payload&quot; is the challenge response payload (which, as a SHA-256 output encoded in base64url encoding, should be 43 bytes long and consist of only alphanumeric characters plus &quot;-&quot; and &quot;_&quot;). A maximum of 100 separate payloads can be specified in a single gdnsdctl invocation.</p> <p>This example...</p>  <pre>    gdnsdctl acme-dns-01 example.org 0123456789012345678901234567890123456789012 www.example.org ABCDEFGHIJKLMNOPQRSTUVWXYZ-abcdefghijklmnop
    </pre> <p>... causes the daemon to temporarily respond to &quot;TXT&quot; requests for the name &quot;_acme-challenge.example.org.&quot; with the first payload above, and similarly with the second payload for &quot;_acme-challenge.www.example.org.&quot;.</p> <p>Challenge payload responses injected by this command automatically expire after a short time. The default is 10 minutes, and is configurable via the config option &quot;acme_challenge_ttl&quot;. The actual DNS TTL emitted with the &quot;TXT&quot; responses defaults to zero (which is highly recommended!) and is controlled by the separate option &quot;acme_challenge_dns_ttl&quot;.</p> <p>Injecting responses for domainnames that are not within the scope of one of the statically-configured zones will succeed, but the response to such queries will still be &quot;REFUSED&quot; (until such a zone later appears, if ever).</p> <p>If more than one payload is configured for a given name (in the same command, or in separate commands less than the TTL window apart), multiple TXT records will be emitted. If there is any statically-configured TXT data from zonefiles at a conflicting &quot;_acme-challenge&quot; name, the static TXT RRs will also be served alongside any data from this mechanism.</p> <p>As an implementail detail (quirk?) of this mechanism, any static zonefile RRs which have a first label of &quot;_acme-challenge&quot; will automatically have their TTLs forced to the &quot;acme_challenge_dns_ttl&quot; regardless of the TTL specified in the zonefile. This was the easiest way to ensure that we never serve mixed TTL values in a single RR-set of TXT records, which is forbidden by RFC 2181.</p> <p>The data injected by this mechanism persists through daemon &quot;replace&quot; operations, but not through a full &quot;stop&quot; of the daemon. It also persists through zone data reloads, and in the case that data is injected for a non-existent zone which then comes into existence through a reload, the challenge will begin working after the reload.</p> </dd> 
<dt><b>acme-dns-01-flush</b></dt> 
<dd>Immediately flushes all injected payload data from above ahead of its natural expiry. Mostly useful for testing or for clearing up mistakes, but some integrations with spiky large volumes of challenges may wish to flush data explicitly at points in time when there are no outstanding DNS-01 challenges. <p>This is another command that honors the &quot;-i&quot; flag: if &quot;-i&quot; is specified and the daemon is not running, this command will report success, as a dead daemon has no challenge data to flush.</p> </dd>
</dl> <h2>EXIT STATUS</h2>
<p>In general, all operations exit with status zero if and only if the operation is successful. Errors and most other output go to stderr, except in the case of JSON data dumps, which go to stdout.</p> <h2>SEE ALSO</h2>
<p><b>gdnsd</b>(8), <b>gdnsd.config</b>(5), <b>gdnsd.zonefile</b>(5)</p>
<p>The gdnsd manual.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2012 Brandon L Black &lt;blblack@gmail.com&gt;</p>
<p>This file is part of gdnsd.</p>
<p>gdnsd is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>gdnsd is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with gdnsd. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
