---
title: "mta-sts-daemon.yml(5)"
name: "mta-sts-daemon-yml"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mta-sts-daemon-yml/"
description: "mta-sts-daemon.yml – configuration file for mta-sts-daemon"
---

<p>mta-sts-daemon.yml – configuration file for mta-sts-daemon</p> <h2>DESCRIPTION</h2>
<p>This configuration file configures the listening socket, caching behaviour, and manipulation of MTA-STS mode.</p> <h2>SYNTAX</h2>
<p>The file is in YAML syntax with the following elements:</p>
<p><b>host</b>: (<i>str</i>) daemon bind address. Default: 127.0.0.1</p>
<p><b>port</b>: (<i>int</i>) daemon bind port. Default: 8461</p>
<p><b>path</b>: (<i>str</i>) daemon UNIX socket bind address (path). If specified, <b>host</b> and <b>port</b> are ignored and UNIX socket is bound instead of TCP.</p>
<p><b>mode</b>: (<i>int</i>) file mode for daemon UNIX socket. If not specified default filemode is used. This option has effect only when UNIX socket is used. If file mode specified in octal form (most common case), it has to be prepended with leading zero. Example: 0666</p>
<p><b>reuse_port</b>: (<i>bool</i>) allow multiple instances to share same port (available on Unix, Windows). Default: true</p>
<p><b>cache_grace</b>: (<i>float</i>) age of cache entries in seconds which do not require policy refresh and update. Default: 60</p>
<p><b>shutdown_timeout</b>: (<i>float</i>) time limit granted to existing client sessions for finishing when server stops. Default: 20</p>
<p><b>cache</b></p> 
<p>•<b>type</b>: (<i>str</i>: <i>internal</i>|<i>sqlite</i>|<i>redis</i>|<i>redis_sentinel</i>|postgres) cache backend type. Default: internal</p>

<p>•<b>options</b>:</p>
<p>•Options for <i>internal</i> type:</p>
<p>•<b>cache_size</b>: (<i>int</i>) number of cache entries to store in memory. Default: 10000</p> 
<p>•Options for <i>sqlite</i> type:</p>
<p>•<b>filename</b>: (<i>str</i>) path to database file</p>

<p>•<b>threads</b>: (<i>int</i>) number of threads in pool for SQLite connections. Default: number of CPUs</p>

<p>•<b>timeout</b>: (<i>float</i>) timeout in seconds for acquiring connection from pool or DB lock. Default: 5</p> 
<p>•Options for <i>redis</i> type:</p>
<p>•All parameters are passed to aioredis.from_url [0]. Check there for a parameter reference.</p> 
<p>•Options for <i>redis_sentinel</i> type:</p>
<p>•<b>sentinel_master_name</b>: (<i>str</i>) name of the sentinel master</p>

<p>•<b>sentinels</b>: (<i>list</i>)(<i>tuple</i>) list of sentinels in form of IP/FQDN and port</p>

<p>•All other parameters are passed to aioredis.sentinel.Sentinel [1]. For additional details check [2].</p> 
<p>•Options for <i>postgres</i> type:</p>
<p>•<b>dsn</b>: (<i>str</i>) database connection string</p> <p><b>proactive_policy_fetching</b></p> 
<p>•<b>enabled</b>: (<i>bool</i>) enable proactive policy fetching in the background. Default: false</p>

<p>•<b>interval</b>: (<i>int</i>) if proactive policy fetching is enabled, it is scheduled every this many seconds. It is unaffected by cache_grace and vice versa. Default: 86400</p>

<p>•<b>concurrency_limit</b>: (<i>int</i>) the maximum number of concurrent domain updates. Default: 100</p>

<p>•<b>grace_ratio</b>: (<i>float</i>) proactive fetch for a particular domain is skipped if its cached policy age is less than interval/grace_ratio. Default: 2.0</p> <p><b>default_zone</b></p> 
<p>•<b>strict_testing</b>: (<i>bool</i>) enforce policy for testing domains. Default: false</p>

<p>•<b>timeout</b>: (<i>int</i>) network operations timeout for resolver in that zone. Default: 4</p>

<p>•<b>require_sni</b>: (<i>bool</i>) add option servername=hostname to policy responses to make Postfix send SNI in TLS handshake as required by RFC 8461. Requires Postfix version 3.4+. Default: true</p>

<p>•<b>tlsrpt</b>: (<i>bool</i>) include response attributes for TLSRPT support (Postfix 3.10 and later). Default: false</p> <p><b>zones</b></p> 
<p>•<b>ZONENAME</b>:</p>
<p>•Same as options in <i>default_zone</i></p> <p>The timeout is used for the DNS and HTTP requests.</p>
<p>MTA-STS &quot;testing&quot; mode can be interpreted as &quot;strict&quot; mode. This may be useful (though noncompliant) in the beginning of MTA-STS deployment, when many domains operate under &quot;testing&quot; mode.</p> <h2>EXAMPLE</h2> <pre>host: 127.0.0.1
port: 8461
reuse_port: true
shutdown_timeout: 20
proactive_policy_fetching:
  enabled: true
  interval: 86400
  concurrency_limit: 100
  grace_ratio: 2
cache:
  type: internal
  options:
    cache_size: 10000
default_zone:
  strict_testing: false
  timeout: 4
zones:
  myzone:
    strict_testing: false
    timeout: 4</pre> <h2>SEE ALSO</h2>
<p><b>mta-sts-daemon</b>(1), <b>mta-sts-query</b>(1)</p> <h2>NOTES</h2>
<p>0.</p>
<p><i></i> &lt;https://aioredis.readthedocs.io/en/latest/api/high-level/#aioredis.client.Redis.from_url&gt;</p>
<p>1.</p>
<p><i></i> &lt;https://aioredis.readthedocs.io/en/latest/getting-started/#redis-sentinel-client&gt;</p>
<p>2.</p>
<p><i></i> &lt;https://redis.readthedocs.io/en/stable/connections.html#sentinel-client&gt;</p>
