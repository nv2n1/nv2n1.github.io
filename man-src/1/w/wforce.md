---
title: "wforce(1)"
name: "wforce"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wforce/"
description: "wforce – daemon to detect brute-force login attempts and enforce other policies for logins"
---

<p>wforce – daemon to detect brute-force login attempts and enforce other policies for logins</p> <h2>SYNOPSIS</h2>
<pre><code>wforce [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><b>wforce</b> implements a simple HTTP server that accepts JSON formatted commands that report successful/unsuccessful logins and query whether a login should be allowed to proceed.</p>
<p><b>wforce</b> can act as both a client and server. As a server it typically runs under systemd control, although it can also be run as a traditional daemon or in 'interactive' mode. As a client, it connects to a wforce server and provides the same interactive commands.</p>
<p><b>wforce</b> is scriptable in Lua, see the wforce.conf file for a simple example, and wforce.conf.example for a more sophisticated example. In fact all configuration is done using the Lua language, as wforce.conf is simply a Lua script.</p> <h2>SCOPE</h2>
<p><b>wforce</b> depends on the systems performing login authentication to integrate with it using the HTTP/JSON API. Example clients of the API include Dovecot and OX AppSuite.</p>
<p><b>wforce</b> provides a simple clustering mechanism through the process of configuring &quot;siblings&quot; in wforce.conf. All modifications to the blacklists or the string stats DB (either from Lua or the REST API) will be replicated to all configured siblings. Replication uses the UDP protocol, so if siblings are not on a local subnet, you should ensure that any firewalls forward UDP on the configured ports.</p> <h2>OPTIONS</h2>
<p>-c : Act as a client, connecting to a wforce instance at the IP/Port specified in the 'controlSocket' function in wforce.conf. A custom configuration file can be specified.</p>
<p>-C,--config <b>FILE</b> : Load configuration from <b>FILE</b>.</p>
<p>-R,--regexes <b>FILE</b> : Read device parsing regexes from <b>FILE</b> (usually regexes.yaml).</p>
<p>-s : Run in foreground, but do not spawn a console. Use this switch to run wforce inside a supervisor (use with e.g. systemd and daemontools).</p>
<p>-d,--daemon : Operate as a daemon.</p>
<p>-e,--execute <b>CMD</b> : Connect to wforce and execute <b>CMD</b>.</p>
<p>-f,--facility <b>FACILITY NAME</b> : Log using the specified facility name, e.g. local0</p>
<p>-l,--loglevel &lt;0-7&gt; : Logs sent to stdout will be filtered according to the specified log level, matching the equivalent syslog level (0 - Emerg to 7 - Debug).</p>
<p>-h,--help : Display a helpful message and exit.</p> <h2>CONSOLE COMMANDS</h2>
<p>The following commands can be run from the console when <b>wforce</b> is started with the -c option.</p>

<p>•makeKey() - Returns a string to be used in the setKey() function in wforce.conf to authenticate sibling communications. All siblings must be configured with the same key.</p> <pre>&gt; makeKey()
setKey(&quot;CRK+jKBpzXNLmM2A4C7OpFCBxiwpYlreCWgGEAIKAQI=&quot;)</pre> 
<p>•stats() - Returns statistics about the wforce process. For example:</p> <pre>&gt; stats()
40 reports, 8 allow-queries (% denies)</pre> 
<p>•siblings() - Returns information about configured siblings. For example:</p> <pre>&gt; siblings()
Address                             Send Successes  Send Failures  Rcv Successes   Rcv Failures     Note
127.0.0.1:4001                      0               0              17              0
127.0.0.1:4002                      0               0              0               0                Self</pre> 
<p>•showNamedReportSinks() - Returns information about configured report sinks. For example:</p> <pre>&gt; showNamedReportSinks()
Name            Address                             Successes Failures
trackalert      192.168.1.79:4501                   18        0
trackalert      192.168.1.30:4501                   19        0
elasticsearch   10.22.2.15:4501                     18        0
elasticsearch   10.22.2.16:4501                     19        0</pre> 
<p>•showReportSinks() - Deprecated - use showNamedReportSinks() instead. Returns information about configured report sinks. For example:</p> <pre>&gt; showReportSinks()
Address                             Successes Failures
192.168.1.79:4501                   18        7
192.168.1.30:4501                   25        0</pre> 
<p>•showStringStatsDB() - Returns information about configured stats databases. This includes the DB Name/number of shards, whether it is configured for replication, the size and number of windows, the maximum size, the current size, and finally all the configured fields and their types. For example:</p> <pre>&gt; showStringStatsDB()
DB Name/Shards Repl? Win Size/No Max Size  Cur Size  Field Name       Type
MyDB1/1        yes   1/15        524288    0         countLogins      int
                                                     diffPasswords    hll
MyDB2/10       no    600/6       5000      2093      diffIPs          hll</pre> 
<p>•showACL() - Returns the configured ACLs for the wforce server.</p> <pre>&gt; showACL()
127.0.0.0/8
10.0.0.0/8
100.64.0.0/10
169.254.0.0/16
192.168.0.0/16
172.16.0.0/12
::1/128
fc00::/7
fe80::/10</pre> 
<p>•showWebHooks() - Returns information about configured webhooks. For example:</p> <pre>&gt; showWebHooks()
ID        Successes Failures  URL                            Events
1         5         2         http://localhost:8080/webhook/ report allow</pre> 
<p>•showCustomWebHooks() - Returns information about configured custom webhooks. For example:</p> <pre>                    &gt; showCustomWebHooks()
ID        Name                 Successes Failures  URL
1         mycustomhook         10         0         http://localhost:8080/webhook/regression</pre> 
<p>•showCustomEndpoints() - Returns information about configured custom endpoints. For example:</p> <pre>              &gt; showCustomEndpoints()
Custom Endpoint                Send to Report Sink?
custom1                        true
custom2                        false</pre> 
<p>•showPerfStats() - (Deprecated in favour of prometheus metrics - will be removed in a future version). Returns information about performance statistics. Stats beginning with WTW refer to the time that worker threads waited in a queue before running. Stats beginning with WTR refer to the time that worker threads took to run. Each stat is in a bucket, where each bucket represents a time range in ms, e.g. 0-1. A server that is not overloaded will have most stats in the 0-1 buckets. Stats are for the previous 5 minutes. For example:</p> <pre>&gt; showPerfStats()
WTW_0_1=2939287
WTW_1_10=9722
WTW_10_100=4
WTW_100_1000=0
WTW_Slow=0
WTR_0_1=2939229
WTR_1_10=2837
WTR_10_100=131
WTR_100_1000=0
WTR_Slow=0</pre> 
<p>•showCommandStats() - (Deprecated in favour of prometheus metrics - will be removed in a future version). Returns information about the number of REST API commands that have been called, including custom endpoints. Stats are for the previous 5 mins, and due to the counting method, may be approximate when the numbers get very large. For example:</p> <pre>&gt; showCommandStats()
addBLEntry=0
allow=23942
delBLEntry=0
getBL=0
getDBStats=0
ping=300
report=19232
reset=24
stats=92
customEndpoint=2821</pre> 
<p>•showCustomStats() - (Deprecated in favour of prometheus metrics - will be removed in a future version). Returns information about custom stats that are incremented from Lua. Stats are for the previous 5 mins, and due to the counting method, may be approximate when the numbers get very large. For example:</p> <pre>&gt; showCustomStats()
custom1=0
custom2=8405</pre> 
<p>•reloadGeoIPDBs() - Reload all GeoIP DBs that have been initialized. For example:</p> <pre>&gt; reloadGeoIPDBs
reloadGeoIPDBs() successful</pre> 
<p>•showVersion() - Returns the current version of the wforce server. For example:</p> <pre>&gt; showVersion()
wforce 1.2.0</pre> <h2>BUGS</h2>
<p>The replication function of clustering means that as more servers are added to a cluster, incremental performance gains may be less each time, eventually possibly leading to performance degradation. This is because each server keeps a full copy of the stats DBs and the blacklists, and changes to those are replicated to all siblings. This can be mitigated by partitioning siblings into smaller clusters that do not share information, at the expense of missing potential abuse activity.</p> <h2>SEE ALSO</h2>
<p>wforce.conf(5) wforce_webhook(5) wforce_api(7)</p> <h2>AUTHOR</h2>
<p>Open-Xchange 2018</p>
