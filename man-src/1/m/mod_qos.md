---
title: "mod_qos(1)"
name: "mod_qos"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mod_qos/"
description: "mod_qos – quality of service module for the Apache Web server"
---

<p>mod_qos – quality of service module for the Apache Web server</p> <h2>DESCRIPTION</h2>
<p>mod_qos is a quality of service module for the Apache web server implementing control mechanisms that can provide different levels of priority to different HTTP requests.</p> <h2>OPTIONS</h2>
<dl> 
<dt>QS_LocRequestLimitDefault &lt;number&gt;, defines the default for the QS_LocRequestLimit and QS_LocRequestLimitMatch directive.</dt> 
 
<dt>QS_LocRequestLimit &lt;location&gt; &lt;number&gt;, defines the maximum number of concurrent requests allowed to access the specified location. Default is defined by the QS_LocRequestLimitDefault directive.</dt> 
 
<dt>QS_LocRequestPerSecLimit &lt;location&gt; &lt;number&gt;, defines the allowed number of requests per second to a location. Requests are limited by adding a delay to each requests. This directive should be used in conjunction with QS_LocRequestLimit only.</dt> 
 
<dt>QS_LocKBytesPerSecLimit &lt;location&gt; &lt;kbytes&gt;, defines the allowed download bandwidth to the defined kbytes per second. Responses areslowed by adding a delay to each response (non-linear, bigger files get longer delay than smaller ones). This directive should be used in conjunction with QS_LocRequestLimit only.</dt> 
 
<dt>QS_LocRequestLimitMatch &lt;regex&gt; &lt;number&gt;, defines the number of concurrent requests to the uri (path and query) pattern. Default is defined by the QS_LocRequestLimitDefault directive.</dt> 
 
<dt>QS_LocRequestPerSecLimitMatch &lt;regex&gt; &lt;number&gt;, defines the allowed number of requests per second to the uri (path and query) pattern. Requests are limited by adding a delay to each requests. This directive should be used in conjunction with QS_LocRequestLimitMatch only.</dt> 
 
<dt>QS_LocKBytesPerSecLimitMatch &lt;regex&gt; &lt;kbytes&gt;, defines the allowed download bandwidth to the location matching the defined URL (path and query) pattern. Responses are slowed down by adding a delay to each response (non-linear, bigger files get longer delay than smaller ones). This directive should be used in conjunction with QS_LocRequestLimitMatch only.</dt> 
 
<dt>QS_CondLocRequestLimitMatch &lt;regex&gt; &lt;number&gt; &lt;pattern&gt;, defines the number of concurrent requests to the uri (path and query) regex. Rule is only enforced if the QS_Cond variable matches the specified pattern (regex).</dt> 
 
<dt>QS_EventRequestLimit &lt;variable&gt;[=&lt;regex&gt;] &lt;number&gt;, defines the number of concurrent events. Directive works similar to QS_LocRequestLimit, but counts the requests having the same environment variable (and optionally matching its value, too) rather than those that have the same URL pattern.</dt> 
 
<dt>QS_EventPerSecLimit [!]&lt;variable&gt; &lt;number&gt;, defines how often requests may have the defined environment variable (literal string) set. It measures the occurrences of the defined environment variable on a request per seconds level and tries to limit this occurrence to the defined number. It works similar to as QS_LocRequestPerSecLimit, but counts only the requests with the specified variable (or without it if the variable name is prefixed by a '!'). If a request matches multiple events, the rule with the lowest bandwidth is applied. Events are limited by adding a delay to each request causing an event.</dt> 
 
<dt>QS_EventKBytesPerSecLimit [!]&lt;variable&gt; &lt;kbytes&gt;, throttles the download bandwidth of all requests having the defined variable set to the defined kbytes per second. Responses are slowed by adding a delay to each response (non-linear, bigger files get longer delay than smaller ones). By default, no limitation is active. This directive should be used in conjunction with QS_EventRequestLimit only (you must use the same variable name for both directives).</dt> 
 
<dt>QS_EventLimitCount &lt;env-variable&gt; &lt;number&gt; &lt;seconds&gt;, defines the maximum number of events allowed within the defined time. Requests are denied when reaching this limitation for the specified time (blocked at request level).</dt> 
 
<dt>QS_CondEventLimitCount &lt;env-variable&gt; &lt;number&gt; &lt;seconds&gt; &lt;pattern&gt;, same as QS_EventLimitCount but blocks requests only if the QS_Cond variable matches the specified pattern (regex).</dt> 
 
<dt>QS_SrvMaxConn &lt;number&gt;, defines the maximum number of concurrent TCP connections for this server (virtual host).</dt> 
 
<dt>QS_SrvMaxConnClose &lt;number&gt;[%], defines the maximum number of concurrent TCP connections until the server disables keep-alive for this server (closes the connection after each requests. You may specify the number of connections as a percentage of MaxClients if adding the suffix '%' to the specified value.</dt> 
 
<dt>QS_SrvMaxConnPerIP &lt;number&gt; [&lt;connections&gt;], defines the maximum number of connections per source IP address for this server (virtual host). 'connections' defines the number of busy connections of the server (all virtual hosts) to enable this limitation, default is 0.</dt> 
 
<dt>QS_SrvMaxConnExcludeIP &lt;addr&gt;, excludes an IP address or address range from being limited.</dt> 
 
<dt>QS_SrvMinDataRateIgnoreVIP tells the QS_SrvMaxConnPerIP directive to ignore (if set to &quot;on&quot;) the VIP status of clients. Default is &quot;off&quot;, which means that QS_SrvMaxConnPerIP is disabled for VIPs.</dt> 
 
<dt>QS_SrvSerialize 'on'|'off' [&lt;seconds&gt;], ensures that not more than one request having the QS_SrvSerialize variable set is processed at the same time by serializing them (process one after each other).</dt> 
 
<dt>QS_SrvDataRateOff, disables the QS_SrvRequestRate and QS_SrvMinDataRate enforcement for a virtual host (only port/address based but not for name based virtual hosts).</dt> 
 
<dt>QS_SrvRequestRate &lt;bytes per seconds&gt; [&lt;max bytes per second&gt;], defines the minimum upload throughput a client must generate. See also QS_SrvMinDataRate.</dt> 
 
<dt>QS_SrvMinDataRate &lt;bytes per seconds&gt; [&lt;max bytes per second&gt; [&lt;connections&gt;]], defines the minimum upload/download throughput a client must generate (the bytes send/received by the client per seconds). This bandwidth is measured while transmitting the data (request line, header fields, request body, or response data). The client connection get closed if the client does not fulfill the required data rate and the IP address of the causing client get marked in order to be handled with low priority (see the QS_ClientPrefer directive). The &quot;max bytes per second&quot; activates dynamic minimum throughput control: The required minimal throughput is increased in parallel to the number of concurrent clients sending/receiving data. The &quot;max bytes per second&quot; setting is reached when the number of sending/receiving clients is equal to the MaxClients setting. The &quot;connections&quot; argument is used to specify the number of busy TCP connections a server must have to enable this feature (0 by default). No limitation is set by default.</dt> 
 
<dt>QS_SrvMinDataRateOffEvent '+'|'-'&lt;env-variable&gt;, disables the minimal data rate enfocement (QS_SrvMinDataRate) for a certain connection if the defined environment variable has been set. The '+' prefix is used to add a variable to the configuration while the '-' prefix is used to remove a variable.</dt> 
 
<dt>QS_SrvMinDataRateIgnoreVIP tells the QS_SrvMinDataRate directive to ignore (if set to &quot;on&quot;) the VIP status of clients. Default is &quot;off&quot;, which means that QS_SrvMinDataRate is disabled for VIPs.</dt> 
 
<dt>QS_SrvSampleRate &lt;seconds&gt;, defines the sampling rate used by the QS_SrvMinDataRate directive to measure the throughput of a connection.</dt> 
 
<dt>QS_DenyRequestLine '+'|'-'&lt;id&gt; 'log'|'deny' &lt;regular expression&gt;, generic request line (method, path, query and protocol) filter used to deny access for requests matching the defined regular expression. '+' adds a new rule while '-' removes a rule for a location. The action is either 'log' (access is granted but rule match is logged) or 'deny' (access is denied).</dt> 
 
<dt>QS_DenyPath, same as QS_DenyRequestLine but applied to the path only.</dt> 
 
<dt>QS_DenyQuery, same as QS_DenyRequestLine but applied to the query only.</dt> 
 
<dt>QS_DenyEvent '+'|'-'&lt;id&gt; 'log'|'deny' [!]&lt;variable&gt;, matches requests having the defined process environment variable set (or NOT set if prefixed by a '!'). The action taken for matching rules is either 'log' (access is granted but the rule match is logged) or 'deny' (access is denied).</dt> 
 
<dt>QS_PermitUri, '+'|'-'&lt;id&gt; 'log'|'deny' &lt;regular expression&gt;, generic request filter applied to the request uri (path and query). Only requests matching at least one QS_PermitUri pattern are allowed. If a QS_PermitUri pattern has been defined an the request does not match any rule, the request is denied albeit of any server resource availability (allow list). All rules must define the same action. Regular expression is case sensitive.</dt> 
 
<dt>QS_DenyBody 'on'|'off', enabled body data filter (obsolete).</dt> 
 
<dt>QS_DenyQueryBody 'on'|'off', enabled body data filter for QS_DenyQuery.</dt> 
 
<dt>QS_PermitUriBody 'on'|'off', enabled body data filter for QS_PermitUriBody.</dt> 
 
<dt>QS_InvalidUrlEncoding 'log'|'deny'|'off', enforces correct URL decoding in conjunction with the QS_DenyRequestLine, QS_DenyPath, and QS_DenyQuery directives. Default is &quot;off&quot;.</dt> 
 
<dt>QS_LimitRequestBody &lt;bytes&gt;, limits the allowed size of an HTTP request message body.</dt> 
 
<dt>QS_DenyDecoding 'uni', enabled additional string decoding functions which are applied before matching QS_Deny* and QS_Permit* directives. Default is URL decoding (%xx, , '+').</dt> 
 
<dt>QS_DenyInheritanceOff, disable inheritance of QS_Deny* and QS_Permit* directives to a location.</dt> 
 
<dt>QS_RequestHeaderFilter 'on'|'off'|'size', filters request headers by allowing only these headers which match the request header rules defined by mod_qos. Request headers which do not conform these definitions are either dropped or the whole request is denied. Custom request headers may be added by the QS_RequestHeaderFilterRule directive. Using the 'size' option, the header field max. size is verified only (similar to LimitRequestFieldsize but using individual values for each header type) while the pattern is ignored.</dt> 
 
<dt>QS_ResponseHeaderFilter 'on'|'off', filters response headers by allowing only these headers which match the response header rules defined by mod_qos. Response headers which do not conform these definitions are dropped.</dt> 
 
<dt>QS_RequestHeaderFilterRule &lt;header name&gt; 'drop'|'deny' &lt;regular expression&gt; &lt;size&gt;, used to add custom request header filter rules which override the internal filter rules of mod_qos. Directive is allowed in global server context only.</dt> 
 
<dt>QS_ResponseHeaderFilterRule &lt;header name&gt; &lt;regular expression&gt; &lt;size&gt;, used to add custom response header filter rules which override the internal filter rules of mod_qos. Directive is allowed in global server context only.</dt> 
 
<dt>QS_MileStone 'log'|'deny' &lt;pattern&gt; [&lt;thinktime&gt;], defines request line patterns a client must access in the defined order as they are defined in the configuration file.</dt> 
 
<dt>QS_MileStoneTimeout &lt;seconds&gt;, defines the time in seconds within a client must reach the next milestone. Default are 3600 seconds.</dt> 
 
<dt>QS_SessionCookieName &lt;name&gt;, defines a custom session cookie name, default is MODQOS.</dt> 
 
<dt>QS_SessionCookiePath &lt;path&gt;, defines the cookie path, default is &quot;/&quot;.</dt> 
 
<dt>QS_SessionTimeout &lt;seconds&gt;, defines the session life time for a VIP. It is only used for session based (cookie) VIP identification (not for IP based). Default is 3600 seconds.</dt> 
 
<dt>QS_SessionKey &lt;string&gt;, secret key used for cookie encryption. Used when using the same session cookie for multiple web servers (load balancing) or sessions should survive a server restart. By default, a random key is used which changes every server restart.</dt> 
 
<dt>QS_VipHeaderName &lt;name&gt;[=&lt;regex&gt;] [drop], defines an HTTP response header which marks a user as a VIP. mod_qos creates a session for this user by setting a cookie, e.g., after successful user authentication. Tests optionally its value against the provided regular expression. Specify the action 'drop' if you want mod_qos to remove this control header from the HTTP response.</dt> 
 
<dt>QS_VipIPHeaderName &lt;name&gt;[=&lt;regex&gt;] [drop], defines an HTTP response header which marks a client source IP address as a VIP. Tests optionally its value against the provided regular expression. Specify the action 'drop' if you want mod_qos to remove this control header from the HTTP response.</dt> 
 
<dt>QS_VipUser, creates a VIP session for users which have been authenticated by the Apache server, e.g., by the standard mod_auth* modules. It works similar to the QS_VipHeaderName directive.</dt> 
 
<dt>QS_VipIpUser, marks a source IP address as a VIP if the user has been authenticated by the Apache server, e.g. by the standard mod_auth* modules. It works similar to the QS_VipIPHeaderName directive.</dt> 
 
<dt>QS_UserTrackingCookieName &lt;name&gt; [&lt;path&gt;] [&lt;domain&gt;] ['session'] ['jsredirect'], enables the user tracking cookie by defining a cookie name. The &quot;path&quot; parameter is an option cookie check page which is used to ensure the client accepts cookies. The &quot;domain&quot; option defines the Domain attriibute for the Set-Cookie header. The option &quot;session&quot; indicates that the cookie shall be a session cookie expiring when the user closes it's browser. User tracking requires mod_unique_id. This feature is disabled by default. Ignores QS_LogOnly.</dt> 
 
<dt>QS_SetEnvIf [!]&lt;variable1&gt;[=&lt;regex&gt;] [[!]&lt;variable2&gt;] [!]&lt;variable=value&gt;, sets (or unsets) the 'variable=value' (literal string) if variable1 (literal string) AND variable2 (literal string) are set in the request environment variable list (not case sensitive). This is used to combine multiple variables to a new event type. Alternatively, a regular expression can be specified for variable1's value and variable2 must be omitted in order to simply set a new variable if the regular expression matches.</dt> 
 
<dt>QS_SetEnvIfCmpP &lt;env-variable1&gt; eq|ne|gt|lt &lt;env-variable2&gt; [!]&lt;env-variable&gt;[=&lt;value&gt;], sets the specified environment variable if the specified env-variables are alphabetically or numerical equal (eq), not equal (ne), greater (gt), less (lt).</dt> 
 
<dt>QS_SetEnvIfQuery &lt;regex&gt; [!]&lt;variable&gt;[=value], directive works quite similar to the SetEnvIf directive of the Apache module mod_setenvif, but the specified regex is applied against the query string portion of the request line. The directive recognizes the occurrences of $1..$9 within value and replaces them by the sub-expressions of the defined regex pattern.</dt> 
 
<dt>QS_SetEnvIfParp &lt;regex&gt; [!]&lt;variable&gt;[=value], directive parsing the request payload using the Apache module mod_parp. It matches the request URL query and the HTTP request message body data as well ('application/x-www-form-urlencoded', 'multipart/form-data', and 'multipart/mixed') and sets the defined process variable (quite similar to the QS_SetEnvIfQuery directive). The directive recognizes the occurrences of $1..$9 within value and replaces them by the sub-expressions of the defined regex pattern. This directive activates mod_parp for every request to the virtual host. You may deactivate mod_parp for selected requests using the SetEnvIf directive: unset the variable 'parp' to do so. Important: request message body processing requires that the server loads the whole request into its memory (at least twice the length of the message). You should limit the allowed size of the HTTP request message body using the QS_LimitRequestBody directive when using QS_SetEnvIfParp!</dt> 
 
<dt>QS_SetEnvIfBody &lt;regex&gt; [!]&lt;variable&gt;[=value], parses the request body using the Apache module mod_parp. Specify the content types to process using the mod_parp directive PARP_BodyData and ensure that mod_parp is enabled using the SetEnvIf directive of the Apache module mod_setenvif. You should limit the allowed size of HTTP requests message body using the QS_LimitRequestBody directive when using mod_parp. The directive recognizes the occurrence of $1 within the variable value and replaces it by the sub-expressions of the defined regex pattern.</dt> 
 
<dt>QS_SetEnvStatus (deprecated, use QS_SetEnvIfStatus)</dt> 
 
<dt>QS_SetEnvIfStatus &lt;status code&gt; &lt;variable&gt;, adds the defined request environment variable if the HTTP status code matches the defined value. The value 'QS_SrvMinDataRate' may be used as a special status code to set a QS_Block event in order to handle connection close events caused by QS_SrvMinDataRate rules while the status 'NullConnection' may be used to mark connections which are closed before any HTTP request has ever been received. The 'QS_SrvMaxConnPerIP' value may be used to count QS_Block events for connections closed by the QS_SrvMaxConnPerIP directive. The 'BrokenConnection' value may be used to mark clients not reading the full HTTP response.</dt> 
 
<dt>QS_SetEnvResBody (deprecated, use QS_SetEnvIfResBody)</dt> 
 
<dt>QS_SetEnvIfResBody &lt;string&gt; [!]&lt;variable&gt;, adds the defined request environment variable (e.g. QS_Block) if the HTTP response body contains the defined literal string. Supports only one pattern per location.</dt> 
 
<dt>QS_SetEnv &lt;variable&gt; &lt;value&gt;, sets the defined variable with the value where the value string may contain other environment variables surrounded by &quot;${&quot; and &quot;}&quot;. The variable is only set if all defined variables within the value can be resolved.</dt> 
 
<dt>QS_SetReqHeader [!]&lt;header name&gt; &lt;variable&gt; ['late'], sets the defined HTTP request header to the request if the specified environment variable is set.</dt> 
 
<dt>QS_UnsetReqHeader &lt;header name&gt;, Removes the specified header from the request.</dt> 
 
<dt>QS_UnsetResHeader &lt;header name&gt;, Removes the specified header from the response.</dt> 
 
<dt>QS_SetEnvResHeader &lt;header name&gt; [drop], sets the defined HTTP response header (name and value) to the request environment variables Deletes the header if the action 'drop' has been specified.</dt> 
 
<dt>QS_SetEnvResHeaderMatch &lt;header name&gt; &lt;regex&gt;, sets the defined HTTP response header (name and value) to the request environment variables if the specified regular expression matches the header value.</dt> 
 
<dt>QS_SetEnvRes &lt;variable&gt; &lt;regex&gt; &lt;variable2&gt;[=&lt;value&gt;], sets the environment variable2 if the regular expression matches against the value of the environment variable. Occurrences of $1..$9 within the value and replace them by parenthesized subexpressions of the regular expression.</dt> 
 
<dt>QS_RedirectIf &lt;variable&gt; &lt;regex&gt; [&lt;code&gt;:]&lt;url&gt;, redirects the client to the configured url if the regular expression matches the value of the the environment variable.</dt> 
 
<dt>QS_ClientEntries &lt;number&gt;, defines the number of individual clients managed by mod_qos. Default is 50000. Directive is allowed in global server context only.</dt> 
 
<dt>QS_ClientPrefer [&lt;percent&gt;], prefers known VIP clients when server has less than 80% (or the configured value) of free TCP connections. Preferred clients are VIP clients (or those without any negative penalties), see QS_VipHeaderName directive. Directive is allowed in global server context only.</dt> 
 
<dt>QS_ClientTolerance &lt;percent&gt;, defines the allowed tolerance (variation) from a &quot;normal&quot; client (average) in percent. Default is 20%. Directive is allowed in global server context only.</dt> 
 
<dt>QS_ClientContentTypes &lt;html&gt; &lt;css/js&gt; &lt;images&gt; &lt;other&gt; &lt;304&gt;, defines the distribution of HTTP response content types a client normally receives when accessing the server. mod_qos normally learns the average behavior automatically by default but you may specify a static configuration in order to avoid influences by a high number of abnormal clients.</dt> 
 
<dt>QS_ClientEventBlockCount &lt;number&gt; [&lt;seconds&gt;], defines the maximum number of QS_Block allowed within the defined time (default are 10 minutes). Directive is allowed in global server context only.</dt> 
 
<dt>QS_ClientEventBlockExcludeIP &lt;addr&gt;, excludes an IP address or address range from being limited by QS_ClientEventBlockCount.</dt> 
 
<dt>QS_ClientEventLimitCount &lt;number&gt; [&lt;seconds&gt; [&lt;variable&gt;]], defines the maximum number of the specified environment variable (QS_Limit by default) allowed within the defined time (default are 10 minutes). Directive is allowed in global server context only.</dt> 
 
<dt>QS_CondClientEventLimitCount &lt;number&gt; &lt;seconds&gt; &lt;variable&gt; &lt;pattern&gt;, defines the maximum number of the specified environment variable allowed within the defined time. Directive works similar as QS_ClientEventLimitCount but requests are only blocked if the QS_Cond variable matches the defined pattern (regex). Directive is allowed in global server context only.</dt> 
 
<dt>QS_ClientEventPerSecLimit &lt;number&gt;, defines the number events pro seconds on a per client (source IP) basis. Events are identified by requests having the QS_Event variable set. Directive is allowed in global server context only.</dt> 
 
<dt>QS_ClientEventRequestLimit &lt;number&gt;, defines the allowed number of concurrent requests coming from the same client source IP address having the QS_EventRequest variable set. Directive is allowed in global server context only.</dt> 
 
<dt>QS_ClientSerialize, serializes requests having the QS_Serialize variable set if they are coming from the same IP address.</dt> 
 
<dt>QS_ClientIpFromHeader &lt;header&gt;, defines a HTTP request header to read the client's source IP address from (instead of taking the IP address of the client opening the TCP connection).</dt> 
 
<dt>QS_ClientGeoCountryDB &lt;path&gt;, path to the geograpical database file.</dt> 
 
<dt>QS_ClientGeoCountryPriv &lt;list&gt; &lt;connections&gt; ['excludeUnknown'], defines a comma separated list of country codes for origin client IP address which are allowed to access the server if the number of busy TCP connections reaches the defined number of connections while others are denied access. Clients whose IP can't be mapped to a country code can be excluded from the limitation by configuring the 'excludeUnknown' argument.</dt> 
 
<dt>Overrides QS_ClientIpFromHeader for the use with QS_Country variable.</dt> 
 
<dt>QS_ErrorPage &lt;url&gt;, defines a custom error page.</dt> 
 
<dt>QS_ErrorResponseCode &lt;code&gt;, defines the HTTP response code which is used when a request is denied, default is 500.</dt> 
 
<dt>QS_ForcedClose 'on'|'off', defines if mod_qos connection handler shall exit with an error code (on) or not. Default is on (except for Apache 2.4.49).</dt> 
 
<dt>QS_LogOnly 'on'|'off', enables the log only mode of the module where no limitations are enforced. Default is off. Directive is allowed in global server context only.</dt> 
 
<dt>QS_LogEnv 'on'|'off', enables logging of environment variables.</dt> 
 
<dt>QS_SupportIPv6 'on'|'off', enables IPv6 address support. Default is on.</dt> 
 
<dt>QS_SemMemFile &lt;path&gt;, optional path to a directory or file which shall be used for file based semaphores/shared memory usage, e.g. /var/tmp.</dt> 
 
<dt>QS_MaxClients &lt;number&gt;, optional override for mod_qos's MaxClients/MaxRequestWorkers calculation which defines the maximum number of TCP connections the server can handle.</dt> 
 
<dt>QS_DisableHandler 'on'|'off', disables the qos-viewer and qos-console for a virtual host</dt> 
 
<dt>QS_Status 'on'|'off', writes a log message containing server statistics once every minute. Default is off.</dt> 
 
<dt>QS_EventCount 'on'|'off', enables error event counting (counters are shown in the machine-readable version of the status viewer). Default is off.</dt> 
 
<dt>QSLog &lt;arg&gt;, used to configure a global (per Apache instance) 'qslog' logger.</dt> 

</dl> <h2>AUTHOR</h2>
<p>Pascal Buchbinder, http://mod-qos.sourceforge.net/</p>
