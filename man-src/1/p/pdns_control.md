---

title: "pdns_control(1)"
name: "pdns_control"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdns_control/"
description: "pdns_control – Control the PowerDNS nameserver"
---

<p>pdns_control – Control the PowerDNS nameserver</p> <h2>SYNOPSIS</h2>
<pre><code>pdns_control [OPTION]... COMMAND</code></pre><h2>DESCRIPTION</h2>
<p><b>pdns_control</b> is used to send commands to a running PowerDNS nameserver.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--chroot<b>=</b></b><i><b>&lt;DIR&gt;</b></i></dt> 
<dd>Directory where PowerDNS is chrooted.</dd> 
<dt><b>--config-dir<b>=</b></b><i><b>&lt;DIR&gt;</b></i></dt> 
<dd>Location of configuration directory (pdns.conf).</dd> 
<dt><b>--config-name<b>=</b></b><i><b>&lt;NAME&gt;</b></i></dt> 
<dd>Name of this virtual configuration - will rename the binary image.</dd> 
<dt><b>--remote-address<b>=</b></b><i><b>&lt;ADDRESS&gt;</b></i></dt> 
<dd>Remote address to query.</dd> 
<dt><b>--remote-port<b>=</b></b><i><b>&lt;PORT&gt;</b></i></dt> 
<dd>Remote port to query.</dd> 
<dt><b>--secret<b>=</b></b><i><b>&lt;SECRET&gt;</b></i></dt> 
<dd>Secret needed to connect to remote PowerDNS.</dd> 
<dt><b>--socket-dir<b>=</b></b><i><b>&lt;DIR&gt;</b></i></dt> 
<dd>Where the controlsocket lives.</dd>
</dl><h2>COMMANDS</h2> <h3>bind-add-zone <i>ZONE</i> <i>FILENAME</i></h3>
<p>When using the BIND backend, add a zone. This zone is added in-memory and served immediately. Note that this does not add the zone to the bind-config file. <i>FILENAME</i> must be an absolute path.</p> <h3>bind-domain-extended-status [<i>ZONE</i>...]</h3>
<p>Output an extended status of all zones, containing much more information than the simple zone status, like the number of records currently loaded, whether pdns is primary or secondary for the zone, the list of primaries, various timers, etc. Optionally, append <i>ZONE</i>s to get the status of specific zones.</p> <h3>bind-domain-status [<i>ZONE</i>...]</h3>
<p>When using the BIND backend, list status of all zones. Optionally, append <i>ZONE</i>s to get the status of specific zones.</p> <h3>bind-list-rejects</h3>
<p>When using the BIND backend, get a list of all rejected zones.</p> <h3>bind-reload-now <i>ZONE</i> [<i>ZONE</i>...]</h3>
<p>When using the BIND backend, immediately reload <i>ZONE</i> from disk.</p> <h3>ccounts</h3>
<p>Show the content of the cache.</p> <h3>current-config [diff]</h3>
<p>Show the currently running configuration. The output has the same format as <b>pdns_server --config</b>. With the diff option, only modified options are included in the output.</p> <h3>cycle</h3>
<p>Restart the nameserver so it reloads its configuration. Only works when the server is running in guardian mode.</p> <h3>flush</h3>
<p>Flush all backend data to stable storage. There is usually no such data during regular operation, unless the LMDB backend is used with <i>lmdb-write-notification-update</i> set to <b>no</b>.</p> <h3>list</h3>
<p>Dump all statistics and their values in a comma separated list, equivalent to <b>show *</b>.</p> <h3>list-zones [primary,secondary,native]</h3>
<p>Show a list of zones, optionally filter on the type of zones to show.</p> <h3>notify <i>ZONE</i></h3>
<p>Adds <i>ZONE</i> to the notification list, causing PowerDNS to send out notifications to the nameservers of a zone. Can be used if a secondary missed previous notifications or is generally hard of hearing. Use * to notify for all zones. (Note that you may need to escape the * sign in your shell.)</p> <h3>notify-host <i>ZONE</i> <i>ADDRESS</i></h3>
<p>Same as above but with operator specified IP <i>ADDRESS</i> as destination, to be used if you know better than PowerDNS.</p> <h3>ping, rping</h3>
<p>Check if the server is still alive. Will return 'PONG' when it is. <b>ping</b> works when running inside a guardian, whereas <b>rping</b> works when running without a guardian.</p> <h3>purge [<i>RECORD</i>]</h3>
<p>Purge entries from the cache. If <i>RECORD</i> ends with a dollar ($) all entries that end with that name are removed. If no record is specified the entire cache is purged.</p> <h3>qtypes</h3>
<p>Get a count of queries per qtype on standard output.</p> <h3>quit or stop</h3>
<p>Tell a running pdns_server to quit.</p> <h3>rediscover</h3>
<p>Instructs backends that new zones may have appeared in the database, or, in the case of the BIND backend, in named.conf.</p> <h3>reload</h3>
<p>Instruct the server to reload all its zones, this will not add new zones.</p> <h3>remotes</h3>
<p>Get the top number of remote addresses (clients).</p> <h3>respsizes</h3>
<p>Get a histogram of the response sizes.</p> <h3>retrieve <i>ZONE</i> [IP]</h3>
<p>Retrieve secondary <i>ZONE</i> from its primary. Done nearly immediately. If IP is specified, then retrieval is forced from the specified IP. Port may be specified in AFI specific manner.</p> <h3>set <i>VARIABLE</i> <i>VALUE</i></h3>
<p>Set the configuration parameter <i>VARIABLE</i> to <i>VALUE</i>. Currently only the query-logging can be set.</p> <h3>show <i>STATISTIC</i></h3>
<p>Show a single statistic, as present in the output of the list command.</p> <h3>show <i>STATISTIC-PREFIX</i>*</h3>
<p>Show all statistics which names start with the supplied <i>STATISTIC-PREFIX</i>, as a comma-separated list. Only one (ending) wildcard is allowed.</p> <h3>status</h3>
<p>Show usage statistics. This only works if the server is running in guardian mode.</p> <h3>token-login <i>MODULE</i> <i>SLOT</i> <i>PIN</i></h3>
<p>Log on to a PKCS#11 slot. You only need to login once per slot, even if you have multiple keys on single slot. Only available if PowerDNS was compiled with PKCS#11 support.</p> <h3>uptime</h3>
<p>Show the uptime of the running server.</p> <h3>version</h3>
<p>Print the version of the running pdns daemon.</p> <h2>SEE ALSO</h2>
<p>pdns_server (1), pdnsutil (1)</p> <h2>AUTHOR</h2>
<p>PowerDNS.COM BV</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV</p>
