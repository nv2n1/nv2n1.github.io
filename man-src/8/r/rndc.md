---
title: "rndc(8)"
name: "rndc"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rndc/"
description: "rndc – name server control utility"
---

<p>rndc – name server control utility</p> <h2>SYNOPSIS</h2>
<pre><code>rndc [-b source-address] [-c config-file]
    [-k key-file] [-s server] [-p port] [-q]
    [-r] [-V] [-y server_key] [[-4] | [-6]]
    {command}</code></pre><h2>DESCRIPTION</h2>
<p><b>rndc</b> controls the operation of a name server. If <b>rndc</b> is invoked with no command line options or arguments, it prints a short summary of the supported commands and the available options and their arguments.</p>
<p><b>rndc</b> communicates with the name server over a TCP connection, sending commands authenticated with digital signatures. In the current versions of <b>rndc</b> and <b>named</b> &lt;#std-iscman-named&gt;, the only supported authentication algorithms are HMAC-MD5 (for compatibility), HMAC-SHA1, HMAC-SHA224, HMAC-SHA256 (default), HMAC-SHA384, and HMAC-SHA512. They use a shared secret on each end of the connection, which provides TSIG-style authentication for the command request and the name server's response. All commands sent over the channel must be signed by a server_key known to the server.</p>
<p><b>rndc</b> reads a configuration file to determine how to contact the name server and decide what algorithm and key it should use.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-4</b></dt> 
<dd>This option indicates use of IPv4 only.</dd>
</dl><dl> 
<dt><b>-6</b></dt> 
<dd>This option indicates use of IPv6 only.</dd>
</dl><dl> 
<dt><b>-b source-address</b></dt> 
<dd>This option indicates <b>source-address</b> as the source address for the connection to the server. Multiple instances are permitted, to allow setting of both the IPv4 and IPv6 source addresses.</dd>
</dl><dl> 
<dt><b>-c config-file</b></dt> 
<dd>This option indicates <b>config-file</b> as the configuration file instead of the default, <b>/etc/bind/rndc.conf</b>.</dd>
</dl><dl> 
<dt><b>-k key-file</b></dt> 
<dd>This option indicates <b>key-file</b> as the key file instead of the default, <b>/etc/bind/rndc.key</b>. The key in <b>/etc/bind/rndc.key</b> is used to authenticate commands sent to the server if the config-file does not exist.</dd>
</dl><dl> 
<dt><b>-s server</b></dt> 
<dd><b>server</b> is the name or address of the server which matches a server statement in the configuration file for <b>rndc</b>. If no server is supplied on the command line, the host named by the default-server clause in the options statement of the <b>rndc</b> configuration file is used.</dd>
</dl><dl> 
<dt><b>-p port</b></dt> 
<dd>This option instructs BIND 9 to send commands to TCP port <b>port</b> instead of its default control channel port, 953.</dd>
</dl><dl> 
<dt><b>-q</b></dt> 
<dd>This option sets quiet mode, where message text returned by the server is not printed unless there is an error.</dd>
</dl><dl> 
<dt><b>-r</b></dt> 
<dd>This option instructs <b>rndc</b> to print the result code returned by <b>named</b> &lt;#std-iscman-named&gt; after executing the requested command (e.g., ISC_R_SUCCESS, ISC_R_FAILURE, etc.).</dd>
</dl><dl> 
<dt><b>-t timeout</b></dt> 
<dd>This option sets the idle timeout period for <b>rndc</b> to <b>timeout</b> seconds. The default is 60 seconds, and the maximum settable value is 86400 seconds (1 day). If set to 0, there is no timeout.</dd>
</dl><dl> 
<dt><b>-V</b></dt> 
<dd>This option enables verbose logging.</dd>
</dl><dl> 
<dt><b>-y server_key</b></dt> 
<dd>This option indicates use of the key <b>server_key</b> from the configuration file. For control message validation to succeed, <b>server_key</b> must be known by <b>named</b> &lt;#std-iscman-named&gt; with the same algorithm and secret string. If no <b>server_key</b> is specified, <b>rndc</b> first looks for a key clause in the server statement of the server being used, or if no server statement is present for that host, then in the default-key clause of the options statement. Note that the configuration file contains shared secrets which are used to send authenticated control commands to name servers, and should therefore not have general read or write access.</dd>
</dl><h2>COMMANDS</h2>
<p>A list of commands supported by <b>rndc</b> can be seen by running <b>rndc</b> without arguments.</p>
<p>Currently supported commands are:</p> <dl> 
<dt><b>addzone zone [class [view]] configuration</b></dt> 
<dd>This command adds a zone while the server is running. This command requires the <b>allow-new-zones</b> option to be set to <b>yes</b>. The configuration string specified on the command line is the zone configuration text that would ordinarily be placed in <b>named.conf</b> &lt;#std-iscman-named.conf&gt;. <p>The configuration is saved in a file called <b>viewname.nzf</b> (or, if <b>named</b> &lt;#std-iscman-named&gt; is compiled with liblmdb, an LMDB database file called <b>viewname.nzd</b>). <b>viewname</b> is the name of the view, unless the view name contains characters that are incompatible with use as a file name, in which case a cryptographic hash of the view name is used instead. When <b>named</b> &lt;#std-iscman-named&gt; is restarted, the file is loaded into the view configuration so that zones that were added can persist after a restart.</p> <p>This sample <b>addzone</b> command adds the zone <b>example.com</b> to the default view:</p> <p><b>rndc addzone example.com '{ type primary; file &quot;example.com.db&quot;; };'</b></p> <p>(Note the brackets around and semi-colon after the zone configuration text.)</p> <p>See also <b>rndc delzone</b> and <b>rndc modzone</b>.</p> </dd>
</dl><dl> 
<dt><b>delzone [-clean] zone [class [view]]</b></dt> 
<dd>This command deletes a zone while the server is running. <p>If the <b>-clean</b> argument is specified, the zone's master file (and journal file, if any) are deleted along with the zone. Without the <b>-clean</b> option, zone files must be deleted manually. (If the zone is of type <b>secondary</b> or <b>stub</b>, the files needing to be removed are reported in the output of the <b>rndc delzone</b> command.)</p> <p>If the zone was originally added via <b>rndc addzone</b>, then it is removed permanently. However, if it was originally configured in <b>named.conf</b> &lt;#std-iscman-named.conf&gt;, then that original configuration remains in place; when the server is restarted or reconfigured, the zone is recreated. To remove it permanently, it must also be removed from <b>named.conf</b> &lt;#std-iscman-named.conf&gt;.</p> <p>See also <b>rndc addzone</b> and <b>rndc modzone</b>.</p> </dd>
</dl><dl> 
<dt><b>dnssec</b></dt> 
<dd>The following commands allow you to interact with the &quot;dnssec-policy&quot; of a given zone.</dd>
</dl> <dl> 
<dt><b>-checkds [-key id [-alg algorithm]] [-when time] (published | withdrawn) zone [class [view]]</b></dt> 
<dd>This command informs <b>named</b> &lt;#std-iscman-named&gt; that the DS for a specified zone's key-signing key (KSK) has been confirmed to be published in, or withdrawn from, the parent zone. This is required in order to complete a KSK rollover. The <b>-key id</b> and <b>-alg algorithm</b> arguments can be used to specify a particular KSK, if necessary; if there is only one key acting as a KSK for the zone, these arguments can be omitted. The time of publication or withdrawal for the DS is set to the current time by default, but can be overridden to a specific time with the argument <b>-when time</b>, where <b>time</b> is expressed in YYYYMMDDHHMMSS notation.</dd>
</dl>

<dl> 
<dt><b>-rollover -key id [-alg algorithm] [-when time] zone [class [view]]</b></dt> 
<dd>This command allows you to schedule key rollover for a specific key (overriding the original key lifetime). The <b>-key id</b> and <b>-alg algorithm</b> arguments specify which key to roll. The time to start the rollover can be set with <b>-when time</b>, where <b>time</b> is expressed in YYYYMMDDHHMMSS. If not set the rollover will start immediately.</dd>
</dl>

<dl> 
<dt><b>-status [-v] zone [class [view]]</b></dt> 
<dd>This command shows the DNSSEC signing state for the specified zone. Adding <b>-v</b> also lists no longer used keys and shows the key states of the keys.</dd>
</dl>

<dl> 
<dt><b>-step zone [class [view]]</b></dt> 
<dd>This command sends a signal to an instance of <b>named</b> &lt;#std-iscman-named&gt; for a zone configured with <b>dnssec-policy</b> in manual mode, telling it to continue with the operations that had previously been blocked but logged. This gives the human operator a chance to review the log messages, understand what will happen next and then, using <b>rndc dnssec -step</b>, to inform <b>named</b> &lt;#std-iscman-named&gt; to proceed to the next stage.</dd>
</dl>
<dl> 
<dt><b>dnstap (-reopen | -roll [number])</b></dt> 
<dd>This command closes and re-opens DNSTAP output files. <p><b>rndc dnstap -reopen</b> allows the output file to be renamed externally, so that <b>named</b> &lt;#std-iscman-named&gt; can truncate and re-open it.</p> <p><b>rndc dnstap -roll</b> causes the output file to be rolled automatically, similar to log files. The most recent output file has &quot;.0&quot; appended to its name; the previous most recent output file is moved to &quot;.1&quot;, and so on. If <b>number</b> is specified, then the number of backup log files is limited to that number.</p> </dd>
</dl><dl> 
<dt><b>dumpdb [-all | -cache | -zones | -adb | -bad | -expired | -fail] [view ...]</b></dt> 
<dd>This command dumps the server's caches (default) and/or zones to the dump file for the specified views. If no view is specified, all views are dumped. (See the <b>dump-file</b> option in the BIND 9 Administrator Reference Manual.)</dd>
</dl><dl> 
<dt><b>fetchlimit [view]</b></dt> 
<dd>This command dumps a list of servers that are currently being rate-limited as a result of <b>fetches-per-server</b> settings, and a list of domain names that are currently being rate-limited as a result of <b>fetches-per-zone</b> settings.</dd>
</dl><dl> 
<dt><b>flush</b></dt> 
<dd>This command flushes the server's cache.</dd>
</dl><dl> 
<dt><b>flushname name [view]</b></dt> 
<dd>This command flushes the given name from the view's DNS cache and, if applicable, from the view's nameserver address database, bad server cache, and SERVFAIL cache.</dd>
</dl><dl> 
<dt><b>flushtree name [view]</b></dt> 
<dd>This command flushes the given name, and all of its subdomains, from the view's DNS cache, address database, bad server cache, and SERVFAIL cache.</dd>
</dl><dl> 
<dt><b>freeze [zone [class [view]]]</b></dt> 
<dd>This command suspends updates to a dynamic zone. If no zone is specified, then all zones are suspended. This allows manual edits to be made to a zone normally updated by dynamic update, and causes changes in the journal file to be synced into the master file. All dynamic update attempts are refused while the zone is frozen. <p>See also <b>rndc thaw</b>.</p> </dd>
</dl><dl> 
<dt><b>halt [-p]</b></dt> 
<dd>This command stops the server immediately. Recent changes made through dynamic update or IXFR are not saved to the master files, but are rolled forward from the journal files when the server is restarted. If <b>-p</b> is specified, <b>named</b> &lt;#std-iscman-named&gt;'s process ID is returned. This allows an external process to determine when <b>named</b> &lt;#std-iscman-named&gt; has completed halting. <p>See also <b>rndc stop</b>.</p> </dd>
</dl><dl> 
<dt><b>skr -import file zone [class [view]]</b></dt> 
<dd>This command allows you to import a SKR file for the specified zone, to support offline KSK signing.</dd>
</dl><dl> 
<dt><b>loadkeys [zone [class [view]]]</b></dt> 
<dd>This command fetches all DNSSEC keys for the given zone from the key directory. If they are within their publication period, they are merged into the zone's DNSKEY RRset. Unlike <b>rndc sign</b>, however, the zone is not immediately re-signed by the new keys, but is allowed to incrementally re-sign over time. <p>This command requires that the zone be configured with a <b>dnssec-policy</b>.</p> </dd>
</dl><dl> 
<dt><b>managed-keys (status | refresh | sync | destroy) [class [view]]</b></dt> 
<dd>This command inspects and controls the &quot;managed-keys&quot; database which handles <b>RFC 5011</b> &lt;https://datatracker.ietf.org/doc/html/rfc5011.html&gt; DNSSEC trust anchor maintenance. If a view is specified, these commands are applied to that view; otherwise, they are applied to all views.</dd>
</dl> <ul> <li>When run with the <b>status</b> keyword, this prints the current status of the managed-keys database.</li> <li>When run with the <b>refresh</b> keyword, this forces an immediate refresh query to be sent for all the managed keys, updating the managed-keys database if any new keys are found, without waiting the normal refresh interval.</li> <li>When run with the <b>sync</b> keyword, this forces an immediate dump of the managed-keys database to disk (in the file <b>managed-keys.bind</b> or (<b>viewname.mkeys</b>). This synchronizes the database with its journal file, so that the database's current contents can be inspected visually.</li> <li>When run with the <b>destroy</b> keyword, the managed-keys database is shut down and deleted, and all key maintenance is terminated. This command should be used only with extreme caution. <p>Existing keys that are already trusted are not deleted from memory; DNSSEC validation can continue after this command is used. However, key maintenance operations cease until <b>named</b> &lt;#std-iscman-named&gt; is restarted or reconfigured, and all existing key maintenance states are deleted.</p> <p>Running <b>rndc reconfig</b> or restarting <b>named</b> &lt;#std-iscman-named&gt; immediately after this command causes key maintenance to be reinitialized from scratch, just as if the server were being started for the first time. This is primarily intended for testing, but it may also be used, for example, to jumpstart the acquisition of new keys in the event of a trust anchor rollover, or as a brute-force repair for key maintenance problems.</p> </li>
</ul>
<dl> 
<dt><b>memprof [(on | off | dump)]</b></dt> 
<dd>This command controls memory profiling. To have any effect, <b>named</b> &lt;#std-iscman-named&gt; must be built with jemalloc, the library have profiling support enabled and run with the <b>prof:true</b> allocator configuration. (either via <b>MALLOC_CONF</b> or <b>/etc/malloc.conf</b>) <p>The <b>prof_active:false</b> option is recommended to ensure the profiling overhead does not affect <b>named</b> &lt;#std-iscman-named&gt; when not needed.</p> <p>The <b>on</b> and <b>off</b> options will start and stop the jemalloc memory profiling respectively. When run with the <i>dump</i> option, <b>named</b> &lt;#std-iscman-named&gt; will dump the profile to the working directory. The name will be chosen automatically by jemalloc.</p> </dd>
</dl><dl> 
<dt><b>modzone zone [class [view]] configuration</b></dt> 
<dd>This command modifies the configuration of a zone while the server is running. This command requires the <b>allow-new-zones</b> option to be set to <b>yes</b>. As with <b>addzone</b>, the configuration string specified on the command line is the zone configuration text that would ordinarily be placed in <b>named.conf</b> &lt;#std-iscman-named.conf&gt;. <p>If the zone was originally added via <b>rndc addzone</b>, the configuration changes are recorded permanently and are still in effect after the server is restarted or reconfigured. However, if it was originally configured in <b>named.conf</b> &lt;#std-iscman-named.conf&gt;, then that original configuration remains in place; when the server is restarted or reconfigured, the zone reverts to its original configuration. To make the changes permanent, it must also be modified in <b>named.conf</b> &lt;#std-iscman-named.conf&gt;.</p> <p>See also <b>rndc addzone</b> and <b>rndc delzone</b>.</p> </dd>
</dl><dl> 
<dt><b>notify zone [class [view]]</b></dt> 
<dd>This command resends NOTIFY messages for the zone.</dd>
</dl><dl> 
<dt><b>notrace</b></dt> 
<dd>This command sets the server's debugging level to 0. <p>See also <b>rndc trace</b>.</p> </dd>
</dl><dl> 
<dt><b>nta [(-class class | -dump | -force | -remove | -lifetime duration)] domain [view]</b></dt> 
<dd>This command sets a DNSSEC negative trust anchor (NTA) for <b>domain</b>, with a lifetime of <b>duration</b>. The default lifetime is configured in <b>named.conf</b> &lt;#std-iscman-named.conf&gt; via the <b>nta-lifetime</b> option, and defaults to one hour. The lifetime cannot exceed one week. <p>A negative trust anchor selectively disables DNSSEC validation for zones that are known to be failing because of misconfiguration rather than an attack. When data to be validated is at or below an active NTA (and above any other configured trust anchors), <b>named</b> &lt;#std-iscman-named&gt; aborts the DNSSEC validation process and treats the data as insecure rather than bogus. This continues until the NTA's lifetime has elapsed.</p> <p>NTAs persist across restarts of the <b>named</b> &lt;#std-iscman-named&gt; server. The NTAs for a view are saved in a file called <b>name.nta</b>, where <b>name</b> is the name of the view; if it contains characters that are incompatible with use as a file name, a cryptographic hash is generated from the name of the view.</p> <p>An existing NTA can be removed by using the <b>-remove</b> option.</p> <p>An NTA's lifetime can be specified with the <b>-lifetime</b> option. TTL-style suffixes can be used to specify the lifetime in seconds, minutes, or hours. If the specified NTA already exists, its lifetime is updated to the new value. Setting <b>lifetime</b> to zero is equivalent to <b>-remove</b>.</p> <p>If <b>-dump</b> is used, any other arguments are ignored and a list of existing NTAs is printed. Note that this may include NTAs that are expired but have not yet been cleaned up.</p> <p>Normally, <b>named</b> &lt;#std-iscman-named&gt; periodically tests to see whether data below an NTA can now be validated (see the <b>nta-recheck</b> option in the Administrator Reference Manual for details). If data can be validated, then the NTA is regarded as no longer necessary and is allowed to expire early. The <b>-force</b> parameter overrides this behavior and forces an NTA to persist for its entire lifetime, regardless of whether data could be validated if the NTA were not present.</p> <p>The view class can be specified with <b>-class</b>. The default is class <b>IN</b>, which is the only class for which DNSSEC is currently supported.</p> <p>All of these options can be shortened, i.e., to <b>-l</b>, <b>-r</b>, <b>-d</b>, <b>-f</b>, and <b>-c</b>.</p> <p>Unrecognized options are treated as errors. To refer to a domain or view name that begins with a hyphen, use a double-hyphen (--) on the command line to indicate the end of options.</p> </dd>
</dl><dl> 
<dt><b>querylog [(on | off)]</b></dt> 
<dd>This command enables or disables query logging. For backward compatibility, this command can also be used without an argument to toggle query logging on and off. <p>Query logging can also be enabled by explicitly directing the <b>queries</b> <b>category</b> to a <b>channel</b> in the <b>logging</b> section of <b>named.conf</b> &lt;#std-iscman-named.conf&gt;, or by specifying <b>querylog yes;</b> in the <b>options</b> section of <b>named.conf</b> &lt;#std-iscman-named.conf&gt;.</p> </dd>
</dl><dl> 
<dt><b>reconfig</b></dt> 
<dd>This command reloads the configuration file and loads new zones, but does not reload existing zone files even if they have changed. This is faster than a full <b>rndc reload</b> when there is a large number of zones, because it avoids the need to examine the modification times of the zone files.</dd>
</dl><dl> 
<dt><b>recursing</b></dt> 
<dd>This command dumps the list of queries <b>named</b> &lt;#std-iscman-named&gt; is currently recursing on, and the list of domains to which iterative queries are currently being sent. <p>The first list includes all unique clients that are waiting for recursion to complete, including the query that is awaiting a response and the timestamp (seconds since the Unix epoch) of when named started processing this client query.</p> <p>The second list comprises of domains for which there are active (or recently active) fetches in progress. It reports the number of active fetches for each domain and the number of queries that have been passed (allowed) or dropped (spilled) as a result of the <b>fetches-per-zone</b> limit. (Note: these counters are not cumulative over time; whenever the number of active fetches for a domain drops to zero, the counter for that domain is deleted, and the next time a fetch is sent to that domain, it is recreated with the counters set to zero).</p> </dd>
</dl><dl> 
<dt><b>refresh zone [class [view]]</b></dt> 
<dd>This command schedules zone maintenance for the given zone.</dd>
</dl><dl> 
<dt><b>reload</b></dt> 
<dd>This command reloads the configuration file and zones.</dd>
</dl> <dl> 
<dt><b>zone [class [view]]</b></dt> 

</dl>
<p>If a zone is specified, this command reloads only the given zone. If no zone is specified, the reloading happens asynchronously.</p><dl> 
<dt><b>reset-stats &lt;counter-name ...&gt;</b></dt> 
<dd>This command resets the requested statistics counters. <p>At least one counter name must be provided. Currently the following counters are supported: <b>recursive-high-water</b>, <b>tcp-high-water</b>.</p> </dd>
</dl><dl> 
<dt><b>responselog [on | off]</b></dt> 
<dd>This command enables or disables response logging. For backward compatibility, this command can also be used without an argument to toggle response logging on and off. <p>Unlike query logging, response logging cannot be enabled by explicitly directing the <b>responses</b> <b>category</b> to a <b>channel</b> in the <b>logging</b> section of <b>named.conf</b> &lt;#std-iscman-named.conf&gt;, but it can still be enabled by specifying <b>responselog yes;</b> in the <b>options</b> section of <b>named.conf</b> &lt;#std-iscman-named.conf&gt;.</p> </dd>
</dl><dl> 
<dt><b>retransfer [-force] zone [class [view]]</b></dt> 
<dd>This command retransfers the given secondary zone from the primary server. <p>If the zone is configured to use <b>inline-signing</b>, the signed version of the zone is discarded; after the retransfer of the unsigned version is complete, the signed version is regenerated with new signatures. With the optional <b>-force</b> argument provided if there is an ongoing zone transfer it will be aborted before a new zone transfer is scheduled.</p> </dd>
</dl><dl> 
<dt><b>scan</b></dt> 
<dd>This command scans the list of available network interfaces for changes, without performing a full <b>rndc reconfig</b> or waiting for the <b>interface-interval</b> timer.</dd>
</dl><dl> 
<dt><b>secroots [-] [view ...]</b></dt> 
<dd>This command dumps the security roots (i.e., trust anchors configured via <b>trust-anchors</b>, or the <b>managed-keys</b> or <b>trusted-keys</b> statements [both deprecated], or <b>dnssec-validation auto</b>) and negative trust anchors for the specified views. If no view is specified, all views are dumped. Security roots indicate whether they are configured as trusted keys, managed keys, or initializing managed keys (managed keys that have not yet been updated by a successful key refresh query). <p>If the first argument is <b>-</b>, then the output is returned via the <b>rndc</b> response channel and printed to the standard output. Otherwise, it is written to the secroots dump file, which defaults to <b>named.secroots</b>, but can be overridden via the <b>secroots-file</b> option in <b>named.conf</b> &lt;#std-iscman-named.conf&gt;.</p> <p>See also <b>rndc managed-keys</b>.</p> </dd>
</dl><dl> 
<dt><b>serve-stale (on | off | reset | status) [class [view]]</b></dt> 
<dd>This command enables, disables, resets, or reports the current status of the serving of stale answers as configured in <b>named.conf</b> &lt;#std-iscman-named.conf&gt;. <p>If serving of stale answers is disabled by <b>rndc-serve-stale off</b>, then it remains disabled even if <b>named</b> &lt;#std-iscman-named&gt; is reloaded or reconfigured. <b>rndc</b> <b>serve-stale reset</b> restores the setting as configured in <b>named.conf</b> &lt;#std-iscman-named.conf&gt;.</p> <p><b>rndc serve-stale status</b> reports whether caching and serving of stale answers is currently enabled or disabled. It also reports the values of <b>stale-answer-ttl</b> and <b>max-stale-ttl</b>.</p> </dd>
</dl><dl> 
<dt><b>showzone zone [class [view]]</b></dt> 
<dd>If the server is configured with <b>allow-new-zones</b> set to <b>yes</b>, then this command prints the configuration of a running zone. <p>See also <b>rndc addzone</b>, <b>rndc modzone</b>. and <b>rndc delzone</b>.</p> </dd>
</dl><dl> 
<dt><b>sign zone [class [view]]</b></dt> 
<dd>This command fetches all DNSSEC keys for the given zone from the key directory (see the <b>key-directory</b> option in the BIND 9 Administrator Reference Manual). If they are within their publication period, they are merged into the zone's DNSKEY RRset. If the DNSKEY RRset is changed, then the zone is automatically re-signed with the new key set. This will replace signatures of inactive keys with signatures from active keys, and update signatures that expire within the refresh interval. <p>This command requires that the zone be configured with a <b>dnssec-policy</b>.</p> <p>See also <b>rndc loadkeys</b>.</p> </dd>
</dl><dl> 
<dt><b>signing [(-list | -clear keyid/algorithm | -clear all | -nsec3param (parameters | none) | -serial value) zone [class [view]]</b></dt> 
<dd>This command lists, edits, or removes the DNSSEC signing-state records for the specified zone. The status of ongoing DNSSEC operations, such as signing or generating NSEC3 chains, is stored in the zone in the form of DNS resource records of type <b>sig-signing-type</b>. <b>rndc signing -list</b> converts these records into a human-readable form, indicating which keys are currently signing or have finished signing the zone, and which NSEC3 chains are being created or removed. <p><b>rndc signing -clear</b> can remove a single key (specified in the same format that <b>rndc signing -list</b> uses to display it), or all keys. In either case, only completed keys are removed; any record indicating that a key has not yet finished signing the zone is retained.</p> <p><b>rndc signing -nsec3param</b> sets the NSEC3 parameters for a zone. This is the only supported mechanism for using NSEC3 with <b>inline-signing</b> zones. Parameters are specified in the same format as an NSEC3PARAM resource record: <b>hash algorithm</b>, <b>flags</b>, <b>iterations</b>, and <b>salt</b>, in that order.</p> <p>Currently, the only defined value for <b>hash algorithm</b> is <b>1</b>, representing SHA-1. The <b>flags</b> may be set to <b>0</b> or <b>1</b>, depending on whether the opt-out bit in the NSEC3 chain should be set. <b>iterations</b> defines the number of additional times to apply the algorithm when generating an NSEC3 hash. The <b>salt</b> is a string of data expressed in hexadecimal, a hyphen (<b>-</b>) if no salt is to be used, or the keyword <b>auto</b>, which causes <b>named</b> &lt;#std-iscman-named&gt; to generate a random 64-bit salt.</p> <p>The only recommended configuration is <b>rndc signing -nsec3param 1 0 0 - zone</b>, i.e. no salt, no additional iterations, no opt-out.</p> <p><b>Warning:</b></p> </dd>
</dl> <p>Do not use extra iterations, salt, or opt-out unless all their implications are fully understood. A higher number of iterations causes interoperability problems and opens servers to CPU-exhausting DoS attacks.</p><p><b>rndc signing -nsec3param none</b> removes an existing NSEC3 chain and replaces it with NSEC.</p>
<p><b>rndc signing -serial value</b> sets the serial number of the zone to <b>value</b>. If the value would cause the serial number to go backwards, it is rejected. The primary use of this parameter is to set the serial number on inline signed zones.</p><dl> 
<dt><b>stats</b></dt> 
<dd>This command writes server statistics to the statistics file. (See the <b>statistics-file</b> option in the BIND 9 Administrator Reference Manual.)</dd>
</dl><dl> 
<dt><b>status</b></dt> 
<dd>This command displays the status of the server. Note that the number of zones includes the internal <b>bind/CH</b> zone and the default <b>./IN</b> hint zone, if there is no explicit root zone configured.</dd>
</dl><dl> 
<dt><b>stop -p</b></dt> 
<dd>This command stops the server, making sure any recent changes made through dynamic update or IXFR are first saved to the master files of the updated zones. If <b>-p</b> is specified, <b>named</b> &lt;#std-iscman-named&gt;'s process ID is returned. This allows an external process to determine when <b>named</b> &lt;#std-iscman-named&gt; has completed stopping. <p>See also <b>rndc halt</b>.</p> </dd>
</dl><dl> 
<dt><b>sync -clean [zone [class [view]]]</b></dt> 
<dd>This command syncs changes in the journal file for a dynamic zone to the master file. If the &quot;-clean&quot; option is specified, the journal file is also removed. If no zone is specified, then all zones are synced.</dd>
</dl><dl> 
<dt><b>tcp-timeouts [initial idle keepalive advertised]</b></dt> 
<dd>When called without arguments, this command displays the current values of the <b>tcp-initial-timeout</b>, <b>tcp-idle-timeout</b>, <b>tcp-keepalive-timeout</b>, and <b>tcp-advertised-timeout</b> options. When called with arguments, these values are updated. This allows an administrator to make rapid adjustments when under a denial-of-service (DoS) attack. See the descriptions of these options in the BIND 9 Administrator Reference Manual for details of their use.</dd>
</dl><dl> 
<dt><b>thaw [zone [class [view]]]</b></dt> 
<dd>This command enables updates to a frozen dynamic zone. If no zone is specified, then all frozen zones are enabled. This causes the server to reload the zone from disk, and re-enables dynamic updates after the load has completed. After a zone is thawed, dynamic updates are no longer refused. If the zone has changed and the <b>ixfr-from-differences</b> option is in use, the journal file is updated to reflect changes in the zone. Otherwise, if the zone has changed, any existing journal file is removed. If no zone is specified, the reloading happens asynchronously. <p>See also <b>rndc freeze</b>.</p> </dd>
</dl><dl> 
<dt><b>trace [level]</b></dt> 
<dd>If no level is specified, this command increments the server's debugging level by one.</dd>
</dl> <dl> 
<dt><b>level</b></dt> 
<dd>If specified, this command sets the server's debugging level to the provided value.</dd>
</dl>
<p>See also <b>rndc notrace</b>.</p><dl> 
<dt><b>validation (on | off | status) [view ...]</b></dt> 
<dd>This command enables, disables, or checks the current status of DNSSEC validation. By default, validation is enabled. <p>The cache is flushed when validation is turned on or off to avoid using data that might differ between states.</p> </dd>
</dl><dl> 
<dt><b>zonestatus zone [class [view]]</b></dt> 
<dd>This command displays the current status of the given zone, including the master file name and any include files from which it was loaded, when it was most recently loaded, the current serial number, the number of nodes, whether the zone supports dynamic updates, whether the zone is DNSSEC signed, whether it uses automatic DNSSEC key management or inline signing, and the scheduled refresh or expiry times for the zone. <p>See also <b>rndc showzone</b>.</p> </dd>
</dl><p><b>rndc</b> commands that specify zone names, such as <b>reload</b> <b>retransfer</b>, or <b>zonestatus</b>, can be ambiguous when applied to zones of type <b>redirect</b>. Redirect zones are always called <b>.</b>, and can be confused with zones of type <b>hint</b> or with secondary copies of the root zone. To specify a redirect zone, use the special zone name <b>-redirect</b>, without a trailing period. (With a trailing period, this would specify a zone called &quot;-redirect&quot;.)</p> <h2>LIMITATIONS</h2>
<p>There is currently no way to provide the shared secret for a <b>server_key</b> without using the configuration file.</p>
<p>Several error messages could be clearer.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-rndc-conf/">rndc.conf</a>(5)</b> &lt;#std-iscman-rndc.conf&gt;, <b><a href="/docs/linux/man/8-rndc-confgen/">rndc-confgen</a>(8)</b> &lt;#std-iscman-rndc-confgen&gt;, <b><a href="/docs/linux/man/8-named/">named</a>(8)</b> &lt;#std-iscman-named&gt;, <b><a href="/docs/linux/man/5-named-conf/">named.conf</a>(5)</b> &lt;#std-iscman-named.conf&gt;, BIND 9 Administrator Reference Manual.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
