---
title: "wforce.conf(5)"
name: "wforce-conf"
section: "5"
letter: "w"
url: "/docs/linux/man/5-wforce-conf/"
description: "wforce.conf – configuration file for wforce daemon"
---

<p>wforce.conf – configuration file for wforce daemon</p> <h2>DESCRIPTION</h2>
<p>This file is read by <b>wforce</b> and is a Lua script containing Lua commands to implement (a) configuration of the wforce daemon and (b) functions that control the operation of the wforce daemon in response to HTTP commands, specifically &quot;report&quot;, &quot;allow&quot; and &quot;reset&quot;.</p>
<p>An alternative version of this file can be specified with</p>
 <pre>wforce -C private_wforce.conf ...</pre> <h2>CONFIGURATION-ONLY FUNCTIONS</h2>
<p>The following functions are for configuration of wforce only, and cannot be called inside the allow/report/reset functions:</p>

<p>•setACL(\&lt;list of netmasks\&gt;) - Set the access control list for the HTTP Server. For example, to allow access from any IP address, specify:</p> <pre>setACL({&quot;0.0.0.0/0&quot;})</pre> 
<p>•addACL(\&lt;netmask\&gt;) - Add a netmask to the access control list for the HTTP server. For example, to allow access from 127.0.0.0/8, specify:</p> <pre>addACL(&quot;127.0.0.0/8&quot;)</pre> 
<p>•addWebHook(\&lt;list of events\&gt;, \&lt;config key map\&gt;) - Add a webhook for the specified events, with the specified configuration keys. See <b>wforce_webhook(5)</b> for the list of events, supported configuration keys, and details of the HTTP(S) POST sent to webhook URLs. For example:</p> <pre>config_keys={}
config_keys[&quot;url&quot;] = &quot;http://webhooks.example.com:8080/webhook/&quot;
config_keys[&quot;secret&quot;] = &quot;verysecretcode&quot;
events = { &quot;report&quot;, &quot;allow&quot; }
addWebHook(events, config_keys)</pre> 
<p>•addCustomWebHook(\&lt;custom webhook name\&gt;, \&lt;config key map\&gt;) - Add a custom webhook, i.e. one which can be called from Lua (using &quot;runCustomWebHook()&quot; - see below) with arbitrary data, using the specified configuration keys. See <b>wforce_webhook(5)</b> for the supported config keys, and details of the HTTP(S) POST sent to webhook URLs. For example:</p> <pre>config_keys={}
config_keys[&quot;url&quot;] = &quot;http://webhooks.example.com:8080/webhook/&quot;
config_keys[&quot;secret&quot;] = &quot;verysecretcode&quot;
addCustomWebHook(&quot;mycustomhook&quot;, config_keys)</pre> 
<p>•addCustomStat(\&lt;stat name\&gt;) - Add a custom counter which can be used to track statistics. The stats for custom counters are logged every 5 minutes. The counter is incremented with the &quot;incCustomStat&quot; command. For example:</p> <pre>addCustomStat(&quot;custom_stat1&quot;)</pre> 
<p>•setSiblings(\&lt;list of IP/Host[:port[:protocol]]\&gt;) - Set the list of siblings to which stats db and blacklist/whitelist data should be replicated. If port is not specified it defaults to 4001. If protocol is not specified it defaults to udp. This function is safe to call while wforce is running. For example:</p> <pre>setSiblings({&quot;127.0.1.2&quot;, &quot;sibling1.example.com:4004&quot;, &quot;[::1]:4004:tcp&quot;})</pre> 
<p>•setSiblingsWithKey(\&lt;list of {IP/Host[:port[:protocol]], Encryption Key\&gt;) - Identical to setSiblings() except that it allows an encryption key to be specified for each sibling. For example:</p> <pre>setSiblingsWithKey({{&quot;127.0.1.2&quot;, &quot;Ay9KXgU3g4ygK+qWT0Ut4gH8PPz02gbtPeXWPdjD0HE=&quot;}, {&quot;127.0.1.3:4004:tcp&quot;, &quot;KaiQkCHloe2ysXv2HbxBAFqHI4N8+ahmwYwsbYlDdF0=&quot;}})</pre> 
<p>•addSibling(\&lt;IP/Hostname[:port[:protocol]]\&gt;) - Add a sibling to the list to which all stats db and blacklist/whitelist data should be replicated. Use [] to enclose IPv6 addresses. If port is not specified it defaults to 4001. If protocol is not specified it defaults to udp. This function is safe to call while wforce is running. For example:</p> <pre>addSibling(&quot;192.168.1.23&quot;)
addSibling(&quot;192.168.1.23:4001:udp&quot;)
addSibling(&quot;192.168.1.23:4003:tcp&quot;)
addSibling(&quot;[::1]:4003:tcp&quot;)
addSibling(&quot;sibling1.example.com&quot;)</pre> 
<p>•addSiblingWithKey(\&lt;IP[:port[:protocol]]\&gt;, \&lt;Encryption Key\&gt;) - Identical to addSibling(), except that an encryption key is specified to enable per-sibling encryption.For example:</p> <pre>addSiblingWithKey(&quot;192.168.1.23&quot;, &quot;Ay9KXgU3g4ygK+qWT0Ut4gH8PPz02gbtPeXWPdjD0HE=&quot;)</pre> 
<p>•removeSibling(\&lt;IP/Host[:port[:protocol]]\&gt;) - Remove a sibling to the list to which all stats db and blacklist/whitelist data should be replicated. Use [] to enclose IPv6 addresses. If port is not specified it defaults to 4001. If protocol is not specified it defaults to udp. This function is safe to call while wforce is running. For example:</p> <pre>removeSibling(&quot;192.168.1.23&quot;)
removeSibling(&quot;sibling1.example.com:4001:udp&quot;)
removeSibling(&quot;[::1]:4003:tcp&quot;)</pre> 
<p>•siblingListener(\&lt;IP[:port]\&gt;) - Listen for reports from siblings on the specified IP address and port. If port is not specified it defaults to 4001. Wforce will always listen on both UDP and TCP ports. For example:</p> <pre>siblingListener(&quot;0.0.0.0:4001&quot;)
siblingListener(&quot;[::1]:4001&quot;)</pre> 
<p>•setSiblingConnectTimeout(\&lt;timeout ms\&gt;) - Sets a timeout in milliseconds for new connections to siblings. Defaults to 5000 ms (5 seconds). For example:</p> <pre>setSiblingConnectTimeout(1000)</pre> 
<p>•setMaxSiblingQueueSize(\&lt;size\&gt;) - Sets the maximum size of the send and receive queues for replication events waiting to be processed. Defaults to 5000. This is only to handle short-term spikes in load/latency - if error messages relating to the recv queue max size being reached are seen, then you should consider using sharded string stats dbs (newShardedStringStatsDB), and/or tuning the stats db expiry sleep time (twSetExpireSleep).</p> <pre>setMaxSiblingQueueSize(10000)</pre> 
<p>•setJA3AttrName(\&lt;attribute name\&gt;) - Sets the attribute name that will be used for determining the JA3 hash. It defaults to ja3. Note that a (single-valued) attribute with this name must be present in the LoginTuple attrs object.</p>

<p>•setNamedReportSinks(\&lt;name\&gt;, \&lt;list of IP[:port]\&gt;) - Set a named list of report sinks to which all received reports should be forwarded over UDP. Reports will be sent to the configured report sinks for a given name in a round-robin fashion if more than one is specified. Reports are sent separately to each named report sink. If port is not specified it defaults to 4501. Replaces the deprecated &quot;setReportSinks()&quot;. For example:</p> <pre>setNamedReportSinks(&quot;logstash&quot;, {&quot;127.0.1.2&quot;, &quot;127.0.1.3:4501&quot;})</pre> 
<p>•addNamedReportSink(\&lt;name\&gt;, \&lt;IP[:port]\&gt;) - Add a report sink to the named list to which all received reports should be forwarded over UDP. Reports will be sent to the configured report sinks for a given name in a round-robin fashion if more than one is specified. Reports are sent separately to each named report sink. If port is not specified it defaults to 4501. Replaces the deprecated &quot;addReportSink()&quot;. For example:</p> <pre>addNamedReportSink(&quot;logstash&quot;, &quot;192.168.1.23&quot;)</pre> 
<p>•webserver(\&lt;IP:port\&gt;, \&lt;password\&gt;) - (<b>deprecated - see addListener() instead</b>) Listen for HTTP commands on the specified IP address and port. The password is used to authenticate client connections using basic authentication. For example:</p> <pre>webserver(&quot;0.0.0.0:8084&quot;, &quot;super&quot;)</pre> 
<p>•addListener(\&lt;IP:port\&gt;, \&lt;useSSL\&gt;, \&lt;cert file\&gt;, \&lt;key file\&gt;, \&lt;options\&gt;) - (<b>replacement for webserver()</b>) Listen for HTTP commands on the specified IP address and port. If useSSL is true, then HTTPS must be used, and cert_file and key file are used, otherwise they are empty. Options contains a list of key value pairs to configure the TLS connection; these follow the command line option names in <i></i> &lt;https://www.openssl.org/docs/manmaster/man3/SSL_CONF_cmd.html&gt;. For example, &quot;min_protocol&quot; to set the minimum TLS protocol version. You can add as many listeners as you choose. For example:</p> <pre>addListener(&quot;0.0.0.0:8084&quot;, false, &quot;&quot;, &quot;&quot;, {})
addListener(&quot;1.2.3.4:1234&quot;, true, &quot;/etc/wforce/cert.pem&quot;, &quot;/etc/wforce/key.pem&quot;, {minimum_protocol=&quot;TLSv1.2&quot;})
addListener(&quot;[::1]:9000&quot;, true, &quot;/etc/wforce/cert.pem&quot;, &quot;/etc/wforce/key.pem&quot;, {minimum_protocol=&quot;TLSv1.3&quot;})</pre> 
<p>•setWebserverPassword(\&lt;Password\&gt;) - (<b>replacement for webserver password parameter</b>) Sets the basic authentication password for access to the webserver. This has been decoupled from the addListener() command because multiple listeners can now be created, which was not previously possible. For example:</p> <pre>setWebserverPassword(&quot;foobar&quot;)</pre> 
<p>•controlSocket(\&lt;IP[:port]\&gt;) - Listen for control connections on the specified IP address and port. If port is not specified it defaults to 5199. For example:</p> <pre>controlSocket(&quot;0.0.0.0:4004&quot;)</pre> 
<p>•setKey(\&lt;key\&gt;) - Use the specified key for authenticating connections from siblings. The key can be generated with makeKey() from the console. See <b>wforce(1)</b> for instructions on running a console client. Returns false if the key could not be set (e.g. invalid base64). For example:</p> <pre>if not setKey(&quot;Ay9KXgU3g4ygK+qWT0Ut4gH8PPz02gbtPeXWPdjD0HE=&quot;)
    then
      ...</pre> 
<p>•setNumLuaStates(\&lt;num states\&gt;) - Set the number of Lua Contexts that will be created to run allow/report/reset commands. Defaults to 10 if not specified. See also setNumWorkerThreads() and setNumSiblingThreads(). Should be at least equal to NumWorkerThreads \+ NumSiblingThreads. For example:</p> <pre>setNumLuaStates(10)</pre> 
<p>•setNumWorkerThreads(\&lt;num threads\&gt;) - Set the number of threads in the pool used to run allow/report/reset commands. Each thread uses a separate Lua Context, (see setNumLuaStates()). Defaults to 4 if not specified. For example:</p> <pre>setNumWorkerThreads(4)</pre> 
<p>•setNumSiblingThreads(\&lt;num threads\&gt;) - Set the number of threads in the pool used to process reports received from siblings. Each thread uses a separate Lua Context, the number of which is set with setNumLuaStates(). Defaults to 2 if not specified. For example:</p> <pre>setNumSiblingThreads(2)</pre> 
<p>•setNumWebHookThreads(\&lt;num threads\&gt;) - Set the number of threads in the pool used to send webhook events. Defaults to 5 if not specified. For example:</p> <pre>setNumWebHookThreads(2)</pre> 
<p>•setMaxWebserverConns(\&lt;max conns\&gt;) - Set the maximum number of active connections to the webserver. This can be used to limit the effect of too many queries to wforce. It defaults to 10,000. For example:</p> <pre>setMaxWebserverConns(5000)</pre> 
<p>•setNumWebHookConnsPerThread(\&lt;num conns\&gt;) - Set the maximum number of connections used by each WebHook thread. Defaults to 10 if not specified. This setting replaces the deprecated &quot;num_conns&quot; per-hook configuration setting. For example:</p> <pre>setNumWebHookConnsPerThread(50)</pre> 
<p>•setWebHookQueueSize(\&lt;queue size\&gt;) - Set the size of the queue for webhook events. If the queue gets too big, then webhooks will be discarded, and an error will be logged. The default queue size is 50000, which should be appropriate for most use-cases.</p> <pre>setWebHookQueueSize(100000)</pre> 
<p>•setWebHookTimeoutSecs(\&lt;timeout secs\&gt;) - Set the maximum time a request can take for webhooks. For example:</p> <pre>setWebHookTimeoutSecs(2)</pre> 
<p>•newGeoIP2DB(\&lt;db name\&gt;, \&lt;filename\&gt;) - Opens and initializes a GeoIP2 database. A name must be chosen, and the filename of the database to open must also be supplied. To obtain an object allowing lookups to be performed against the database, use the getGeoIP2DB() function. For example:</p> <pre>newGeoIP2DB(&quot;CityDB&quot;, &quot;/usr/share/GeoIP/GeoLite2-City.mmdb&quot;)</pre> 
<p>•initGeoIPDB() - (Deprecated - use newGeoIP2DB()) Initializes the country-level IPv4 and IPv6 GeoIP Legacy databases. If either of these databases is not installed, this command will fail and wforce will not start. For example:</p> <pre>initGeoIPDB()</pre> 
<p>•initGeoIPCityDB() - (Deprecated - use newGeoIP2DB()) Initializes the city-level IPv4 and IPv6 GeoIP Legacy databases. If either of these databases is not installed, this command will fail and wforce will not start. Ensure these databases have the right names if you’re using the free/lite DBs - you may need to create symbolic links e.g. GeoIPCityv6.dat → GeoLiteCityv6.dat. For example:</p> <pre>initGeoIPCityDB()</pre> 
<p>•initGeoIPISPDB() - (Deprecated - use newGeoIP2DB()) Initializes the ISP-level IPv4 and IPv6 GeoIP Legacy databases. If either of these databases is not installed, this command will fail and wforce will not start. For example:</p> <pre>initGeoIPISPDB()</pre> 
<p>•newDNSResolver(\&lt;resolver name\&gt;) - Create a new DNS resolver object with the specified name. Note this does not return the resolver object - that is achieved with the getDNSResolver() function. For example:</p> <pre>newDNSResolver(&quot;MyResolver&quot;)</pre> 
<p>•setHLLBits(\&lt;num bits\&gt;) - Set the accuracy of the HyperLogLog algorithm. The value can be between 4-30, with a high number being more accurate at the expense of using (potentially a lot) more memory. The default value is 6. If you require more accuracy, consider increasing slightly, but check your memory usage carefully.</p>

<p>•setCountMinBits(\&lt;eps\&gt;, \&lt;gamma\&gt;) - Set the accuracy of the CountMin algorithm. The value of eps can be between 0.01 and 1, with a lower number giving more accuracy at the expense of memory. The default is 0.05. The value of gamma is between 0 and 1, with a higher number giving higher accuracy. The default for gamma is 0.2. If you require more accuracy, consider changing these values slightly, but check your memory usage carefully.</p>

<p>•newStringStatsDB(\&lt;stats db name\&gt;, \&lt;window size\&gt;, \&lt;num windows\&gt;, \&lt;field map\&gt;) - Create a new StatsDB object with the specified name. Note this does not return the object - that is achieved with the getStringStatsDB() function. For example:</p> <pre>field_map = {}
field_map[&quot;countLogins&quot;] = &quot;int&quot;
field_map[&quot;diffPasswords&quot;] = &quot;hll&quot;
field_map[&quot;countCountries&quot;] = &quot;countmin&quot;
newStringStatsDB(&quot;OneHourDB&quot;, 900, 4, field_map)</pre> 
<p>•newShardedStringStatsDB(\&lt;stats db name\&gt;, \&lt;window size\&gt;, \&lt;num windows\&gt;, \&lt;field map\&gt;, \&lt;num shards\&gt;) - Identical to &quot;newStringStatsDB&quot; except that it creates a sharded DB, which is more scalable at higher query loads. A good starting value for the number of shards might be 10.</p>

<p>•StringStatsDB:twSetv4Prefix(\&lt;prefix\&gt;) - Set the prefix to use for any IPv4 ComboAddress keys stored in the db. For example, specify 24 to group statistics for class C networks. For example:</p> <pre>statsdb:twSetv4Prefix(24)</pre> 
<p>•StringStatsDB:twSetv6Prefix(\&lt;prefix\&gt;) - Set the prefix to use for any IPv6 ComboAddress keys stored in the db. For example:</p> <pre>statsdb:twSetv4Prefix(64)</pre> 
<p>•StringStatsDB:twSetMaxSize(\&lt;size\&gt;) - Set the maximum number of keys to be stored in the db. When the db reaches that size, keys will be expired on a LRU basis. The default size is 500K keys. For example:</p> <pre>statsdb:twSetMaxSize(1000000)</pre> 
<p>•StringStatsDB:twEnableReplication() - Enable replication for this db; only makes a difference if siblings have been configured. For example:</p> <pre>statsdb:twEnableReplication()</pre> 
<p>•disableBuiltinBlacklists() - Disable the built-in blacklisting checks, enabling them to be checked from Lua instead. For example:</p> <pre>disableBuiltinBlacklists()</pre> 
<p>•blacklistPersistDB(\&lt;ip\&gt;, \&lt;port\&gt;) - Make the blacklist persistent by storing entries in the specified redis DB. The IP address is a string, and port should be 6379 unless you are running redis on a non-standard port. If this option is specified, wforce will read all the blacklist entries from the redis DB on startup. For example:</p> <pre>blacklistPersistDB(&quot;127.0.0.1&quot;, 6379)</pre> 
<p>•blacklistPersistReplicated() - Store blacklist entries that have been replicated in the redis DB. By default, replicated blacklist entries will not be persisted. If you use a local redis DB for each wforce server, then use this config option. If you use a single redis instance for all wforce servers, then you should not specify this option, as it will cause unnecessary writes to the redis DB. For example:</p> <pre>blacklistPersistReplicated()</pre> 
<p>•blacklistRedisUsername(&lt;username&gt;) - Set the Redis username for authentication to the redis DB. For example:</p> <pre>blacklistRedisUsername(&quot;foobar&quot;)</pre> 
<p>•blacklistRedisPassword(&lt;password&gt;) - Set the Redis password for authentication to the redis DB. For example:</p> <pre>blacklistRedisPassword(&quot;secret&quot;)</pre> 
<p>•blacklistPersistConnectTimeout(&lt;timeout secs&gt;) - Set the connect timeout for connecting to the persistent redis DB. If the timeout is exceeded during connection at startup then wforce will exit, otherwise during normal operation if the timeout is exceeded, an error will be logged. For example:</p> <pre>blacklistPersistConnectTimeout(2)</pre> 
<p>•blacklistPersistRWTimeout(&lt;timeout secs&gt;, &lt;timeout usecs&gt;) - Set the timeout for reading from/writing to the Redis DB. For example:</p> <pre>blacklistPersistRWTimeout(0, 50000)</pre> 
<p>•disableBuiltinWhitelists() - Disable the built-in whitelisting checks, enabling them to be checked from Lua instead. For example:</p> <pre>disableBuiltinWhitelists()</pre> 
<p>•whitelistPersistDB(\&lt;ip\&gt;, \&lt;port\&gt;) - Make the whitelist persistent by storing entries in the specified redis DB. The IP address is a string, and port should be 6379 unless you are running redis on a non-standard port. If this option is specified, wforce will read all the whitelist entries from the redis DB on startup. For example:</p> <pre>whitelistPersistDB(&quot;127.0.0.1&quot;, 6379)</pre> 
<p>•whitelistRedisUsername(&lt;username&gt;) - Set the Redis username for authentication to the redis DB. For example:</p> <pre>whitelistRedisUsername(&quot;foobar&quot;)</pre> 
<p>•whitelistRedisPassword(&lt;password&gt;) - Set the Redis password for authentication to the redis DB. For example:</p> <pre>whitelistRedisPassword(&quot;secret&quot;)</pre> 
<p>•whitelistPersistReplicated() - Store whitelist entries that have been replicated in the redis DB. By default, replicated whitelist entries will not be persisted. If you use a local redis DB for each wforce server, then use this config option. If you use a single redis instance for all wforce servers, then you should not specify this option, as it will cause unnecessary writes to the redis DB. For example:</p> <pre>whitelistPersistReplicated()</pre> 
<p>•whitelistPersistConnectTimeout(&lt;timeout secs&gt;) - Set the connect timeout for connecting to the persistent redis DB. If the timeout is exceeded during connection at startup then wforce will exit, otherwise during normal operation if the timeout is exceeded, an error will be logged. For example:</p> <pre>whitelistPersistConnectTimeout(2)</pre> 
<p>•whitelistPersistRWTimeout(&lt;timeout secs&gt;, &lt;timeout usecs&gt;) - Set the timeout for reading from/writing to the Redis DB. For example:</p> <pre>whitelistPersistRWTimeout(0, 50000)</pre> 
<p>•setBlacklistIPRetMsg(&lt;msg&gt;) - Set the message to be returned to clients whose IP address is blacklisted. The strings &quot;{ip}&quot; and &quot;{login}&quot; will be substituted for the actual IP address and login name. For example:</p> <pre>setBlacklistIPRetMsg(&quot;Go away your IP {ip} is blacklisted&quot;)</pre> 
<p>•setBlacklistLoginRetMsg(&lt;msg&gt;) - Set the message to be returned to clients whose login is blacklisted. The strings &quot;{ip}&quot; and &quot;{login}&quot; will be substituted for the actual IP address and login name. For example:</p> <pre>setBlacklistLoginRetMsg(&quot;Go away your login {login} is blacklisted&quot;)</pre> 
<p>•setBlacklistIPLoginRetMsg(&lt;msg&gt;) - Set the message to be returned to clients whose IP address/login is blacklisted. The strings &quot;{ip}&quot; and &quot;{login}&quot; will be substituted for the actual IP address and login name. For example:</p> <pre>setBlacklistIPLoginRetMsg(&quot;Go away your IP {ip}/Login {login} is blacklisted&quot;)</pre> 
<p>•setBlacklistJA3RetMsg(&lt;msg&gt;) - Set the message to be returned to clients whose JA3 hash is blacklisted. The string &quot;{ja3}&quot; will be substituted for the actual JA3 hash. For example:</p> <pre>setBlacklistJA3RetMsg(&quot;Go away your client {ja3} is blacklisted&quot;)</pre> 
<p>•setBlacklistIPJA3RetMsg(&lt;msg&gt;) - Set the message to be returned to clients whose IP address/JA3 hash is blacklisted. The strings &quot;{ip}&quot; and &quot;{ja3}&quot; will be substituted for the actual IP address and JA3 hash. For example:</p> <pre>setBlacklistIPLoginRetMsg(&quot;Go away your IP {ip}/Client {ja3} is blacklisted&quot;)</pre> 
<p>•setAllow(\&lt;allow func\&gt;) - Tell wforce to use the specified Lua function for handling all &quot;allow&quot; commands. For example:</p> <pre>setAllow(allow)</pre> 
<p>•setReport(\&lt;report func\&gt;) - Tell wforce to use the specified Lua function for handling all &quot;report&quot; commands. For example:</p> <pre>setReport(report)</pre> 
<p>•setReset(\&lt;reset func\&gt;) - Tell wforce to use the specified Lua function for handling all &quot;reset&quot; commands. For example:</p> <pre>setReset(reset)</pre> 
<p>•setCanonicalize(\&lt;canonicalize func\&gt;) - Tell wforce to use the specified Lua function for handling all &quot;canonicalisation&quot; functionality. This function is responsible for mapping multiple aliases for a user to a single login string, e.g. ncook, neil.cook and <i></i> &lt;neil.cook@foobar.com&gt; would all map to <i></i> &lt;neil.cook@foobar.com&gt;. Use Lua modules such as LuaSQL-MySQL (luarocks install luasql-mysql) or LuaLDAP (luarocks install lualdap) to perform lookups in user databases. For example:</p> <pre>setCanonicalize(canonicalize)</pre> 
<p>•setCustomEndpoint(\&lt;name of endpoint\&gt;, \&lt;boolean\&gt;, \&lt;custom lua function\&gt;) - Create a new custom REST endpoint with the given name, which when invoked will call the supplied custom lua function. This allows admins to arbitrarily extend the wforce REST API with new REST endpoints. Admins can create as many custom endpoints as they require. Custom endpoints can only be accessed via a POST method, and all arguments as passed as key-value pairs of a top-level &quot;attrs&quot; json object (these will be split into two tables - one for single-valued attrs, and the other for multi-valued attrs - see CustomFuncArgs below). If the boolean argument is true, then all arguments to the custom function will be sent to all configured named report sinks. Return information is passed with a boolean &quot;success&quot; and &quot;r_attrs&quot; json object containing return key-value pairs. See wforce.conf.example for an example. For example:</p> <pre>function custom(args)
  for k,v in pairs(args.attrs) do
    infoLog(&quot;custom func argument attrs&quot;, { key=k, value=v });
  end
  -- return consists of a boolean, followed by { key-value pairs }
  return true, { key=value }
end
setCustomEndpoint(&quot;custom&quot;, false, custom)
-- Set boolean to true to enable arguments to be sent to all
-- report sinks
-- setCustomEndpoint(&quot;custom&quot;, true, custom)</pre> 
<p>•setCustomGetEndpoint(\&lt;name of endpoint\&gt;, \&lt;custom lua function\&gt;) - Create a new custom REST endpoint accessible via a GET command (setCustomEndpoint() only works with POST). The return value of the function is a string, which will be passed to the HTTP client as a text/plain response body. For example:</p> <pre>function textIPBlacklist()
    local ipbl = getIPBlacklist()
    local ret_table = {}
    for i,j in pairs(ipbl)
    do
        for k,v in pairs(j)
        do
            if k == &quot;ip&quot;
            then
                table.insert(ret_table, v)
            end
        end
    end
    local s =  table.concat(ret_table, &quot;\n&quot;) .. &quot;\n&quot;
    return s
end</pre>  <pre>setCustomGetEndpoint(&quot;textIPBlacklist&quot;, textIPBlacklist)</pre> 
<p>•setVerboseAllowLog() - When logging allow requests, for performance reaons, allow requests returning 0 will not be logged by default. In order to log allow requests returning 0, use this function. For example:</p> <pre>setVerboseAllowLog()</pre> 
<p>•addSyncHost(\&lt;sync host address\&gt;, \&lt;sync host password\&gt;, \&lt;replication address\&gt;, \&lt;callback address\&gt;) - If you wish wforce to synchronize the contents of its StatsDBs with the rest of a cluster, then use this configuration command. If any sync hosts are added, wforce will attempt to contact them in turn and find a host which has been up longer than the number of seconds specified in setMinSyncHostUptime(). The sync host address should include a port (it defaults to 8084). If successful, the sync host will send the contents of its StatsDBs to this wforce instance on the replication address specified (this address should have the same port as configured in siblingListener() and defaults to 4001), and when it is finished it will notify this instance of wforce using the callback address (this address should have the same port as configured in webserver and defaults to 8084). N.B. It should be noted that the encryption key of the local instance is sent to the sync host, so to protect the confidentiality of the key, you may want to consider running an HTTPS reverse proxy in front of the sync host. For example:</p> <pre>-- Add 10.2.3.1:8084 as a sync host,
-- and use the password &quot;super&quot;
-- Send the DB dump to 10.2.1.1:4001
-- and let me know on 10.2.1.1:8084 when the dump is finished
addSyncHost(&quot;10.2.3.1:8084&quot;, &quot;super&quot;, &quot;10.2.1.1:4001&quot;, &quot;10.2.1.1:8084&quot;)
-- Add https://10.2.3.1:8084 as a sync host,
-- and use the password &quot;super&quot;
-- Send the DB dump to https://10.2.1.1:4001
addSyncHost(&quot;https://host1.example.com:8084&quot;, &quot;super&quot;, &quot;10.2.1.1:4001&quot;, &quot;https://host2.example.com:8084&quot;)</pre> 
<p>•setMinSyncHostUptime(\&lt;seconds\&gt;) - The minimum time that any sync host must have been up for it to be able to send me the contents of its DBs. Defaults to 3600. For example:</p> <pre>setMinSyncHostUptime(1800)</pre> 
<p>•disableCurlPeerVerification() - Disable checking of peer certificates in all outbound HTTPS connections. This is not recommended except for debugging or development purposes. For example:</p> <pre>disableCurlPeerVerification()</pre> 
<p>•disableCurlHostVerification() - Disable checking of the hostname in the peer certificate for all outbound HTTPS connections. This is not recommended except for debugging or development purposes.</p> <pre>disableCurlHostVerification()</pre> 
<p>•setCurlCABundleFile(\&lt;Path to CA File\&gt;) - Gives the location of a file containing the certificate authorities to use for checking HTTPS server certificates. Use this if the standard installed root certs do not contain the certs you need. This should be a file containing 1:N certs in PEM format.</p> <pre>setCurlCABundleFile(&quot;/etc/ca/local_cas.pem&quot;)</pre> 
<p>•setCurlClientCertAndKey(\&lt;Path to Cert File\&gt;, \&lt;Path to Key File\&gt;) - Gives the location of the certificate and key files to use for mutual TLS authentication (in PEM format).</p> <pre>setCurlClientCertAndKey(&quot;/etc/certs/clientcert.pem&quot;, &quot;/etc/certs/clientkey.pem&quot;)</pre> 
<p>•setMetricsNoPassword() - Disable password protection for the /metrics endpoint.</p> <h2>GENERAL FUNCTIONS</h2>
<p>The following functions are available anywhere; either as part of the configuration or within the allow/report/reset functions:</p>

<p>•getGeoIP2DB(\&lt;db name\&gt;) - Return an object which can be used to perform GeoIP lookups. The database must first be initialised using newGeoIP2DB(). For example:</p> <pre>local citydb = getGeoIP2DB(&quot;CityDB&quot;)</pre> 
<p>•GeoIP2DB:lookupCountry(\&lt;ComboAddress\&gt;) - Returns the two-character country code of the country that the IP address is located in. A ComboAddress object can be created with the newCA() function. For example:</p> <pre>my_country = countrydb:lookupCountry(newCA(&quot;8.8.8.8&quot;))
      my_country = countrydb:lookupCountry(lt.remote)</pre> 
<p>•GeoIP2DB:lookupISP(\&lt;ComboAddress\&gt;) - Returns the name of the ISP hosting the IP address. A ComboAddress object can be created with the newCA() function. For example:</p> <pre>local my_isp = ispdb:lookupISP(newCA(&quot;128.243.16.21&quot;))</pre> 
<p>•GeoIP2DB:lookupCity(\&lt;ComboAddress\&gt;) - Returns a map containing information about the IP address, such as the city name and latitude and longitude. See GeoIPRecord below for the full list of fields. For example:</p> <pre>local gip_record = citydb:lookupCity(lt.remote)
local my_city = gip_record.city
local my_latitude = gip_record.latitude</pre> 
<p>•GeoIP2DB:lookupStringValue(\&lt;ComboAddress\&gt;, \&lt;array of string values\&gt;) - Returns a string corresponding to the value of the field specified by the array of string values. For example:</p> <pre>local city_name = citydb:lookupStringValue(newCA(ip_address), {&quot;city&quot;, &quot;names&quot;, &quot;en&quot;})</pre> 
<p>•GeoIP2DB:lookupUIntValue(\&lt;ComboAddress\&gt;, \&lt;array of string values\&gt;) - Returns an integer corresponding to the value of the field specified by the array of string values. For example:</p> <pre>local accuracy = citydb:lookupUIntValue(newCA(ip_address), {&quot;location&quot;, &quot;accuracy_radius&quot;})</pre> 
<p>•GeoIP2DB:lookupBoolValue(\&lt;ComboAddress\&gt;, \&lt;array of string values\&gt;) - Returns a boolean corresponding to the value of the field specified by the array of string values. For example:</p> <pre>local eu = citydb:lookupBoolValue(newCA(ip_address), {&quot;country&quot;, &quot;is_in_european_union&quot;})</pre> 
<p>•GeoIP2DB:lookupDoubleValue(\&lt;ComboAddress\&gt;, \&lt;array of string values\&gt;) - Returns the value corresponding to the value of the field specified by the array of string values (which can be either double or float in the MMDB specification). For example:</p> <pre>local city_lat = citydb:lookupDoubleValue(newCA(ip_address), {&quot;location&quot;, &quot;latitude&quot;})
local city_long = citydb:lookupDoubleValue(newCA(ip_address), {&quot;location&quot;, &quot;longitude&quot;})</pre> 
<p>•lookupCountry(\&lt;ComboAddress\&gt;) - (Deprecated - use the new GeoIP2 function). Returns the two-character country code of the country that the IP address is located in. A ComboAddress object can be created with the newCA() function. For example:</p> <pre>my_country = lookupCountry(my_ca)</pre> 
<p>•lookupISP(\&lt;ComboAddress\&gt;) - (Deprecated - use the new GeoIP2 function). Returns the name of the ISP hosting the IP address. A ComboAddress object can be created with the newCA() function. For example:</p> <pre>local my_isp = lookupISP(newCA(&quot;128.243.16.21&quot;))</pre> 
<p>•lookupCity(\&lt;ComboAddress\&gt;) - (Deprecated - use the new GeoIP2 function). Returns a map containing information about the IP address, such as the city name and latitude and longitude. See GeoIPRecord below for the full list of fields. For example:</p> <pre>local gip_record = lookupCity(lt.remote)
local my_city = gip_record.city
local my_latitude = gip_record.latitude</pre> 
<p>•newCA(\&lt;IP[:port]\&gt;) - Create and return an object representing an IP address (v4 or v6) and optional port. The object is called a ComboAddress. For example:</p> <pre>my_ca = newCA(&quot;192.128.12.82&quot;)</pre> 
<p>•ComboAddress:tostring() - Return a string representing the IP address. For example:</p> <pre>mystr = my_ca:tostring()</pre> 
<p>•newNetmask(\&lt;IP[/mask]\&gt;) - Create and return an object representing a Netmask. For example:</p> <pre>my_nm = newNetmask(&quot;8.0.0.0/8&quot;)</pre> 
<p>•newNetmaskGroup() - Return a NetmaskGroup object, which is a way to efficiently match IPs/subnets against a range. For example:</p> <pre>mynm = newNetmaskGroup()</pre> 
<p>•NetmaskGroup:addMask(\&lt;cidr\&gt;) - Add a mask to the NetmaskGroup, in cidr format. For example:</p> <pre>mynm:addMask(&quot;182.22.0.0/16&quot;)</pre> 
<p>•NetmaskGroup:match(\&lt;ip address\&gt;) - Match an IP address against a NetmaskGroup. The IP address must be a ComboAddress object. For example:</p> <pre>if (mynm.match(lt.remote))
then
    print(&quot;ip address matched&quot;)
end</pre> 
<p>•getDNSResolver(\&lt;resolver name\&gt;) - Return a DNS resolver object corresponding to the name specified. For example:</p> <pre>resolv = getDNSResolver(&quot;MyResolver&quot;)</pre> 
<p>•Resolver:addResolver(\&lt;ip address\&gt;, \&lt;port\&gt;) - Adds the specified IP address and port as a recursive server to use when resolving DNS queries. For example:</p> <pre>resolv = getDNSResolver(&quot;MyResolver&quot;)
resolv:addResolver(&quot;8.8.8.8&quot;, 53)</pre> 
<p>•Resolver:setRequestTimeout(\&lt;timeout\&gt;) - Sets the timeout in milliseconds. For example</p> <pre>resolv = getDNSResolver(&quot;MyResolver&quot;)
resolv:setRequestTimeout(100)</pre> 
<p>•Resolver:setNumContexts(\&lt;num contexts\&gt;) - Sets the number of DNS contexts to use to perform DNS queries. Defaults to 12, but you may want to increase for performance, although it should not need to be higher than NumWorkerThreads. For example:</p> <pre>resolv = getDNSResolver(&quot;MyResolver&quot;)
resolv:setNumContexts(20)</pre> 
<p>•Resolver:lookupAddrByName(\&lt;name\&gt;, [\&lt;num retries\&gt;]) - Performs DNS A record resolution for the specified name, returning an array of IP address strings. Optionally the number of retries can be specified. For example:</p> <pre>resolv = getDNSResolver(&quot;MyResolver&quot;)
                resolv:lookupAddrByName(&quot;google.com&quot;)
         for i, addr in ipairs(dnames) do
                        -- addr contains an IPv4 or IPv6 address
                end</pre> 
<p>•Resolver:lookupNameByAddr(\&lt;ComboAddress\&gt;, [num retries]) - Performs DNS PTR record resolution for the specified address, returning an array of names. Optionally the number of retries can be specified. For example:</p> <pre>resolv = getDNSResolver(&quot;MyResolver&quot;)
                resolv:lookupNameByAddr(lt.remote)
                for i, dname in ipairs(dnames) do
                        -- dname is the resolved DNS name
                end</pre> 
<p>•Resolver:lookupRBL(\&lt;ComboAddress\&gt;, \&lt;rbl zone\&gt;, [num retries]) - Lookup an IP address in a RBL-formatted zone. Returns an array of IP address strings. Optionally the number of retries can be specified. For example:</p> <pre>dnames = rblresolv:lookupRBL(lt.remote, &quot;sbl.spamhaus.org&quot;)
         for i, dname in ipairs(dnames) do
               if (string.match(dname, &quot;127.0.0.2&quot;))
                      then
            -- the RBL matched
               end
                end</pre> 
<p>•runCustomWebHook(\&lt;custom webhook name\&gt;, \&lt;webhook data\&gt;) - Run a previously configured custom webhook, using the supplied webhook data. By default the Content-Type of the data is &quot;application/json&quot;, however this can be changed using the &quot;content-type&quot; config key when configuring the custom webhook. Custom webhooks are run using the same thread pool as normal webhooks. For example:</p> <pre>runCustomWebHook(mycustomhook&quot;, &quot;{ \&quot;foo\&quot;:\&quot;bar\&quot; }&quot;)</pre> 
<p>•getStringStatsDB(\&lt;stats db name\&gt;) - Retrieve the StatsDB object specified by the name. For example:</p> <pre>statsdb = getStringStatsDB(&quot;OneHourDB&quot;)</pre> 
<p>•StringStatsDB:twAdd(\&lt;key\&gt;, \&lt;field name\&gt;, \&lt;value\&gt;) - For the specified key, add the specified value to the specified field. Keys can be ComboAddress, strings or integers. Values can be ComboAddress, strings or integers. Some values only make sense for certain field types (e.g. adding a string to an int field type makes no sense). For example:</p> <pre>ca = newCA(&quot;192.168.1.2&quot;)
                statsdb:twAdd(&quot;luser&quot;, &quot;diffIPs&quot;, ca)
                statsdb:twAdd(ca, &quot;countLogins&quot;, 1)</pre> 
<p>•StringStatsDB:twSub(\&lt;key\&gt;, \&lt;field name\&gt;, \&lt;value\&gt;) - For the specified key, subtract the specified value from the specified field. Keys can be ComboAddress, strings or integers. Values can only be integers. For example:</p> <pre>statsdb:twSub(ca, &quot;countLogins&quot;, 1)</pre> 
<p>•StringStatsDB:twGet(\&lt;key\&gt;, \&lt;field name\&gt;, [\&lt;value\&gt;]) - For the specified key, retrieve the value for the specified field. For fields of type &quot;countmin&quot;, specify the value you wish to retrieve. Return value is summed over all the windows in the db. For example:</p> <pre>numLogins =  statsdb:twGet(lt.login, &quot;countLogins&quot;)
                numUSLogins = statsdb:twGet(lt.login, &quot;countCountries&quot;, &quot;US&quot;)</pre> 
<p>•StringStatsDB:twGetCurrent(\&lt;key\&gt;, \&lt;field name\&gt;, [\&lt;value\&gt;]) - For the specified key, retrieve the value for the specified field for the current (latest) time window. For fields of type &quot;countmin&quot;, specify the value you wish to retrieve. For example:</p> <pre>numLogins = statsdb:twGetCurrent(lt.login, &quot;countLogins&quot;)</pre> 
<p>•StringStatsDB:twGetWindows(\&lt;key\&gt;, \&lt;field name\&gt;, [\&lt;value\&gt;]) - For the specified key, retrieve an array containing all the values for all the windows for the specified field. For fields of type &quot;countmin&quot;, specify the value you wish to retrieve. For example:</p> <pre>myarray = statsdb:twGetWindows(lt.login, &quot;countCountries&quot;, &quot;AU&quot;)</pre> 
<p>•StringStatsDB:twGetSize() - Returns the number of keys stored in the db. For example</p> <pre>dbsize = statsdb:twGetSize()</pre> 
<p>•StringStatsDB:twReset(\&lt;key\&gt;) - Reset all stats for all windows in the db for the specified key. For example:</p> <pre>statsdb:twReset(lt.login)</pre> 
<p>•StringStatsDB:twResetField(\&lt;key\&gt;, \&lt;field name\&gt;) - Reset all stats for all windows in the db for the specified key and field name. For example:</p> <pre>statsdb:twResetField(lt.login, &quot;countLogins&quot;)</pre> 
<p>•StringStatsDB:twSetExpireSleep(\&lt;milliseconds\&gt;) - Set the sleep interval between checks to expire/expunge entries. Defaults to 250ms. For example:</p> <pre>statsdb:twSetExpireSleep(200)</pre> 
<p>•infoLog(\&lt;log string\&gt;, \&lt;key-value map\&gt;) - Log at LOG_INFO level t&lt;he specified string, adding &quot;key=value&quot; strings to the log for all the kvs specified in the key-value map. For example:</p> <pre>infoLog(&quot;Logging is very important&quot;, { logging=1, foo=bar })</pre> 
<p>•vinfoLog(\&lt;log string\&gt;, \&lt;key-value map\&gt;) - Log at LOG_INFO level the specified string, adding &quot;key=value&quot; strings to the log for all the kvs specified in the key-value map, but only if wforce was started with the (undocumented) -v flag (for verbose). For example:</p> <pre>vinfoLog(&quot;Logging is very important&quot;, { logging=1, foo=bar })</pre> 
<p>•warnLog(\&lt;log string\&gt;, \&lt;key-value map\&gt;) - Log at LOG_WARN level the specified string, adding &quot;key=value&quot; strings to the log for all the kvs specified in the key-value map. For example:</p> <pre>warnLog(&quot;Logging is very important&quot;, { logging=1, foo=bar })</pre> 
<p>•errorLog(\&lt;log string\&gt;, \&lt;key-value map\&gt;) - Log at LOG_ERR level the specified string, adding &quot;key=value&quot; strings to the log for all the kvs specified in the key-value map. For example:</p> <pre>errorLog(&quot;Logging is very important&quot;, { logging=1, foo=bar })</pre> 
<p>•debugLog(\&lt;log string\&gt;, \&lt;key-value map\&gt;) - Log at LOG_DEBUG level the specified string, adding &quot;key=value&quot; strings to the log for all the kvs specified in the key-value map, but only if wforce was started with the (undocumented) -v flag (for verbose). For example:</p> <pre>debugLog(&quot;This will only log if wforce is started with -v&quot;, { logging=1, foo=bar })</pre> 
<p>•getBlacklistIPRetMsg() - Get the message to be returned to clients whose IP address is blacklisted. For example:</p> <pre>local retmsg = getBlacklistIPRetMsg()</pre> 
<p>•getBlacklistLoginRetMsg() - Get the message to be returned to clients whose login is blacklisted. For example:</p> <pre>local retmsg = getBlacklistLoginRetMsg()</pre> 
<p>•getBlacklistIPLoginRetMsg() - Get the message to be returned to clients whose IP address/login is blacklisted. For example:</p> <pre>local retmsg = getBlacklistIPLoginRetMsg()</pre> 
<p>•blacklistNetmask(\&lt;Netmask\&gt;, \&lt;expiry\&gt;, \&lt;reason string\&gt;) - Blacklist the specified netmask for expiry seconds, with the specified reason. Netmask address must be a Netmask object, e.g. created with newNetmask(). For example:</p> <pre>blacklistNetmask(newNetmask(&quot;12.32.0.0/16&quot;), 300, &quot;Attempted password brute forcing&quot;)</pre> 
<p>•blacklistIP(\&lt;ip\&gt;, \&lt;expiry\&gt;, \&lt;reason string\&gt;) - Blacklist the specified IP for expiry seconds, with the specified reason. IP address must be a ComboAddress. For example:</p> <pre>blacklistIP(lt.remote, 300, &quot;Attempted password brute forcing&quot;)</pre> 
<p>•blacklistLogin(\&lt;login\&gt;, \&lt;expiry\&gt; \&lt;reason string\&gt;) - Blacklist the specified login for expiry seconds, with the specified reason. For example:</p> <pre>blacklistLogin(lt.login, 300, &quot;Potentially compromised account&quot;)</pre> 
<p>•blacklistIPLogin(\&lt;ip\&gt;, \&lt;login\&gt;, \&lt;expiry\&gt;, \&lt;reason string\&gt;) - Blacklist the specified IP-Login tuple for expiry seconds, with the specified reason. Only when that IP and login are received in the same login tuple will the request be blacklisted. IP address must be a ComboAddress. For example:</p> <pre>blacklistIPLogin(lt.remote, lt.login, 300, &quot;Account and IP are suspicious&quot;)</pre> 
<p>•blacklistJA3(\&lt;ja3\&gt;, \&lt;expiry\&gt; \&lt;reason string\&gt;) - Blacklist the specified JA3 hash for expiry seconds, with the specified reason. For example:</p> <pre>blacklistJA3(lt.attrs.ja3, 300, &quot;Potentially compromised account&quot;)</pre> 
<p>•blacklistIPJA3(\&lt;ip\&gt;, \&lt;ja3\&gt;, \&lt;expiry\&gt;, \&lt;reason string\&gt;) - Blacklist the specified IP-JA3 tuple for expiry seconds, with the specified reason. Only when that IP and JA3 hash are received in the same login tuple will the request be blacklisted. IP address must be a ComboAddress. For example:</p> <pre>blacklistIPLogin(lt.remote, lt.attrs.ja3, 300, &quot;Account and IP are suspicious&quot;)</pre> 
<p>•unblacklistNetmask(\&lt;Netmask\&gt;) Remove the blacklist for the specified netmask. Netmask address must be a Netmask object, e.g. created with newNetmask(). For example:</p> <pre>unblacklistNetmask(newNetmask(&quot;12.32.0.0/16&quot;))</pre> 
<p>•unblacklistIP(\&lt;ip\&gt;) - Remove the blacklist for the specified IP. IP address must be a ComboAddress. For example:</p> <pre>unblacklistIP(lt.remote)</pre> 
<p>•unblacklistLogin(\&lt;login\&gt;) - Remove the blacklist for the specified login. For example:</p> <pre>unblacklistLogin(lt.login)</pre> 
<p>•unblacklistIPLogin(\&lt;ip\&gt;, \&lt;login\&gt;) - Remove the blacklist for the specified IP-Login tuple. IP address must be a ComboAddress. For example:</p> <pre>unblacklistIPLogin(lt.remote, lt.login)</pre> 
<p>•unblacklistJA3(\&lt;ja3\&gt;) - Remove the blacklist for the specified JA3 hash. For example:</p> <pre>unblacklistJA3(lt.attrs.ja3)</pre> 
<p>•unblacklistIPJA3(\&lt;ip\&gt;, \&lt;ja3\&gt;) - Remove the blacklist for the specified IP-JA3 tuple. IP address must be a ComboAddress. For example:</p> <pre>unblacklistIPJA3(lt.remote, lt.attrs.ja3)</pre> 
<p>•checkBlacklistIP(\&lt;ip\&gt;) - Check if an IP is blacklisted. Return true if the IP is blacklisted. IP must be a ComboAddress. For example:</p> <pre>checkBlacklistIP(newCA(&quot;192.1.2.3&quot;))</pre> 
<p>•checkBlacklistLogin(\&lt;login\&gt;) - Check if a login is blacklisted. Return true if the login is blacklisted. For example:</p> <pre>checkBlacklistLogin(lt.login)</pre> 
<p>•checkBlacklistIPLogin(\&lt;ip\&gt;, \&lt;login\&gt;) - Check if a IP/login is blacklisted. Return true if the ip/login tuple is blacklisted. For example:</p> <pre>checkBlacklistIPLogin(lt.remote, lt.login)</pre> 
<p>•checkBlacklistJA3(\&lt;ja3\&gt;) - Check if a JA3 hash is blacklisted. Return true if the JA3 hash is blacklisted. For example:</p> <pre>checkBlacklistJA3(&quot;6734f37431670b3ab4292b8f60f29984&quot;)</pre> 
<p>•checkBlacklistIPJA3(\&lt;ip\&gt;, \&lt;ja3\&gt;) - Check if a IP/JA3 hash is blacklisted. Return true if the ip/JA3 tuple is blacklisted. For example:</p> <pre>checkBlacklistIPJA3(lt.remote, ja3_attr)</pre> 
<p>•getIPBlacklist() - Gets the current IP blacklist as an array. Each item in the array is a table containing three keys: expiration, reason and ip. For example, the following is an example table returned:</p> <pre>{ { reason=&quot;blacklisted&quot;, expiration=&quot;2025-Jun-20 15:09:34&quot;, ip=&quot;1.2.3.4&quot;} }</pre> 
<p>•getLoginBlacklist() - Gets the current login blacklist as an array. Each item in the array is a table containing three keys: expiration, reason and login. For example, the following is an example table returned:</p> <pre>{ { reason=&quot;blacklisted&quot;, expiration=&quot;2025-Jun-20 15:09:34&quot;, login=&quot;admin&quot;)</pre> 
<p>•getJA3Blacklist() - Gets the current JA3 blacklist as an array. Each item in the array is a table containing three keys: expiration, reason and ja3. For example, the following is an example table returned:</p> <pre>{ { reason=&quot;blacklisted&quot;, expiration=&quot;2025-Jun-20 15:09:34&quot;, ja3=&quot;8d172671cc8e3c9808e277df5fbf69ba&quot;)</pre> 
<p>•getIPLoginBlacklist() - Gets the current IP/Login blacklist as an array. Each item in the array is a table containing three keys: expiration, reason and ip_login. For example, the following is an example table returned:</p> <pre>{ { reason=&quot;blacklisted&quot;, expiration=&quot;2025-Jun-20 15:09:34&quot;, ip_login=&quot;1.2.3.4:admin&quot;} }</pre> 
<p>•getIPJA3Blacklist() - Gets the current IP/Login blacklist as an array. Each item in the array is a table containing three keys: expiration, reason and ip_ja3. For example, the following is an example table returned:</p> <pre>{ { reason=&quot;blacklisted&quot;, expiration=&quot;2025-Jun-20 15:09:34&quot;, ip_ja3=&quot;1.2.3.4:8d172671cc8e3c9808e277df5fbf69ba&quot;} }</pre> 
<p>•whitelistNetmask(\&lt;Netmask\&gt;, \&lt;expiry\&gt;, \&lt;reason string\&gt;) - Whitelist the specified netmask for expiry seconds, with the specified reason. Netmask address must be a Netmask object, e.g. created with newNetmask(). For example:</p> <pre>whitelistNetmask(newNetmask(&quot;12.32.0.0/16&quot;), 300, &quot;Known good network&quot;)</pre> 
<p>•whitelistIP(\&lt;ip\&gt;, \&lt;expiry\&gt;, \&lt;reason string\&gt;) - Whitelist the specified IP for expiry seconds, with the specified reason. IP address must be a ComboAddress. For example:</p> <pre>whitelistIP(lt.remote, 300, &quot;Known good IP&quot;)</pre> 
<p>•whitelistLogin(\&lt;login\&gt;, \&lt;expiry\&gt; \&lt;reason string\&gt;) - Whitelist the specified login for expiry seconds, with the specified reason. For example:</p> <pre>whitelistLogin(lt.login, 300, &quot;Known good login&quot;)</pre> 
<p>•whitelistIPLogin(\&lt;ip\&gt;, \&lt;login\&gt;, \&lt;expiry\&gt;, \&lt;reason string\&gt;) - Whitelist the specified IP-Login tuple for expiry seconds, with the specified reason. Only when that IP and login are received in the same login tuple will the request be whitelisted. IP address must be a ComboAddress. For example:</p> <pre>whitelistIPLogin(lt.remote, lt.login, 300, &quot;Known good IP and login&quot;)</pre> 
<p>•whitelistJA3(\&lt;ja3\&gt;, \&lt;expiry\&gt; \&lt;reason string\&gt;) - Whitelist the specified JA3 hash for expiry seconds, with the specified reason. For example:</p> <pre>whitelistJA3(lt.attrs.ja3, 300, &quot;Whitelisted client&quot;)</pre> 
<p>•whitelistIPJA3(\&lt;ip\&gt;, \&lt;ja3\&gt;, \&lt;expiry\&gt;, \&lt;reason string\&gt;) - Whitelist the specified IP-JA3 tuple for expiry seconds, with the specified reason. Only when that IP and JA3 hash are received in the same login tuple will the request be whitelisted. IP address must be a ComboAddress. For example:</p> <pre>whitelistIPLogin(lt.remote, lt.attrs.ja3, 300, &quot;JA3 and IP are well-known&quot;)</pre> 
<p>•unwhitelistNetmask(\&lt;Netmask\&gt;) Remove the whitelist for the specified netmask. Netmask address must be a Netmask object, e.g. created with newNetmask(). For example:</p> <pre>unwhitelistNetmask(newNetmask(&quot;12.32.0.0/16&quot;))</pre> 
<p>•unwhitelistIP(\&lt;ip\&gt;) - Remove the whitelist for the specified IP. IP address must be a ComboAddress. For example:</p> <pre>unwhitelistIP(lt.remote)</pre> 
<p>•unwhitelistLogin(\&lt;login\&gt;) - Remove the whitelist for the specified login. For example:</p> <pre>unwhitelistLogin(lt.login)</pre> 
<p>•unwhitelistIPLogin(\&lt;ip\&gt;, \&lt;login\&gt;) - Remove the whitelist for the specified IP-Login tuple. IP address must be a ComboAddress. For example:</p> <pre>unwhitelistIPLogin(lt.remote, lt.login)</pre> 
<p>•unwhitelistJA3(\&lt;ja3\&gt;) - Remove the whitelist for the specified JA3 hash. For example:</p> <pre>unwhitelistJA3(lt.attrs.ja3)</pre> 
<p>•unwhitelistIPJA3(\&lt;ip\&gt;, \&lt;ja3\&gt;) - Remove the whitelist for the specified IP-JA3 tuple. IP address must be a ComboAddress. For example:</p> <pre>unwhitelistIPLogin(lt.remote, lt.attrs.ja3)</pre> 
<p>•checkWhitelistIP(\&lt;ip\&gt;) - Check if an IP is whitelisted. Return true if the IP is whitelisted. IP must be a ComboAddress. For example:</p> <pre>checkWhitelistIP(newCA(&quot;192.1.2.3&quot;))</pre> 
<p>•checkWhitelistLogin(\&lt;login\&gt;) - Check if a login is whitelisted. Return true if the login is whitelisted. For example:</p> <pre>checkWhitelistLogin(lt.login)</pre> 
<p>•checkWhitelistIPLogin(\&lt;ip\&gt;, \&lt;login\&gt;) - Check if a IP/login is whitelisted. Return true if the ip/login tuple is whitelisted. For example:</p> <pre>checkWhitelistIPLogin(lt.remote, lt.login)</pre> 
<p>•checkWhitelistJA3(\&lt;ja3\&gt;) - Check if a JA3 hash is whitelisted. Return true if the JA3 is whitelisted. For example:</p> <pre>checkWhitelistJA3(lt.attrs.ja3)</pre> 
<p>•checkWhitelistIPJA3(\&lt;ip\&gt;, \&lt;ja3\&gt;) - Check if a IP/JA3 hash is whitelisted. Return true if the ip/ja3 tuple is whitelisted. For example:</p> <pre>checkWhitelistIPJA3(lt.remote, lt.attrs.ja3)</pre> 
<p>•getIPWhitelist() - Gets the current IP whitelist as an array. Each item in the array is a table containing three keys: expiration, reason and ip. For example, the following is an example table returned:</p> <pre>{ { reason=&quot;whitelisted&quot;, expiration=&quot;2025-Jun-20 15:09:34&quot;, ip=&quot;1.2.3.4&quot;} }</pre> 
<p>•getLoginWhitelist() - Gets the current login whitelist as an array. Each item in the array is a table containing three keys: expiration, reason and login. For example, the following is an example table returned:</p> <pre>{ { reason=&quot;whitelisted&quot;, expiration=&quot;2025-Jun-20 15:09:34&quot;, login=&quot;admin&quot;)</pre> 
<p>•getJA3Whitelist() - Gets the current JA3 whitelist as an array. Each item in the array is a table containing three keys: expiration, reason and ja3. For example, the following is an example table returned:</p> <pre>{ { reason=&quot;whitelisted&quot;, expiration=&quot;2025-Jun-20 15:09:34&quot;, ja3=&quot;8d172671cc8e3c9808e277df5fbf69ba&quot;)</pre> 
<p>•getIPLoginWhitelist() - Gets the current IP/Login whitelist as an array. Each item in the array is a table containing three keys: expiration, reason and ip_login. For example, the following is an example table returned:</p> <pre>{ { reason=&quot;whitelisted&quot;, expiration=&quot;2025-Jun-20 15:09:34&quot;, ip_login=&quot;1.2.3.4:admin&quot;} }</pre> 
<p>•getIPJA3Whitelist() - Gets the current IP/Login whitelist as an array. Each item in the array is a table containing three keys: expiration, reason and ip_ja3. For example, the following is an example table returned:</p> <pre>{ { reason=&quot;whitelisted&quot;, expiration=&quot;2025-Jun-20 15:09:34&quot;, ip_ja3=&quot;1.2.3.4:8d172671cc8e3c9808e277df5fbf69ba&quot;} }</pre> 
<p>•LoginTuple - The only parameter to both the allow and report functions is a LoginTuple table. This table contains the following fields:</p>

<p>•LoginTuple.remote - An IP address of type ComboAddress, representing the system performing login.</p>

<p>•LoginTuple.login - The username of the user performing the login.</p>

<p>•LoginTuple.pwhash - A hashed representation of the users password</p>

<p>•LoginTuple.success - Whether the user login was successful.</p>

<p>•LoginTuple.policy_reject - If the login was not successful only because of a policy-based reject from wforce (i.e. the username and password were correct).</p>

<p>•LoginTuple.attrs - Additional array of (single valued) attributes about the login, e.g. information about the user from LDAP. For example:</p> <pre>for k, v in pairs(lt.attrs) do
 if (k == &quot;ja3&quot;)
 then
         -- do something with the JA3 hash
 end
end</pre> 
<p>•LoginTuple.attrs_mv - Additional array of (multi-valued) attributes about the login. For example:</p> <pre>for k, v in pairs(lt.attrs_mv) do
 for i, vi in ipairs(v) do
         if ((k == &quot;xxx&quot;) and (vi == &quot;yyy&quot;))
         then
                 -- do something
         end
 end
end</pre> 
<p>•LoginTuple.device_id - An optional string that represents the device that the user logged in from. Also see device_attrs.</p>

<p>•LoginTuple.device_attrs - Additional array of attributes about the device, which is parsed from the device_attrs string. The protocol string is used to determine how to parse device_id, so that MUST also be present. For all protocols, the following keys are set wherever possible: os.family, os.major, os.minor. For http, the following additional keys are set wherever possible: device.family, device.model, device.brand, browser.family, browser.major, browser.minor. For imap, the following additional keys are set wherever possible: imapc.family, imapc.major, imapc.minor. For mobileapi, the following additional keys are set: app.name, app.brand, app.major, app.minor, device.family. For example:</p> <pre>if (lt.device_attrs[&quot;os.family&quot;] == &quot;Mac OS X&quot;)
then
    -- do something special for macOS
end</pre> 
<p>•LoginTuple.protocol - A string representing the protocol that was used to access mail, i.e. http, imap, pop3, mobileapi etc. LoginTuple.protocol MUST be set in order to parse device_id into device_attrs, however currently only http, imap and mobileapi are recognized protocols when parsing device_id. For example:</p> <pre>if (lt.protocol == &quot;http&quot;)
then
        -- do something
end</pre> 
<p>•LoginTuple.tls - A boolean representing whether the login session used TLS or not. If the client is using TLS offload proxies then it may be set to false.</p>

<p>•LoginTuple.session_id - An optional string representing the particular session that a user used to login. If this is not supplied by the wforce client, it will be an empty string.</p>

<p>•GeoIPRecord - The type returned by the lookupCity() function. See below for fields:</p>

<p>•GeoIPRecord.country_code - The two-letter country code e.g. &quot;US&quot;.</p>

<p>•GeoIPRecord.country_name - The country name, e.g. &quot;United States&quot;</p>

<p>•GeoIPRecord.region - The region, e.g. &quot;CA&quot;</p>

<p>•GeoIPRecord.city - The city name, e.g. &quot;Mountain View&quot;</p>

<p>•GeoIPRecord.postal_code - The postal code, e.g. &quot;93102&quot; or &quot;BA216AS&quot;</p>

<p>•GeoIPRecord.latitude - The latitude, e.g. 37.386001586914</p>

<p>•GeoIPRecord.longitude - The longitude, e.g. -122.08380126953</p>

<p>•CustomFuncArgs - The only parameter to custom functions is a CustomFuncArgs table. This table contains the following fields:</p>

<p>•CustomFuncArgs.attrs - Array of (single valued) attributes supplied by the caller. For example:</p> <pre>for k, v in pairs(args.attrs) do
 if (k == &quot;xxx&quot;)
 then
         -- do something
 end
end</pre> 
<p>•CustomFuncArgs.attrs_mv - Array of (multi-valued) attributes supplied by the caller. For example:</p> <pre>for k, v in pairs(args.attrs_mv) do
 for i, vi in ipairs(v) do
         if ((k == &quot;xxx&quot;) and (vi == &quot;yyy&quot;))
         then
                 -- do something
         end
 end
end</pre> 
<p>•incCustomStat(\&lt;stat name\&gt;) - Increment a custom statistics counter. The value of the counter will be logged every 5 minutes, and then reset. For example:</p> <pre>incCustomStat(&quot;custom_stat1&quot;)</pre> <h2>FILES</h2>
<p><b>/etc/wforce/wforce.conf</b></p> <h2>SEE ALSO</h2>
<p>wforce(1) wforce_webhook(5)</p>
