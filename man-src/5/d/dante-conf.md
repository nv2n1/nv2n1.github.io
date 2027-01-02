---
title: "dante.conf(5)"
name: "dante-conf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dante-conf/"
description: "dante.conf – socks client configuration file syntax"
---

<p>dante.conf – socks client configuration file syntax</p> <h2>DESCRIPTION</h2>
<p>The configuration file for the socks client library allow control over logging and server selection. It is divided into two parts; global settings and routes. A line can be commented using the standard comment character <b>#</b>.</p> <h2>FORMAT</h2>
<p>The global settings are in the form of a keyword followed by a colon and the value.</p>
<dl> 
<dt><b>debug</b></dt> 
<dd>Setting this field to 1 turns on debugging.</dd> 
<dt><b>logoutput</b></dt> 
<dd>This value controls where the client library sends logoutput. It can be either <b>syslog</b>, <b>stdout</b>, <b>stderr</b>, a filename, or a combination. The default is no logging. Note that the value <b>syslog</b> may conflict with the program being socksified if the program also uses syslog.</dd>
</dl>
<dl> 
<dt><b>resolveprotocol</b></dt> 
<dd>The protocol used to resolve hostnames. Valid values are <b>udp</b>, <b>tcp</b> and <b>fake</b>. The default is <b>udp</b>.</dd> 
<dt><b>route.badexpire</b></dt> 
<dd>How long the &quot;bad&quot; marking of a route should remain set before it is removed. Default is 300 seconds.</dd> 
<dt><b>route.maxfail</b></dt> 
<dd>How many times a route can fail before it is marked as bad. Default is 1.</dd> 
<dt><b>timeout.connect</b></dt> 
<dd>The number of seconds the client will wait for a connect to the proxy server to complete. The default is 0, indicating the client should use the systems default.</dd>
</dl> <h2>ROUTES</h2>
<p>The routes are specified with a <b>route</b> keyword. Inside a pair of parenthesis ({}) a set of keywords control the behavior of the route. Each <b>route</b> can contain three address specifications; <b>from</b>, <b>to</b> and <b>via</b>. A route is selected for a connection based on the values within the <b>route</b> block.</p>
<p>When searching for a route to match the clients request, the library will first look for a <b>direct</b> route. Then for a <b>socks_v4</b> route, a <b>socks_v5</b> route, a <b>http</b> route, and lastly for a <b>upnp</b> route.</p>
<p>Depending on how the library is configured and environment variables set (see the manual for <b>socksify(1)</b>), there may or may not be an automatic fallback to an auto-generated <b>direct</b> route if no other route is found.</p>
<p>The <b>route</b> block can contain the following:</p>

<dl> 
<dt><b>ADDRESSES</b></dt> 
<dd>Each address field can consist of a IP-address (and where meaningful, a netmask, separated from the IP-address by a '<b>/</b>' sign.), a hostname, a domainname (designated by the leading '<b>.</b>'), or an interfacename (where meaningful). Each address can be followed by a optional <b>port</b> specifier.  </dd> 
<dt><b>from</b></dt> 
<dd>The route is used only by requests coming from the address given as value.</dd> 
<dt><b>to</b></dt> 
<dd>The route is used only by requests going to the address given as value.</dd> 
<dt><b>via</b></dt> 
<dd>Address of the proxy server that should be used as a gateway for the connection, or the special value <b>direct</b> to indicate the connection should be direct rather than go via any proxy server. <p>In the case of <b>upnp</b>, the address can also be the name of the interface to use for discovering the upnp controlpoint, if the full url for the IGD is not yet known, or the special value <b>broadcast</b> to indicate the client should broadcast for an upnp-router on all available network interfaces.</p>  </dd> 
<dt><b>port</b></dt> 
<dd>Parameter to <b>from</b>, <b>to</b> and <b>via</b>. Accepts the keywords <b>eq/=, ne/!=, ge/&gt;=, le/&lt;=, gt/&gt;, lt/&lt;</b> followed by a number. A portrange can also be given as &quot;port &lt;start #&gt; - &lt;end #&gt;&quot;, which will match all port numbers within the range &lt;start #&gt; and &lt;end #&gt;.  </dd>
</dl> <h2>Options</h2>
<dl> 
<dt><b>clientcompatibility</b></dt> 
<dd>Enables certain options for compatibility with broken servers. Valid values are: <b>necgssapi</b>, for compatibility with servers implementing gssapi the NEC socks way.</dd> 
<dt><b>command</b></dt> 
<dd>The server supports the given commands. Valid commands are <b>bind</b>, <b>bindreply</b>, <b>connect</b>, <b>udpassociate</b> and <b>udpreply</b>. The default is all commands supported by the protocols set for the route. <p>Can be used instead of, or to complement, <b>protocol</b>.</p> </dd> 
<dt><b>gssapi.enctype</b></dt> 
<dd>Which encryption to enforce for GSSAPI-authenticated communication. Possible values are <b>clear</b>, <b>integrity</b>, or <b>confidentiality</b>. The default is to try for confidentially, but accept whatever the server offers except <b>clear</b>, as <b>clear</b> is not part of the SOCKS GSSAPI standard.</dd> 
<dt><b>gssapi.servicename</b></dt> 
<dd>Which servicename to use when involving GSSAPI. Default is &quot;rcmd&quot;.  </dd> 
<dt><b>method</b></dt> 
<dd>List of authentication methods the <b>client</b> supports and which to offer the server. Currently supported values are <b>none</b>, <b>gssapi</b>, and <b>username</b>. The default is all supported methods.</dd> 
<dt><b>protocol</b></dt> 
<dd>The protocols the server supports. Supported values are <b>tcp</b> and <b>udp</b>. The default is all supported protocols.</dd> 
<dt><b>proxyprotocol</b></dt> 
<dd>The proxy protocols the server supports. Currently supported values are <b>socks_v4</b>, <b>socks_v5</b>, <b>http</b>, and <b>upnp</b>. The default is <b>socks_v4</b> and <b>socks_v5</b>. Note that if the socks server requires any form of authentication, you need to explicitly set this to to <b>socks_v5</b>, as v4 does not support authentication.</dd>
</dl> <h2>EXAMPLES</h2>
<p>See the example directory in the distribution.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SOCKS_USERNAME</b></dt> 
<dd>Use the value of <b>SOCKS_USERNAME</b> as the username when doing username authentication.</dd> 
<dt><b>SOCKS_PASSWORD</b></dt> 
<dd>Use the value of <b>SOCKS_PASSWORD</b> as the password when doing username authentication. Not recommended as other users on the system might be able to see your password.</dd> 
<dt><b>SOCKS_AUTOADD_LANROUTES</b></dt> 
<dd>If this variable is set to &quot;no&quot;, the client will not try to auto-add direct routes for all addresses on the LAN. The default is to add them.</dd> 
<dt><b>SOCKS_DISABLE_THREADLOCK</b></dt> 
<dd>If this variable is set, the client will not perform threadlocking. The default is for the client to attempt to figure out for itself whether the application to socksify needs threadlocking or not.</dd>
</dl>
<p>Some additional environment variables are documented in socksify(1).</p> <h2>FILES</h2>
<p><i>/etc/dante.conf</i></p> <h2>AUTHORS</h2>
<p>For inferno Nettverk A/S: <br/> Michael Shuldman <br/> Karl-Andre' Skevik</p> <h2>SEE ALSO</h2>
<p>socksify(1), danted(8), danted.conf(5)</p>

<p>Information about new releases and other related issues can be found on the <b>Dante</b> WWW home page: http://www.inet.no/dante/</p>
 <h2>BUGS</h2>
<p>See the accompanying BUGS file. New ones should be reported to dante-bugs@inet.no.</p>
