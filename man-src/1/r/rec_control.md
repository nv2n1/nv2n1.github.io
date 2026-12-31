---

title: "rec_control(1)"
name: "rec_control"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rec_control/"
description: "rec_control – Command line tool to control a running Recursor"
---

<p>rec_control – Command line tool to control a running Recursor</p> <h2>SYNOPSIS</h2>
<pre><code>rec_control [OPTION]... COMMAND [COMMAND-OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><b>rec_control</b> allows the operator to query and control a running instance of the PowerDNS Recursor.</p>
<p><b>rec_control</b> talks to the recursor via a the 'controlsocket'. Which is usually located in <b>/var/run</b> . The <i>--socket-dir</i> or the <i>--config-dir</i> and <i>--config-name</i> switches control to which process <b>rec_control</b> connects.</p> <h2>EXAMPLES</h2>
<p>To see if the Recursor is alive, run:</p> 
<pre># rec_control ping
</pre>
<p>To stop the recursor by hand, run:</p> 
<pre># rec_control quit
</pre>
<p>To dump the caches to disk, execute:</p> 
<pre># rec_control dump-cache /tmp/the-cache
</pre>
<p><b>NOTE:</b></p> <p>Before version 4.5.0, for each command that writes to a file, <b>pdns_recursor</b> would open the file to write to. Starting with 4.5.0, the files are opened by the <b>rec_control</b> command itself using the credentials and the current working directory of the user running <b>rec_control</b>. A single minus <i>-</i> can be used as a filename to write the data to the standard output stream.</p><h2>OPTIONS</h2> <dl> 
<dt><b>--help</b></dt> 
<dd>provide this helpful message.</dd> 
<dt><b>--config-dir<b>=</b></b><i><b>&lt;path&gt;</b></i></dt> 
<dd>Directory where the recursor.conf lives.</dd> 
<dt><b>--config-name<b>=</b></b><i><b>&lt;name&gt;</b></i></dt> 
<dd>Name of the virtual configuration.</dd> 
<dt><b>--socket-dir<b>=</b></b><i><b>&lt;path&gt;</b></i></dt> 
<dd>Where the controlsocket will live, please use <b>--config-dir</b> instead.</dd> 
<dt><b>--socket-pid<b>=</b></b><i><b>&lt;pid&gt;</b></i></dt> 
<dd>When running in SMP mode, pid of <b>pdns_recursor</b> to control.</dd> 
<dt><b>--timeout<b>=</b></b><i><b>&lt;num&gt;</b></i></dt> 
<dd>Number of seconds to wait for the remote PowerDNS Recursor to respond.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version number of this program. Note that the <b>version</b> command shows the version of the running recursor.</dd>
</dl><h2>COMMANDS</h2> <dl> 
<dt><b>add-cookies-unsupported <i>IP</i> [<i>IP</i>...]</b></dt> 
<dd>Add non-expiring IPs of servers that do not support cookies to the cookie table. Optionally <i>IP:port</i> can be specified, the default is to use port 53. The listed addresses will be placed as <b>Unsupported</b> in the cookie support table and will not be pruned.</dd> 
<dt><b>add-dont-throttle-names <i>NAME</i> [<i>NAME</i>...]</b></dt> 
<dd>Add names for nameserver domains that may not be throttled.</dd> 
<dt><b>add-dont-throttle-netmasks <i>NETMASK</i> [<i>NETMASK</i>...]</b></dt> 
<dd>Add netmasks for nameservers that may not be throttled.</dd> 
<dt><b>add-nta <i>DOMAIN</i> [<i>REASON</i>]</b></dt> 
<dd>Add a Negative Trust Anchor for <i>DOMAIN</i>, suffixed optionally with <i>REASON</i>.</dd> 
<dt><b>add-ta <i>DOMAIN</i> <i>DSRECORD</i></b></dt> 
<dd>Add a Trust Anchor for <i>DOMAIN</i> with DS record data <i>DSRECORD</i>. This adds the new Trust Anchor to the existing set of Trust Anchors for <i>DOMAIN</i>.</dd> 
<dt><b>current-queries</b></dt> 
<dd>Shows the currently active queries.</dd> 
<dt><b>clear-cookies [<i>IP</i>...]</b></dt> 
<dd>Remove entries from cookie table. If <i>IP</i> is <b>*</b>, remove all. Optionally <i>IP:port</i> can be specified, the default is to use port 53.</dd> 
<dt><b>clear-dont-throttle-names <i>NAME</i> [<i>NAME</i>...]</b></dt> 
<dd>Remove names that are not allowed to be throttled. If <i>NAME</i> is <b>*</b>, remove all</dd> 
<dt><b>clear-dont-throttle-netmasks <i>NETMASK</i> [<i>NETMASK</i>...]</b></dt> 
<dd>Remove netmasks that are not allowed to be throttled. If <i>NETMASK</i> is <b>*</b>, remove all</dd> 
<dt><b>clear-nta <i>DOMAIN</i>...</b></dt> 
<dd>Remove Negative Trust Anchor for one or more <i>DOMAIN</i>s. Set domain to <b>*</b> to remove all NTA's.</dd> 
<dt><b>clear-ta [<i>DOMAIN</i>]...</b></dt> 
<dd>Remove Trust Anchor for one or more <i>DOMAIN</i>s. Note that removing the root trust anchor is not possible.</dd> 
<dt><b>dump-cache <i>FILENAME</i> [<i>TYPE</i>...]</b></dt> 
<dd>Dumps caches to <i>FILENAME</i>. This file should not exist already, PowerDNS will refuse to overwrite it. While dumping, the recursor might not answer questions. <p>If no <i>TYPE</i> is specified the record cache, the negative cache, the packet cache and the aggressive NSEC cache are dumped. To select specific caches specify one or more <i>TYPE*s, separated</i> <i>by spaces. The value of *TYPE</i> can be r, n, p or a.</p> </dd> 
<dt><b>dump-cookies <i>FILENAME</i></b></dt> 
<dd>Dump the cookie store.</dd> 
<dt><b>dump-dot-probe-map <i>FILENAME</i></b></dt> 
<dd>Dump the contents of the DoT probe map to the <i>FILENAME</i> mentioned.</dd> 
<dt><b>dump-edns <i>FILENAME</i></b></dt> 
<dd>Dumps the EDNS status to the filename mentioned. This file should not exist already, PowerDNS will refuse to overwrite it. While dumping, the recursor will not answer questions.</dd> 
<dt><b>dump-failedservers <i>FILENAME</i></b></dt> 
<dd>Dump the contents of the failed server map to the <i>FILENAME</i> mentioned. This file should not exist already, PowerDNS will refuse to overwrite it otherwise. While dumping, the recursor will not answer questions.</dd> 
<dt><b>dump-non-resolving <i>FILENAME</i></b></dt> 
<dd>Dump the contents of the map of nameserver names that did not resolve to an address. This file should not exist already, PowerDNS will refuse to overwrite it otherwise. While dumping, the recursor will not answer questions.</dd> 
<dt><b>dump-nsspeeds <i>FILENAME</i></b></dt> 
<dd>Dumps the nameserver speed statistics to the <i>FILENAME</i> mentioned. This file should not exist already, PowerDNS will refuse to overwrite it. While dumping, the recursor will not answer questions. Statistics are kept per thread, and the dumps end up in the same file.</dd> 
<dt><b>dump-rpz <i>ZONE NAME</i> <i>FILE NAME</i></b></dt> 
<dd>Dumps the content of the RPZ zone named <i>ZONE NAME</i> to the <i>FILENAME</i> mentioned. This file should not exist already, PowerDNS will refuse to overwrite it otherwise. While dumping, the recursor will not answer questions. For details on how RPZ are named see <i>https://docs.powerdns.com/recursor/lua-config/rpz.html#policyname</i>.</dd> 
<dt><b>dump-saved-parent-ns-sets <i>FILE NAME</i></b></dt> 
<dd>Dump the entries of the map containing saved parent NS sets that were successfully used in resolving. The total number of entries is also printed in the header. An entry is saved if the recursor sees that the parent set includes names not in the child set. This is an indication of a misconfigured domain.</dd> 
<dt><b>dump-throttlemap <i>FILENAME</i></b></dt> 
<dd>Dump the contents of the throttle map to the <i>FILENAME</i> mentioned. This file should not exist already, PowerDNS will refuse to overwrite it otherwise. While dumping, the recursor will not answer questions.</dd> 
<dt><b>get <i>STATISTIC</i> [<i>STATISTIC</i>]...</b></dt> 
<dd>Retrieve a statistic. For items that can be queried, see <i>https://docs.powerdns.com/recursor/metrics.html</i>.</dd> 
<dt><b>get-all</b></dt> 
<dd>Retrieve all known statistics.</dd> 
<dt><b>get-dont-throttle-names</b></dt> 
<dd>Get the list of names that are not allowed to be throttled.</dd> 
<dt><b>get-dont-throttle-netmasks</b></dt> 
<dd>Get the list of netmasks that are not allowed to be throttled.</dd> 
<dt><b>get-ntas</b></dt> 
<dd>Get a list of the currently configured Negative Trust Anchors.</dd> 
<dt><b>get-tas</b></dt> 
<dd>Get a list of the currently configured Trust Anchors.</dd> 
<dt><b>get-parameter [<i>KEY</i>]...</b></dt> 
<dd>Retrieves the configuration parameter(s). From version 5.4.0 and if YAML configuration is active, <i>KEY</i> is of the form <b>section[.name]</b> and no keys produces a full dump.</dd> 
<dt><b>get-default-parameter [<i>KEY</i>]...</b></dt> 
<dd>Retrieves the default values of configuration parameter(s). If YAML configuration is active, <i>KEY</i> is of the form <b>section[.name]</b> and no keys produces a full dump.</dd> 
<dt><b>get-proxymapping-stats</b></dt> 
<dd>Get the list of proxy-mapped subnets and associated counters.</dd> 
<dt><b>get-qtypelist</b></dt> 
<dd>Retrieves QType statistics. Queries from cache aren't being counted yet.</dd> 
<dt><b>get-remotelogger-stats</b></dt> 
<dd>Retrieves the remote logger statistics, per type and address.</dd> 
<dt><b>hash-password [<i>WORK-FACTOR</i>]</b></dt> 
<dd>Asks for a password then returns the hashed and salted version, to use as a webserver password or API key. This command does not contact the recursor but does the hashing inside rec_control. An optional scrypt work factor can be specified, in power of two. The default is 1024.</dd> 
<dt><b>help</b></dt> 
<dd>Shows a list of supported commands understood by the running <b>pdns_recursor</b>.</dd> 
<dt><b>list-dnssec-algos</b></dt> 
<dd>List supported (and potentially disabled) DNSSEC algorithms.</dd> 
<dt><b>ping</b></dt> 
<dd>Check if server is alive.</dd> 
<dt><b>quit</b></dt> 
<dd>Request shutdown of the recursor, exiting the process while letting the OS clean up resources.</dd> 
<dt><b>quit-nicely</b></dt> 
<dd>Request nice shutdown of the recursor. This method allows all threads to finish their current work and releases resources before exiting. This is the preferred method to stop the recursor.</dd> 
<dt><b>reload-acls</b></dt> 
<dd>Reloads ACLs.</dd> 
<dt><b>reload-lua-script [<i>FILENAME</i>]</b></dt> 
<dd>(Re)loads Lua script <i>FILENAME</i>. If <i>FILENAME</i> is empty, attempt to reload the currently loaded script. This replaces the script currently loaded.</dd> 
<dt><b>reload-lua-config [<i>FILENAME</i>]</b></dt> 
<dd>(Re)loads Lua configuration <i>FILENAME</i>. If <i>FILENAME</i> is empty, attempt to reload the currently loaded file. Note that <i>FILENAME</i> will be fully executed, any settings changed at runtime that are not modified in this file, will still be active. The effects of reloading do not always take place immediately, as some subsystems reload and replace configuration in an asynchronous way. If YAML settings are used this command will reload the runtime settable parts of the YAML settings.</dd> 
<dt><b>reload-yaml</b></dt> 
<dd>Reload the runtime settable parts of the YAML settings.</dd> 
<dt><b>reload-zones</b></dt> 
<dd>Reload authoritative and forward zones. Retains current configuration in case of errors.</dd> 
<dt><b>set-carbon-server <i>CARBON SERVER</i> [<i>CARBON OURNAME</i>]</b></dt> 
<dd>Set the carbon-server setting to <i>CARBON SERVER</i>. If <i>CARBON OURNAME</i> is not empty, also set the carbon-ourname setting to <i>CARBON OURNAME</i>.</dd> 
<dt><b>set-dnssec-log-bogus <i>SETTING</i></b></dt> 
<dd>Set dnssec-log-bogus setting to <i>SETTING</i>. Set to <b>on</b> or <b>yes</b> to log DNSSEC validation failures and to <b>no</b> or <b>off</b> to disable logging these failures.</dd> 
<dt><b>set-ecs-minimum-ttl <i>NUM</i></b></dt> 
<dd>Set ecs-minimum-ttl-override to <i>NUM</i>.</dd> 
<dt><b>set-max-aggr-nsec-cache-size <i>NUM</i></b></dt> 
<dd>Change the maximum number of entries in the NSEC aggressive cache. If the cache is disabled by setting its size to 0 in the config, the cache size cannot be set by this command. Setting the size to 0 by this command still keeps the cache, but makes it mostly ineffective as it is emptied periodically.</dd> 
<dt><b>set-max-cache-entries <i>NUM</i></b></dt> 
<dd>Change the maximum number of entries in the DNS cache. If reduced, the cache size will start shrinking to this number as part of the normal cache purging process, which might take a while.</dd> 
<dt><b>set-max-packetcache-entries <i>NUM</i></b></dt> 
<dd>Change the maximum number of entries in the packet cache. If reduced, the cache size will start shrinking to this number as part of the normal cache purging process, which might take a while.</dd> 
<dt><b>set-minimum-ttl <i>NUM</i></b></dt> 
<dd>Set minimum-ttl-override to <i>NUM</i>.</dd> 
<dt><b>set-event-trace-enabled <i>NUM</i></b></dt> 
<dd>Set logging of event trace messages, <b>0</b> = disabled, <b>1</b> = protobuf, <b>2</b> = log file, <b>3</b> = protobuf and log file.</dd> 
<dt><b>show-yaml [<i>FILE</i>]</b></dt> 
<dd>Show Yaml representation of old-style config.</dd> 
<dt><b>top-queries</b></dt> 
<dd>Shows the top-20 queries. Statistics are over the last 'stats-ringbuffer-entries' queries.</dd> 
<dt><b>top-pub-queries</b></dt> 
<dd>Shows the top-20 queries grouped by public suffix list. Statistics are over the last 'stats-ringbuffer-entries' queries.</dd> 
<dt><b>top-largeanswer-remotes</b></dt> 
<dd>Shows the top-20 remote hosts causing large answers. Statistics are over the last 'stats-ringbuffer-entries' queries.</dd> 
<dt><b>top-remotes</b></dt> 
<dd>Shows the top-20 most active remote hosts. Statistics are over the last 'stats-ringbuffer-entries' queries.</dd> 
<dt><b>top-servfail-queries</b></dt> 
<dd>Shows the top-20 queries causing servfail responses. Statistics are over the last 'stats-ringbuffer-entries' queries.</dd> 
<dt><b>top-bogus-queries</b></dt> 
<dd>Shows the top-20 queries causing bogus responses. Statistics are over the last 'stats-ringbuffer-entries' queries.</dd> 
<dt><b>top-pub-servfail-queries</b></dt> 
<dd>Shows the top-20 queries causing servfail responses grouped by public suffix list. Statistics are over the last 'stats-ringbuffer-entries' queries.</dd> 
<dt><b>top-pub-bogus-queries</b></dt> 
<dd>Shows the top-20 queries causing bogus responses grouped by public suffix list. Statistics are over the last 'stats-ringbuffer-entries' queries.</dd> 
<dt><b>top-servfail-remotes</b></dt> 
<dd>Shows the top-20 most active remote hosts causing servfail responses. Statistics are over the last 'stats-ringbuffer-entries' queries.</dd> 
<dt><b>top-bogus-remotes</b></dt> 
<dd>Shows the top-20 most active remote hosts causing bogus responses. Statistics are over the last 'stats-ringbuffer-entries' queries.</dd> 
<dt><b>top-timeouts</b></dt> 
<dd>Shows the top-20 most active downstream timeout destinations. Statistics are over the last 'stats-ringbuffer-entries' queries.</dd> 
<dt><b>trace-regex <i>REGEX</i> <i>FILE</i></b></dt> 
<dd>Emit resolution trace for matching queries. No arguments disables tracing. Before version 4.9.0, there was no <i>FILE</i> argument, traces were always written to the log. Starting with version 4.9.0, trace information is written to the file specified, which may be <b>-</b> for the standard out stream. <p>Queries matching this regular expression will generate voluminous tracing output. Be aware that matches from the packet cache will still not generate tracing. To unset the regex, pass <b>trace-regex</b> without a new regex.</p> <p>The regular expression is matched against domain queries terminated with a dot. For example the regex <b>'powerdns.com$'</b> will not match a query for <b>'www.powerdns.com'</b>, since the attempted match will be with <b>'www.powerdns.com.'</b>.</p> <p>In addition, since this is a regular expression, to exclusively match queries for <b>'www.powerdns.com'</b>, one should escape the dots: <b>'^www\.powerdns\.com\.$'</b>. Note that the single quotes prevent further interpretation of the backslashes by the shell.</p> <p>Multiple matches can be chained with the <b>|</b> operator. For example, to match all queries for Dutch (<b>.nl</b>) and German (<b>.de</b>) domain names, use: <b>'\.nl\.$|\.de\.$'</b>.</p> </dd> 
<dt><b>unload-lua-script</b></dt> 
<dd>Unloads Lua script if one was loaded.</dd> 
<dt><b>version</b></dt> 
<dd>Report the version of the running Recursor.</dd> 
<dt><b>wipe-cache <i>DOMAIN</i> [<i>DOMAIN</i>] [...]</b></dt> 
<dd>Wipe entries for <i>DOMAIN</i> (exact name match) from the cache. This is useful if, for example, an important server has a new IP address, but the TTL has not yet expired. Multiple domain names can be passed. <i>DOMAIN</i> can be suffixed with a <b>$</b>. to delete the whole tree from the cache. i.e. <b>powerdns.com$</b> will remove all cached entries under and including the powerdns.com name. <p><b>Note</b>: this command also wipes the negative cache.</p> <p><b>Warning</b>: Don't just wipe &quot;www.somedomain.com&quot;, its NS records or CNAME target may still be undesired, so wipe &quot;somedomain.com&quot; as well.</p> </dd> 
<dt><b>wipe-cache-typed <i>qtype</i> <i>DOMAIN</i> [<i>DOMAIN</i>] [...]</b></dt> 
<dd>Same as wipe-cache, but only wipe records of type <i>qtype</i>.</dd>
</dl><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pdns_recursor/">pdns_recursor</a>(1)</b> <i>https://docs.powerdns.com/recursor</i></p> <h2>AUTHOR</h2>
<p>PowerDNS.COM BV</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV</p>
