---
title: "socksify(1)"
name: "socksify"
section: "1"
letter: "s"
url: "/docs/linux/man/1-socksify/"
description: "socksify – runtime socksification of selected programs"
---

<p>socksify – runtime socksification of selected programs</p> <h2>DESCRIPTION</h2>
<p>The shell script socksify is meant to aid in using socks with already compiled dynamic binaries. This works by setting the LD_PRELOAD environment variable to libdsocks. It will then attempt to wrap all networking-related system calls.</p>
<p>When used the script can socksify a program by simply prefixing the given program and its arguments with the socksify script, like in the example below.</p>
<p>$ socksify ftp ftp.example.org</p>
 <h2>ENVIRONMENT</h2>
<p>The socksify script, and the Dante socks library used by the socksify script, can interpret several environment variables.</p>
<dl> 
<dt><b>SOCKS_CONF</b></dt> 
<dd>Gives the name of the socks.conf file. Default is /etc/socks.conf, unless it was changed when compiling the Dante libsocks libraries. <p>Creating a socks.conf is the recommended way to use socksify, but socksify can also be used for most simple configurations without any socks.conf file, as long as the proxy server to use is set in one of the supported environment variables.</p> </dd> 
<dt><b>SOCKS_DEBUG</b></dt> 
<dd>Enables debug logging. The value given should be a number, one or up, indicating the level of debugging provided.</dd> 
<dt><b>SOCKS_LOGOUTPUT</b></dt> 
<dd>This value controls where the client library sends logoutput. It can be either <b>syslog</b>, <b>stdout</b>, <b>stderr</b>, a filename, or a combination. The default is nowhere.</dd> 
<dt><b>SOCKS_USERNAME</b></dt> 
<dd>Use the value of <b>SOCKS_USERNAME</b> as the username when doing username authentication.</dd> 
<dt><b>SOCKS_PASSWORD</b></dt> 
<dd>Use the value of <b>SOCKS_PASSWORD</b> as the password when doing username authentication. Not recommended as other users on the system might be able to see your password.</dd> 
<dt><b>SOCKS_SERVER</b>, <b>SOCKS4_SERVER</b>, <b>SOCKS5_SERVER</b>,</dt> 
<dd>These variables allow the address of the server to be specified without using a socks.conf file. If a socks.conf-file is present, it is ignored if any of these variables are set. <p>The accepted format is &lt;ipaddress&gt;:&lt;port&gt;. If the <b>SOCKS_SERVER</b> value is set, it indicates the specified server supports all socks versions supported by Dante. If if either of the other two variables are used, they indicate the given socks server supports only the corresponding socks version, v4 or v5. Note that if the socks server requires any form of authentication, you need to use <b>SOCKS5_SERVER</b>, as v4 does not support authentication.</p> </dd> 
<dt><b>HTTP_CONNECT_PROXY</b></dt> 
<dd>This variable can be used to specify the location of a HTTP proxy supporting the connect request. The format used to specify a HTTP proxy is http://&lt;ipaddress&gt;:&lt;port&gt;.</dd> 
<dt><b>UPNP_IGD</b></dt> 
<dd>This variable can be used to specify the location of a UPNP enabled IGD router. There are three possible value for this variable: a full URL, the interface name the router is reachable via, or the value &quot;broadcast&quot; to search for the IGD on all appropriate interfaces.  </dd> 
<dt><i>Note that if any of the above environment variables, indicating the</i></dt> 
<dd><i>proxy server to use are set, the Dante client will not parse the</i> <i></i><i></i><b>socks.conf</b><i> file.</i><b></b>  </dd> 
<dt><b>SOCKS_AUTOADD_LANROUTES</b></dt> 
<dd>If this variable is set to &quot;no&quot;, the client will not try to auto-add direct routes for all addresses on the LAN. The default is to add them.</dd> 
<dt><b>SOCKS_DISABLE_THREADLOCK</b></dt> 
<dd>If this variable is set, the client will not perform threadlocking. The default is for the client to attempt to figure out for itself whether the application to socksify needs threadlocking or not.</dd> 
<dt><b>SOCKS_DIRECTROUTE_FALLBACK</b></dt> 
<dd>If this is set to &quot;yes&quot;, the client will fallback to attempting a direct connection if the proxy route fails. The default is &quot;no&quot;.</dd>
</dl> <h2>FILES</h2>
<p><i>/etc/socks.conf</i></p> <h2>AUTHORS</h2>
<p>For inferno Nettverk A/S: <br/> Michael Shuldman <br/> Karl-Andre' Skevik</p> <h2>SEE ALSO</h2>
<p>socks.conf(5), sockd(8), sockd.conf(5)</p>
<p>Information about new releases and other related issues can be found on the <b>Dante</b> WWW home page: http://www.inet.no/dante/</p> <h2>BUGS</h2>
<p>See the accompanying BUGS file. New ones should be reported to dante-bugs@inet.no.</p>
