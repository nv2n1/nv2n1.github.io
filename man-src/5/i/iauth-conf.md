---
title: "iauth.conf(5)"
name: "iauth-conf"
section: "5"
letter: "i"
url: "/docs/linux/man/5-iauth-conf/"
description: "iauth.conf – The Internet Relay Chat Authentication Configuration File"
---

<p>iauth.conf – The Internet Relay Chat Authentication Configuration File</p> <h2>DESCRIPTION</h2>
<p>The <i>iauth.conf</i> file is read by the <i>iauth</i> program upon startup, it contains the list of modules that should be used to authenticate a particular connection. The list is ordered, which means that the first module to successfully authenticate a connection will be the last to be tried.</p>
<p>The file is divided in sections, the first section is used for iauth options, each subsequent section specifies a module with eventual options using the following format:</p>
 <pre>module <i>module-name</i>
[TAB]option = <i>string</i>
[TAB]host = <i>host-name</i>
[TAB]ip = <i>ip-address</i>
[TAB]timeout = <i>value</i>
[TAB]port = <i>value</i>
[TAB]reason = <i>string</i>
</pre><p>The section ends with an empty line. The <i>module-name</i> defines which module the section applies to. A particular module may be used in several sections. An option <i>string</i> of undefined format may be specified, it will then be passed to the module upon initialization, see the MODULES section to find out if a module accepts any option.</p><p>If <i>host-name</i> and <i>ip-address</i> fields are specified, then the module will only be used for connections matching one of the fields given in the configuration. An entry prefixed with the character ! indicates a negative match. IP addresses are checked first.</p>
<p>Port is mandatory for socks and webproxy modules and not used in others. It tells module what port it should connect to to do its work.</p>
<p>If no host nor ip entry is specified, then the module will always be used.</p>
<p>Reason is text to send to clients rejected by given module.</p>
<p>When writing a configuration file, one should <b>always</b> verify the syntax using the <i>iauth</i> program to avoid later problems.</p> <h2>IAUTH OPTIONS</h2>
<dl> 
<dt><b>timeout = &lt;seconds&gt;</b></dt> 
<dd>This allows one to specify how much time each module has to complete its work for each connection. This option can also be specified individually for each module. The default is 30 seconds.</dd> 
<dt><b>required</b></dt> 
<dd>By specifying this keyword, the IRC server is told not to accept new user connections unless the authentication is handled by <i>iauth</i>. This does NOT mean that the server will wait forever to get the data from iauth, see the <i>notimeout</i> option.</dd> 
<dt><b>notimeout</b></dt> 
<dd>By specifying this keyword, the IRC server is told not to accept a user connection if <i>iauth</i> hasn't finished its work in time. Note that modules specified after <i>delayed</i> keyword are not considered.</dd> 
<dt><b>extinfo</b></dt> 
<dd>This keyword allows extra information (user supplied username, and eventually password) to be received by <i>iauth</i> from the server. This is only useful if a module using this information is loaded.</dd> 
<dt><b>delayed</b></dt> 
<dd>All modules below this keyword will run in &quot;delayed&quot; execution mode. This means that ircd gets (fake) message that iauth is done with this client so that it allows it. Modules however do work as usual and upon deciding that this client should be removed, message is sent to ircd and client removed.</dd> 
<dt><b>shared &lt;name&gt; &lt;mod_name.so&gt;</b></dt> 
<dd>If iauth was compiled with Dynamically Shared Module support, it can be told to dynamically load a module using this option. The module can then be loaded.  </dd>
</dl> <h2>MODULES</h2>
<dl> 
<dt><b>pipe</b></dt> 
<dd>This module is provided as a replacement to the (now obsolete) R configuration lines supported by the IRC daemon. It runs an external program with the client IP and port as arguments. The program should output either 'Y' (Yes, let the client in), or 'N' (No, don't let them in). <p>Note that this module is quite expensive as it forks a separate process for each connection received by the IRC daemon.</p> <p>This module requires the following option: <b>prog=/path/to/external/program</b></p> </dd> 
<dt><b>socks</b></dt> 
<dd>This module performs a basic check to verify that the host where the connection originated from doesn't run a SOCKS v4 or v5 proxy server on a given in configuration port that is open to the world. It is useful to reject abusive clients using a relay to evade kill lines and bans. Multiple instances (with different ports) are allowed. <p>This module understands ten options: <b>reject</b> to reject connections originating from a host where an open proxy was detected, <b>log</b> to log hostnames where an open proxy is detected. <b>protocol</b> to log protocol errors <b>paranoid</b> to consider proxies which deny the request because of a userid/ident mismatch to be OPEN proxies. <b>megaparanoid</b> which is paranoid plus it considers all proxies not explicitly stating they are closed to be OPEN proxies -- that includes all protocol errors, unexpected results etc. <b>cache[=value]</b> to set the cache lifetime in minutes. By default, caching is enabled for 30 minutes. A value of 0 disables caching. <b>careful</b> to make sure socks v5 is properly configured with IP rulesets. Without this parameter, module will not send additional query and assume first positive answer as valid. <b>v4only</b> to check only socks v4. <b>v5only</b> to check only socks v5.</p> </dd> 
<dt><b>rfc931</b></dt> 
<dd>This module is for authentication TCP connections using the protocol defined in RFC 1413 (which obsoletes RFC 931). It is always loaded, and does not recognize the <i>host</i> nor <i>ip</i> fields.</dd> 
<dt><b>lhex</b></dt> 
<dd>This module acts as a proxy, communicating with a LHEx server to perform authentication of client connections. It takes a single (mandatory) option, which is the IP-address of the LHEx server to use.</dd> 
<dt><b>webproxy</b></dt> 
<dd>This module performs a basic HTTP CONNECT to verify that the host where the connection originated from doesn't run an open WWW proxy. It is useful to reject abusive clients using a relay to evade kill lines and bans. Multiple instances (with different ports) are allowed. <p>This module understands five options: <b>reject</b> to reject connections originating from a host where an open proxy was detected. <b>log</b> to log hostnames where an open proxy is detected. <b>cache[=value]</b> to set the cache lifetime in minutes. By default, caching is enabled for 30 minutes. A value of 0 disables caching. <b>careful</b> to make sure that we connected to our own ircd; without this parameter, module will accept any &quot;HTTP/1.? 200&quot; with an exception of servers sending &quot;Date:&quot; header along (which is common with some Apache+PHP configurations).</p>  </dd>
</dl> <h2>EXAMPLE</h2>
<p>The following file will cause the IRC daemon to reject all connections originating from a system where an open proxy is running for hosts within *.fr and *.enserb.u-bordeaux.fr but not for other hosts matching *.u-bordeaux.fr. For all connections, an ident lookup (RFC 1413) will be performed as well as checking for WWW proxy on port 8080 and 3128. In addition, every connection is authenticated with the LHEx server at IP-address 127.0.0.1. Client will be let in after ident and lhex are done but if socks or webproxy finds an open proxy, client will be removed asap.</p>
 <pre>module rfc931
module lhex
        option = 127.0.0.1
delayed
module socks
        option = reject,paranoid
        host = *.enserb.u-bordeaux.fr
        host = !*.u-bordeaux.fr 
        host = *.fr            
        port = 1080
module webproxy
        option = reject
        port = 8080
module webproxy
        option = reject,careful
        port = 3128
</pre> <h2>CAVEATS</h2>
<p>When the option <b>extinfo</b> is set, connections registering as a server or a service with the IRC server are not guaranteed to receive the &quot;user&quot; authentication provided by modules (such as the rfc931 module).</p> <h2>COPYRIGHT</h2>
<p>(c) 1998,1999 Christophe Kalt</p>
<p>For full COPYRIGHT see LICENSE file with IRC package.</p> <h2>FILES</h2>
<p>&quot;iauth.conf&quot;</p> <h2>SEE ALSO</h2>
<p>iauth(8)</p> <h2>AUTHOR</h2>
<p>Christophe Kalt.</p>
