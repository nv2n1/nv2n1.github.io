---
title: "rpcinfo(8)"
name: "rpcinfo"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpcinfo/"
description: "rpcinfo – report RPC information"
---

<p><code>rpcinfo</code> – report RPC information</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rpcinfo</code></td> <td>[<code>-m</code> <code>|</code> <code>-s</code>] [<var>host</var>]</td> </tr>
</table><table> <tr> <td><code>rpcinfo</code></td> <td><code>-p</code> [<var>host</var>]</td> </tr>
</table><table> <tr> <td><code>rpcinfo</code></td> <td><code>-T</code> <var>transport</var> <var>host</var> <var>prognum</var> [<var>versnum</var>]</td> </tr>
</table><table> <tr> <td><code>rpcinfo</code></td> <td><code>-l</code> [<code>-T</code> <var>transport</var>] <var>host</var> <var>prognum</var> <var>versnum</var></td> </tr>
</table><table> <tr> <td><code>rpcinfo</code></td> <td>[<code>-n</code> <var>portnum</var>] <code>-u</code> <var>host</var> <var>prognum</var> [<var>versnum</var>]</td> </tr>
</table><table> <tr> <td><code>rpcinfo</code></td> <td>[<code>-n</code> <var>portnum</var>] [<code>-t</code>] <var>host</var> <var>prognum</var> [<var>versnum</var>]</td> </tr>
</table><table> <tr> <td><code>rpcinfo</code></td> <td><code>-a</code> <var>serv_address</var> <code>-T</code> <var>transport</var> <var>prognum</var> [<var>versnum</var>]</td> </tr>
</table><table> <tr> <td><code>rpcinfo</code></td> <td><code>-b</code> [<code>-T</code> <var>transport</var>] <var>prognum</var> <var>versnum</var></td> </tr>
</table><table> <tr> <td><code>rpcinfo</code></td> <td><code>-d</code> [<code>-T</code> <var>transport</var>] <var>prognum</var> <var>versnum</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>rpcinfo</code> makes an RPC call to an RPC server and reports what it finds.</p>
<p>In the first synopsis, <code>rpcinfo</code> lists all the registered RPC services with <code>rpcbind</code> on <var>host</var>. If <var>host</var> is not specified, the local host is the default. If <code>-s</code> is used, the information is displayed in a concise format.</p>
<p>In the second synopsis, <code>rpcinfo</code> lists all the RPC services registered with <code>rpcbind</code>, version 2. Also note that the format of the information is different in the first and the second synopsis. This is because the second synopsis is an older protocol used to collect the information displayed (version 2 of the <code>rpcbind</code> protocol).</p>
<p>The third synopsis makes an RPC call to procedure 0 of <var>prognum</var> and <var>versnum</var> on the specified <var>host</var> and reports whether a response was received. <var>transport</var> is the transport which has to be used for contacting the given service. The remote address of the service is obtained by making a call to the remote <code>rpcbind</code>.</p>
<p>The <var>prognum</var> argument is a number that represents an RPC program number. If a <var>versnum</var> is specified, <code>rpcinfo</code> attempts to call that version of the specified <var>prognum</var>. Otherwise, <code>rpcinfo</code> attempts to find all the registered version numbers for the specified <var>prognum</var> by calling version 0, which is presumed not to exist; if it does exist, <code>rpcinfo</code> attempts to obtain this information by calling an extremely high version number instead, and attempts to call each registered version. Note: the version number is required for <code>-b</code> and <code>-d</code> options.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-T</code> <var>transport</var></dt> 
<dd>Specify the transport on which the service is required. If this option is not specified, <code>rpcinfo</code> uses the transport specified in the <code>NETPATH</code> environment variable, or if that is unset or null, the transport in the <a href="/docs/linux/man/5-netconfig/">netconfig</a>(5) database is used. This is a generic option, and can be used in conjunction with other options as shown in the SYNOPSIS.</dd> 
<dt><code>-a</code> <var>serv_address</var></dt> 
<dd>Use <var>serv_address</var> as the (universal) address for the service on <var>transport</var> to ping procedure 0 of the specified <var>prognum</var> and report whether a response was received. The <code>-T</code> option is required with the <code>-a</code> option. <p>If <var>versnum</var> is not specified, <code>rpcinfo</code> tries to ping all available version numbers for that program number. This option avoids calls to remote <code>rpcbind</code> to find the address of the service. The <var>serv_address</var> is specified in universal address format of the given transport.</p> </dd> 
<dt><code>-b</code></dt> 
<dd>Make an RPC broadcast to procedure 0 of the specified <var>prognum</var> and <var>versnum</var> and report all hosts that respond. If <var>transport</var> is specified, it broadcasts its request only on the specified transport. If broadcasting is not supported by any transport, an error message is printed. Use of broadcasting should be limited because of the potential for adverse effect on other systems.</dd> 
<dt><code>-d</code></dt> 
<dd>Delete registration for the RPC service of the specified <var>prognum</var> and <var>versnum</var>. If <var>transport</var> is specified, unregister the service on only that transport, otherwise unregister the service on all the transports on which it was registered. Only the owner of a service can delete a registration, except the super-user who can delete any service.</dd> 
<dt><code>-l</code></dt> 
<dd>Display a list of entries with a given <var>prognum</var> and <var>versnum</var> on the specified <var>host</var>. Entries are returned for all transports in the same protocol family as that used to contact the remote <code>rpcbind</code>.</dd> 
<dt><code>-m</code></dt> 
<dd>Display a table of statistics of <code>rpcbind</code> operations on the given <var>host</var>. The table shows statistics for each version of <code>rpcbind</code> (versions 2, 3 and 4), giving the number of times each procedure was requested and successfully serviced, the number and type of remote call requests that were made, and information about RPC address lookups that were handled. This is useful for monitoring RPC activities on <var>host</var>.</dd> 
<dt><code>-n</code> <var>portnum</var></dt> 
<dd>Use <var>portnum</var> as the port number for the <code>-t</code> and <code>-u</code> options instead of the port number given by <code>rpcbind</code>. Use of this option avoids a call to the remote <code>rpcbind</code> to find out the address of the service. This option is made obsolete by the <code>-a</code> option.</dd> 
<dt><code>-p</code></dt> 
<dd>Probe <code>rpcbind</code> on <var>host</var> using version 2 of the <code>rpcbind</code> protocol, and display a list of all registered RPC programs. If <var>host</var> is not specified, it defaults to the local host. Note: Version 2 of the <code>rpcbind</code> protocol was previously known as the portmapper protocol.</dd> 
<dt><code>-s</code></dt> 
<dd>Display a concise list of all registered RPC programs on <var>host</var>. If <var>host</var> is not specified, it defaults to the local host.</dd> 
<dt><code>-t</code></dt> 
<dd>Make an RPC call to procedure 0 of <var>prognum</var> on the specified <var>host</var> using TCP, and report whether a response was received. This option is made obsolete by the <code>-T</code> option as shown in the third synopsis.</dd> 
<dt><code>-u</code></dt> 
<dd>Make an RPC call to procedure 0 of <var>prognum</var> on the specified <var>host</var> using UDP, and report whether a response was received. This option is made obsolete by the <code>-T</code> option as shown in the third synopsis.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To show all of the RPC services registered on the local machine use:</p> <pre>	example% rpcinfo</pre> <p>To show all of the RPC services registered with <code>rpcbind</code> on the machine named <code>klaxon</code> use:</p> <pre>	example% rpcinfo klaxon</pre> <p>The information displayed by the above commands can be quite lengthy. Use the <code>-s</code> option to display a more concise list:</p> <pre>	example$ rpcinfo -s klaxon</pre> <table> <tr> <td>program</td> <td>version</td> <td>netid</td> <td>service</td> <td>owner</td> </tr> <tr> <td>100000</td> <td>2,3,4</td> <td>local,tcp,udp,tcp6,udp6</td> <td>rpcbind</td> <td>super-user</td> </tr> <tr> <td>100008</td> <td>1</td> <td>udp,tcp,udp6,tcp6</td> <td>walld</td> <td>super-user</td> </tr> <tr> <td>100002</td> <td>2,1</td> <td>udp,udp6</td> <td>rusersd</td> <td>super-user</td> </tr> <tr> <td>100001</td> <td>2,3,4</td> <td>udp,udp6</td> <td>rstatd</td> <td>super-user</td> </tr> <tr> <td>100012</td> <td>1</td> <td>udp,tcp</td> <td>sprayd</td> <td>super-user</td> </tr> <tr> <td>100007</td> <td>3</td> <td>udp,tcp</td> <td>ypbind</td> <td>super-user</td> </tr>
</table>
<p>To show whether the RPC service with program number <var>prognum</var> and version <var>versnum</var> is registered on the machine named <code>klaxon</code> for the transport TCP use:</p> <pre>	example% rpcinfo -T tcp klaxon prognum versnum</pre> <p>To show all RPC services registered with version 2 of the <code>rpcbind</code> protocol on the local machine use:</p> <pre>	example% rpcinfo -p</pre> <p>To delete the registration for version 1 of the <code>walld</code> (program number 100008 ) service for all transports use:</p> <pre>	example# rpcinfo -d 100008 1</pre> <p>or</p> <pre>	example# rpcinfo -d walld 1</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rpc/">rpc</a>(3), <a href="/docs/linux/man/5-netconfig/">netconfig</a>(5), <a href="/docs/linux/man/5-rpc/">rpc</a>(5), <a href="/docs/linux/man/8-rpcbind/">rpcbind</a>(8)</p>
