---
title: "Perlbal::Plugin::Throttle(3)"
name: "perlbal-plugin-throttle"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-plugin-throttle/"
description: "Perlbal::Plugin::Throttle – Perlbal plugin that throttles connections from hosts that connect too frequently."
---

<p>Perlbal::Plugin::Throttle – Perlbal plugin that throttles connections from hosts that connect too frequently.</p> <h2>SYNOPSIS</h2>
<pre><code>    # in perlbal.conf
    LOAD Throttle
    CREATE POOL web
        POOL web ADD 10.0.0.1:80
    CREATE SERVICE throttler
        SET role                        = reverse_proxy
        SET listen                      = 0.0.0.0:80
        SET pool                        = web
        # adjust throttler aggressiveness
        SET initial_delay               = 10
        SET max_delay                   = 60
        SET throttle_threshold_seconds  = 3
        SET max_concurrent              = 2
        SET ban_threshold               = 4
        SET ban_expiration              = 180
        # limit which requests are throttled
        SET path_regex                  = ^/webapp/
        SET method_regex                = ^GET$
        # allow or ban specific addresses or range (requires Net::CIDR::Lite)
        SET whitelist_file              = conf/whitelist.txt
        SET blacklist_file              = conf/blacklist.txt
        # granular logging (requires Perlbal::Plugin::Syslogger)
        SET log_events                  = ban,unban,throttled,banned
        SET log_only                    = false
        # share state between perlbals (requires Cache::Memcached::Async)
        SET memcached_servers           = 10.0.2.1:11211,10.0.2.2:11211
        SET memcached_async_clients     = 4
        SET instance_name               = mywebapp
        SET plugins                     = Throttle
    ENABLE throttler</code></pre><h2>DESCRIPTION</h2>
<p>This plugin intercepts HTTP requests to a Perlbal service and slows or drops connections from IP addresses which are determined to be connecting too fast.</p> <h2>BEHAVIOR</h2>
<p>An IP address address may be in one of four states depending on its recent activity; that state determines how new requests from the IP are handled:</p>
<ul> <li><b>allowed</b> <p>An IP begins in the <b>allowed</b> state. When a request is received from an IP in this state, the request is handled immediately and the IP enters the <b>probation</b> state.</p> </li> <li><b>probation</b> <p>If no requests are received from an IP in the <b>probation</b> state for <i>throttle_threshold_seconds</i>, it returns to the <b>allowed</b> state.</p> <p>When a new request is received from an IP in the <b>probation</b> state, the IP enters the <b>throttled</b> state and is assigned a <i>delay</i> property initially equal to <i>initial_delay</i>. Connection to a backend is postponed for <i>delay</i> seconds while perlbal continues to work. If the connection is still open after the delay, the request is then handled normally. A dropped connection does not change the IP's <i>delay</i> value.</p> </li> <li><b>throttled</b> <p>If no requests are received from an IP in the <b>throttled</b> state for <i>delay</i> seconds, it returns to the <b>probation</b> state.</p> <p>When a new request is received from an IP in the <b>throttled</b> state, its <i>violations</i> property is incremented, and its <i>delay</i> property is doubled (up to a maximum of <i>max_delay</i>). The request is postponed for the new value of <i>delay</i>.</p> <p>Only after the most recently created connection from a given IP exits the <b>throttled</b> state do <i>violations</i> and <i>delay</i> reset to 0.</p> <p>Furthermore, if the <i>violations</i> exceeds <i>ban_threshold</i>, the connection is closed and the IP moves to the <b>banned</b> state.</p> <p>IPs in the <b>throttled</b> state may have no more than <i>max_concurrent</i> connections being delayed at once. Any additional requests received in that circumstance are sent a &quot;503 Too many connections&quot; response. Long-running requests which have already been connected to a backend do not count towards this limit.</p> </li> <li><b>banned</b> <p>New connections from IPs in the banned state are immediately closed with a 403 error response.</p> <p>An IP leaves the <b>banned</b> state after <i>ban_expiration</i> seconds have elapsed.</p> </li>
</ul> <h2>FEATURES</h2>
<ul> <li>IP whitelist <p>Connections from IPs/CIDRs listed in the file specified by <i>whitelist_file</i> are always allowed.</p> </li> <li>IP blacklist <p>Connections from IPs/CIDRs listed in the file specified by <i>blacklist_file</i> immediately sent a &quot;403 Forbidden&quot; response.</p> </li> <li>Flexible attack response <p>For services where throttling should not normally be enabled, use the <i>default_action</i> tunable. When <i>default_action</i> is set to &quot;allow&quot;, new connections from non-white/blacklisted IPs will not be throttled.</p> <p>Furthermore, if throttling should only apply to specific clients, set <i>blacklist_action</i> to &quot;throttle&quot;. Blacklisted connections will then be throttled instead of denied.</p> </li> <li>Dynamic configuration <p>Most service tunables may be updated from the management port, after which the new values will be respected (although see &quot;CAVEATS&quot;). To reload the whitelist and blacklist files, issue the <i>throttle reload whitelist</i> or <i>throttle reload blacklist</i> command to the service.</p> </li> <li>Path specificity <p>Throttling may be restricted to URI paths matching the <i>path_regex</i> regex.</p> </li> <li>External shared state <p>The plugin stores state which IPs have been seen in a <b><a href="/docs/linux/man/1-memcached/">memcached</a></b>(1) instance. This allows many throttlers to share their state and also minimizes memory use within the perlbal. If state exceeds the capacity of the memcacheds, the least-recently seen IPs will be forgotten, effectively resetting them to the <b>allowed</b> state.</p> <p>Orthogonally, multiple throttlers which need to share memcacheds but not state may specify distinct <i>instance_name</i> values.</p> </li> <li>Logging <p>If Perlbal::Plugin::Syslogger is installed and registered with the service, Throttle can use it to send syslog messages regarding actions that are taken. Granular control for which events are logged is available via the <i>log_events</i> parameter. <i>log_events</i> is composed of one or more of the following events, separated by commas:</p> </li>
</ul> <ul> <li>ban <p>Log when a temporary local ban is added for an IP address.</p> </li> <li>unban <p>Log when a temporary local ban is removed for an IP address.</p> </li> <li>whitelisted <p>Log when a request is allowed because the source IP is on the whitelist.</p> </li> <li>blacklisted <p>Log when a request is denied or throttled because the source IP is on the blacklist.</p> </li> <li>banned <p>Log when a request is denied because the source IP is on the temporary ban list for connecting excessively.</p> </li> <li>concurrent <p>Log when a request is denied because the source IP has too many open connections waiting to be unthrottled.</p> </li> <li>throttled <p>Log when a request is throttled because the source IP was not on the whitelist or blacklist.</p> </li> <li>all <p>Enables all the above logging options.</p> </li> <li>none <p>Disables all the above logging options.</p> </li>
</ul>  <h2>CAVEATS</h2>
<ul> <li>Dynamic configuration changes <p>Changes to certain service tunables will not be noticed until the <b>throttle</b> <b>reload config</b> management command is issued. These include <i>log_events</i>, <i>path_regex</i>, and <i>method_regex</i>).</p> <p>Changes to certain other tunables will not be respected after the plugin has been registered. These include <i>memcached_servers</i> and <i>memcached_async_clients</i>.</p> </li> <li>List loading is blocking <p>The <i>throttle reload whitelist</i> and <i>throttle reload blacklist</i> management commands load the whitelist and blacklist files synchronously, which will cause the perlbal to hang until it completes.</p> </li> <li>Redirects <p>If a handled request returns a 30x response code and the redirect URI is also throttled, then the client's attempt to follow the redirect will necessarily be delayed by <i>initial_delay</i>. Fixing this would require that the plugin inspect the HTTP response headers, which would incur a lot of overhead. To workaround, try to have your backend not return 30x's if both the original and redirect URI are proxied by the same throttler instance (yes, this is difficult for the case where a backend 302s to add a trailing / to a directory).</p> </li>
</ul> <h2>OPTIONAL DEPENDENCIES</h2>
<ul> <li>Cache::Memcached::Async <p>Required for memcached support. This is the supported way to share state between different perlbal instances.</p> </li> <li>Net::CIDR::Lite <p>Required for blacklist/whitelist support.</p> </li> <li>Perlbal::Plugin::Syslogger <p>Required for event logging support.</p> </li>
</ul> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>List of tunables in Throttle.pm.</dd>
</dl> <h2>TODO</h2>
<dl> 
<dt>•</dt> 
<dd>Fix white/blacklist loading <p>Load CIDR lists asynchronously (perhaps in the manner of Perlbal::Pool::_load_nodefile_async).</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Adam Thomason, &lt;athomason@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2007-2011 by Say Media Inc, &lt;cpan@sixapart.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p>
