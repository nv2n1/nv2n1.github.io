---
title: "trackalert.conf(5)"
name: "trackalert-conf"
section: "5"
letter: "t"
url: "/docs/linux/man/5-trackalert-conf/"
description: "trackalert.conf – configuration file for trackalert daemon"
---

<p>trackalert.conf – configuration file for trackalert daemon</p> <h2>DESCRIPTION</h2>
<p>This file is read by <b>trackalert</b> and is a Lua script containing Lua commands to implement (a) configuration of the trackalert daemon and (b) functions that control the operation of the trackalert daemon in response to HTTP commands, specifically &quot;report&quot;.</p>
<p>An alternative version of this file can be specified with</p>
 <pre>trackalert -C private_trackalert.conf ...</pre> <h2>CONFIGURATION-ONLY FUNCTIONS</h2>
<p>The following functions are for configuration of trackalert only, and cannot be called inside the report or background functions:</p>

<p>•setACL(\&lt;list of netmasks\&gt;) - Set the access control list for the HTTP Server. For example, to allow access from any IP address, specify:</p> <pre>setACL({&quot;0.0.0.0/0&quot;})</pre> 
<p>•addACL(\&lt;netmask\&gt;) - Add a netmask to the access control list for the HTTP server. For example, to allow access from 127.0.0.0/8, specify:</p> <pre>addACL(&quot;127.0.0.0/8&quot;)</pre> 
<p>•addCustomWebHook(\&lt;custom webhook name\&gt;, \&lt;config key map\&gt;) - Add a custom webhook, i.e. one which can be called from Lua (using &quot;runCustomWebHook()&quot; - see below) with arbitrary data, using the specified configuration keys. See <b>trackalert_webhook(5)</b> for the supported config keys, and details of the HTTP(S) POST sent to webhook URLs. For example:</p> <pre>config_keys={}
config_keys[&quot;url&quot;] = &quot;http://webhooks.example.com:8080/webhook/&quot;
config_keys[&quot;secret&quot;] = &quot;verysecretcode&quot;
addCustomWebHook(&quot;mycustomhook&quot;, config_keys)</pre> 
<p>•addCustomStat(\&lt;stat name\&gt;) - Add a custom counter which can be used to track statistics. The stats for custom counters are logged every 5 minutes. The counter is incremented with the &quot;incCustomCounter&quot; command. For example:</p> <pre>addCustomStat(&quot;custom_stat1&quot;)</pre> 
<p>•webserver(\&lt;IP:port\&gt;, \&lt;password\&gt;) - (<b>deprecated - see addListener() instead</b>) Listen for HTTP commands on the specified IP address and port. The password is used to authenticate client connections using basic authentication. For example:</p> <pre>webserver(&quot;0.0.0.0:8084&quot;, &quot;super&quot;)</pre> 
<p>•addListener(\&lt;IP:port\&gt;, \&lt;useSSL\&gt;, \&lt;cert file\&gt;, \&lt;key file\&gt;, \&lt;options\&gt;) - (<b>replacement for webserver()</b>) Listen for HTTP commands on the specified IP address and port. If useSSL is true, then HTTPS must be used, and cert_file and key file are used, otherwise they are empty. Options contains a list of key value pairs to configure the TLS connection; these follow the command line option names in <i></i> &lt;https://www.openssl.org/docs/manmaster/man3/SSL_CONF_cmd.html&gt;. For example, &quot;min_protocol&quot; to set the minimum TLS protocol version. You can add as many listeners as you choose. For example:</p> <pre>addListener(&quot;0.0.0.0:8084&quot;, false, &quot;&quot;, &quot;&quot;, {})
addListener(&quot;1.2.3.4:1234&quot;, true, &quot;/etc/wforce/cert.pem&quot;, &quot;/etc/wforce/key.pem&quot;, {minimum_protocol=&quot;TLSv1.2&quot;})
addListener(&quot;[::1]:9000&quot;, true, &quot;/etc/wforce/cert.pem&quot;, &quot;/etc/wforce/key.pem&quot;, {minimum_protocol=&quot;TLSv1.3&quot;})</pre> 
<p>•setWebserverPassword(\&lt;Password\&gt;) - (<b>replacement for webserver password parameter</b>) Sets the basic authentication password for access to the webserver. This has been decoupled from the addListener() command because multiple listeners can now be created, which was not previously possible. For example:</p> <pre>setWebserverPassword(&quot;foobar&quot;)</pre> 
<p>•controlSocket(\&lt;IP[:port]\&gt;) - Listen for control connections on the specified IP address and port. If port is not specified it defaults to 5199. For example:</p> <pre>controlSocket(&quot;0.0.0.0:4004&quot;)</pre> 
<p>•setKey(\&lt;key\&gt;) - Use the specified key for authenticating connections from siblings. The key must be generated with makeKey() from the console. See <b>trackalert(1)</b> for instructions on running a console client. Returns false if the key could not be set (e.g. invalid base64). For example:</p> <pre>if not setKey(&quot;Ay9KXgU3g4ygK+qWT0Ut4gH8PPz02gbtPeXWPdjD0HE=&quot;)
    then
      ...</pre> 
<p>•setNumLuaStates(\&lt;num states\&gt;) - Set the number of Lua Contexts that will be created to run report commands. Defaults to 10 if not specified. See also setNumReportThreads() and setNumSchedulerThreads(). Should be at least equal to NumReportThreads \+ NumSchedulerThreads. For example:</p> <pre>setNumLuaStates(10)</pre> 
<p>•setNumWorkerThreads(\&lt;num threads\&gt;) - Set the number of threads in the pool used to receive webserver commands. Note that the report function itself is run in a separate report thread pool controlled by setNumReportThreads(). Defaults to 4 if not specified. For example:</p> <pre>setNumWorkerThreads(4)</pre> 
<p>•setMaxWebserverConns(\&lt;max conns\&gt;) - Set the maximum number of active connections to the webserver. This can be used to limit the effect of too many queries to trackalert. It defaults to 10,000. For example:</p> <pre>setMaxWebserverConns(5000)</pre> 
<p>•setNumReportThreads(\&lt;num threads\&gt;) - Set the number of threads in the pool used to run Lua report functions. Each thread uses a separate Lua Context, (see setNumLuaStates()). Defaults to 6 if not specified. For example:</p> <pre>setNumReportThreads(6)</pre> 
<p>•setNumSchedulerThreads(\&lt;num threads\&gt;) - Set the number of threads in the pool used to run scheduled background Lua functions. Each thread uses a separate Lua Context, the number of which is set with setNumLuaStates(). Defaults to 4 if not specified. For example:</p> <pre>setNumSchedulerThreads(2)</pre> 
<p>•setNumWebHookThreads(\&lt;num threads\&gt;) - Set the number of threads in the pool used to send webhook events. Defaults to 4 if not specified. For example:</p> <pre>setNumWebHookThreads(2)</pre> 
<p>•newGeoIP2DB(\&lt;db name\&gt;, \&lt;filename\&gt;) - Opens and initializes a GeoIP2 database. A name must be chosen, and the filename of the database to open must also be supplied. To obtain an object allowing lookups to be performed against the database, use the getGeoIP2DB() function. For example:</p> <pre>newGeoIP2DB(&quot;CityDB&quot;, &quot;/usr/share/GeoIP/GeoLite2-City.mmdb&quot;)</pre> 
<p>•initGeoIPDB() - (Deprecated - use newGeoIP2DB()). Initializes the country-level IPv4 and IPv6 GeoIP databases. If either of these databases is not installed, this command will fail and trackalert will not start. For example:</p> <pre>initGeoIPDB()</pre> 
<p>•initGeoIPCityDB() - (Deprecated - use newGeoIP2DB()). Initializes the city-level IPv4 and IPv6 GeoIP databases. If either of these databases is not installed, this command will fail and trackalert will not start. Ensure these databases have the right names if you’re using the free/lite DBs - you may need to create symbolic links e.g. GeoIPCityv6.dat → GeoLiteCityv6.dat. For example:</p> <pre>initGeoIPCityDB()</pre> 
<p>•initGeoIPISPDB() - (Deprecated - use newGeoIP2DB()). Initializes the ISP-level IPv4 and IPv6 GeoIP databases. If either of these databases is not installed, this command will fail and trackalert will not start. For example:</p> <pre>initGeoIPISPDB()</pre> 
<p>•setNumWebHookThreads(\&lt;num threads\&gt;) - Set the number of threads in the pool used to send webhook events. Defaults to 5 if not specified. For example:</p> <pre>setNumWebHookThreads(2)</pre> 
<p>•setNumWebHookConnsPerThread(\&lt;num conns\&gt;) - Set the maximum number of connections used by each WebHook thread. Defaults to 10 if not specified. This setting replaces the deprecated &quot;num_conns&quot; per-hook configuration setting. For example:</p> <pre>setNumWebHookConnsPerThread(50)</pre> 
<p>•setWebHookQueueSize(\&lt;queue size\&gt;) - Set the size of the queue for webhook events. If the queue gets too big, then webhooks will be discarded, and an error will be logged. The default queue size is 50000, which should be appropriate for most use-cases.</p> <pre>setWebHookQueueSize(100000)</pre> 
<p>•setWebHookTimeoutSecs(\&lt;timeout secs\&gt;) - Set the maximum time a request can take for webhooks. For example:</p> <pre>setWebHookTimeoutSecs(2)</pre> 
<p>•setReport(\&lt;report func\&gt;) - Tell trackalert to use the specified Lua function for handling all &quot;report&quot; commands. For example:</p> <pre>setReport(report)</pre> 
<p>•setBackground(\&lt;name\&gt;, \&lt;lua function\&gt; - The setBackground function registers a background function with a given name. The name is used when scheduling the function using the xxxScheduleBackgroundFunc() functions.</p> <pre>setBackground(&quot;mybg&quot;, backgroundFunc)</pre> 
<p>•cronScheduleBackgroundFunc(\&lt;cron string\&gt;, \&lt;background function name\&gt;) - Tells trackalert to run the specified function according to the given cron schedule (note the name given in setBackground() is used, <b>not</b> the actual function name). Note that cron ranges are not currently supported - if you want to schedule the same function to run for example on two different days of the week, then you would use two different calls to this function to achieve that. For example:</p> <pre>cronScheduleBackgroundFunc(&quot;0 0 1 * *&quot;, &quot;mybg&quot;)
cronScheduleBackgroundFunc(&quot;0 0 6 * *&quot;, &quot;mybg&quot;)</pre> 
<p>•intervalScheduleBackgroundFunc(\&lt;duration string\&gt;, \&lt;background function name\&gt;) - Tells trackalert to run the specified function at the interval given in duration string. The duration string is of the format h[h][:mm][:ss], so for example &quot;10&quot; would indicate an interval of 10 hours, &quot;00:00:01&quot; would indicate an interval of 1 second, and &quot;5:01&quot; would indicate an interval of 5 hours and 1 minute. For example:</p> <pre>intervalScheduleBackgroundFunc(&quot;00:30:00&quot;, &quot;mybg&quot;)
intervalScheduleBackgroundFunc(&quot;24&quot;, &quot;mybg&quot;)</pre> 
<p>•setCustomEndpoint(\&lt;name of endpoint\&gt;, \&lt;custom lua function\&gt;) - Create a new custom REST endpoint with the given name, which when invoked will call the supplied custom lua function. This allows admins to arbitrarily extend the trackalert REST API with new REST endpoints. Admins can create as many custom endpoints as they require. Custom endpoints can only be accessed via a POST method, and all arguments are passed as key-value pairs of a top-level &quot;attrs&quot; json object (these will be split into two tables - one for single-valued attrs, and the other for multi-valued attrs - see CustomFuncArgs below). Return information is passed with a boolean &quot;success&quot; and &quot;r_attrs&quot; json object containing return key-value pairs. For example:</p> <pre>function custom(args)
  for k,v in pairs(args.attrs) do
    infoLog(&quot;custom func argument attrs&quot;, { key=k, value=v });
  end
  -- return consists of a boolean, followed by { key-value pairs }
  return true, { key=value }
end
setCustomEndpoint(&quot;custom&quot;, custom)</pre> 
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
<p>•lookupCountry(\&lt;ComboAddress\&gt;) - (Deprecated - use the new GeoIP2 function). Returns the two-character country code of the country that the IP address is located in. A ComboAddress object can be created with the newCA() function. For example:</p> <pre>my_country = lookupCountry(my_ca)</pre> 
<p>•lookupISP(\&lt;ComboAddress\&gt;) - (Deprecated - use the new GeoIP2 function). Returns the name of the ISP hosting the IP address. A ComboAddress object can be created with the newCA() function. For example:</p> <pre>local my_isp = lookupISP(newCA(&quot;128.243.16.21&quot;))</pre> 
<p>•lookupCity(\&lt;ComboAddress\&gt;) - (Deprecated - use the new GeoIP2 function). Returns a map containing information about the IP address, such as the city name and latitude and longitude. See GeoIPRecord below for the full list of fields. For example:</p> <pre>local gip_record = lookupCity(lt.remote)
local my_city = gip_record.city
local my_latitude = gip_record.latitude</pre> 
<p>•newCA(\&lt;IP[:port]\&gt;) - Create and return an object representing an IP address (v4 or v6) and optional port. The object is called a ComboAddress. For example:</p> <pre>my_ca = newCA(&quot;192.128.12.82&quot;)</pre> 
<p>•ComboAddress:tostring() - Return a string representing the IP address. For example:</p> <pre>mystr = my_ca:tostring()</pre> 
<p>•newNetmaskGroup() - Return a NetmaskGroup object, which is a way to efficiently match IPs/subnets against a range. For example:</p> <pre>mynm = newNetmaskGroup()</pre> 
<p>•NetmaskGroup:addMask(\&lt;cidr\&gt;) - Add a mask to the NetmaskGroup, in cidr format. For example:</p> <pre>mynm:addMask(&quot;182.22.0.0/16&quot;)</pre> 
<p>•NetmaskGroup:match(\&lt;ip address\&gt;) - Match an IP address against a NetmaskGroup. The IP address must be a ComboAddress object. For example:</p> <pre>if (mynm.match(lt.remote))
then
    print(&quot;ip address matched&quot;)
end</pre> 
<p>•runCustomWebHook(\&lt;custom webhook name\&gt;, \&lt;webhook data\&gt;) - Run a previously configured custom webhook, using the supplied webhook data. By default the Content-Type of the data is &quot;application/json&quot;, however this can be changed using the &quot;content-type&quot; config key when configuring the custom webhook. Custom webhooks are run using the same thread pool as normal webhooks. For example:</p> <pre>runCustomWebHook(mycustomhook&quot;, &quot;{ \&quot;foo\&quot;:\&quot;bar\&quot; }&quot;)</pre> 
<p>•infoLog(\&lt;log string\&gt;, \&lt;key-value map\&gt;) - Log at LOG_INFO level the specified string, adding &quot;key=value&quot; strings to the log for all the kvs specified in the key-value map. For example:</p> <pre>infoLog(&quot;Logging is very important&quot;, { logging=1, foo=bar })</pre> 
<p>•vinfoLog(\&lt;log string\&gt;, \&lt;key-value map\&gt;) - Log at LOG_INFO level the specified string, adding &quot;key=value&quot; strings to the log for all the kvs specified in the key-value map, but only if trackalert was started with the (undocumented) -v flag (for verbose). For example:</p> <pre>vinfoLog(&quot;Logging is very important&quot;, { logging=1, foo=bar })</pre> 
<p>•warnLog(\&lt;log string\&gt;, \&lt;key-value map\&gt;) - Log at LOG_WARN level the specified string, adding &quot;key=value&quot; strings to the log for all the kvs specified in the key-value map. For example:</p> <pre>warnLog(&quot;Logging is very important&quot;, { logging=1, foo=bar })</pre> 
<p>•errorLog(\&lt;log string\&gt;, \&lt;key-value map\&gt;) - Log at LOG_ERR level the specified string, adding &quot;key=value&quot; strings to the log for all the kvs specified in the key-value map. For example:</p> <pre>errorLog(&quot;Logging is very important&quot;, { logging=1, foo=bar })</pre> 
<p>•debugLog(\&lt;log string\&gt;, \&lt;key-value map\&gt;) - Log at LOG_DEBUG level the specified string, adding &quot;key=value&quot; strings to the log for all the kvs specified in the key-value map, but only if trackalert was started with the (undocumented) -v flag (for verbose). For example:</p> <pre>debugLog(&quot;This will only log if trackalert is started with -v&quot;, { logging=1, foo=bar })</pre> 
<p>•LoginTuple - The only parameter to the report function is a LoginTuple table. This table contains the following fields:</p>

<p>•LoginTuple.remote - An IP address of type ComboAddress, representing the system performing login.</p>

<p>•LoginTuple.login - The username of the user performing the login.</p>

<p>•LoginTuple.pwhash - A hashed representation of the users password</p>

<p>•LoginTuple.success - Whether the user login was successful.</p>

<p>•LoginTuple.policy_reject - If the login was not successful only because of a policy-based reject from trackalert (i.e. the username and password were correct).</p>

<p>•LoginTuple.attrs - Additional array of (single valued) attributes about the login, e.g. information about the user from LDAP. For example:</p> <pre>for k, v in pairs(lt.attrs) do
 if (k == &quot;xxx&quot;)
 then
         -- do something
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

<p>•LoginTuple.device_attrs - Additional array of attributes about the device, which is parsed from the device_id string. The protocol string is used to determine how to parse device_id, so that MUST also be present. If device_attrs is already populated, it will be used as-is. For all protocols, the following keys are set wherever possible: os.family, os.major, os.minor. For http, the following additional keys are set wherever possible: device.family, device.model, device.brand, browser.family, browser.major, browser.minor. For imap, the following additional keys are set wherever possible: imapc.family, imapc.major, imapc.minor. For mobileapi, the following additional keys are set: app.name, app.brand, app.major, app.minor, device.family. For example:</p> <pre>if (lt.device_attrs[&quot;os.family&quot;] == &quot;Mac OS X&quot;)
then
    -- do something special for macOS
end</pre> 
<p>•LoginTuple.protocol - A string representing the protocol that was used to access mail, i.e. http, imap, pop3, mobileapi etc. LoginTuple.protocol MUST be set in order to parse device_id into device_attrs, however currently only http, imap and mobileapi are recognized protocols when parsing device_id. For example:</p> <pre>if (lt.protocol == &quot;http&quot;)
then
        -- do something
end</pre> 
<p>•LoginTuple.tls - A boolean representing whether the login session used TLS or not. If the client is using TLS offload proxies then it may be set to false.</p>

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
<p><b>/etc/wforce/trackalert.conf</b></p> <h2>SEE ALSO</h2>
<p>trackalert(1)</p> <h2>AUTHOR</h2>
<p>Open-Xchange 2018</p>
