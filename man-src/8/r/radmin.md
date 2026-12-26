---
title: "radmin(8)"
name: "radmin"
section: "8"
letter: "r"
url: "/docs/linux/man/8-radmin/"
description: "radmin – FreeRADIUS Administration tool"
---

<p>radmin – FreeRADIUS Administration tool</p> <h2>SYNOPSIS</h2>
<pre><code>radmin [-d config_directory] [-D dictionary_directory] [-e command] [-E] [-f socket_file] [-h] [-i input_file] [-n name] [-q]</code></pre><h2>DESCRIPTION</h2>
<p>FreeRADIUS Server administration tool that connects to the control socket of a running server, and gives a command-line interface to it.</p>
<p>At this time, only a few commands are supported. Please type &quot;help&quot; at the command prompt for detailed information about the supported commands.</p> <h2>WARNING</h2>
<p>The security protections offered by this command are limited to the permissions on the Unix domain socket, and the server configuration. If someone can connect to the Unix domain socket, they have a substantial amount of control over the server.</p> <h2>OPTIONS</h2>
<p>The following command-line options are accepted by the program.</p>
<dl> 
<dt>-d <i>config directory</i></dt> 
<dd>Defaults to <i>/etc/freeradius/3.0</i>. <b>radmin</b> looks here for the server configuration files to find the &quot;listen&quot; section that defines the control socket filename.</dd> 
<dt>-D <i>dictionary directory</i></dt> 
<dd>Set main dictionary directory. Defaults to <i>/usr/share/freeradius</i>.</dd> 
<dt>-e <i>command</i></dt> 
<dd>Run <i>command</i> and exit.</dd> 
<dt>-E</dt> 
<dd>Echo commands as they are being executed.</dd> 
<dt>-f <i>socket_file</i></dt> 
<dd>Specify the socket filename directly. The radiusd.conf file is not read.</dd> 
<dt>-h</dt> 
<dd>Print usage help information.</dd> 
<dt>-i <i>input_file</i></dt> 
<dd>Reads input from the specified file. If not specified, stdin is used. This also sets &quot;-q&quot;.</dd> 
<dt>-n <i>mname</i></dt> 
<dd>Read <i>raddb/name.conf</i> instead of <i>raddb/radiusd.conf</i>.</dd> 
<dt>-q</dt> 
<dd>Quiet mode.</dd>
</dl> <h2>COMMANDS</h2>
<p>The commands implemented by the command-line interface are almost completely controlled by the server. There are a few commands interpreted locally by radmin:</p>
<dl> 
<dt>reconnect</dt> 
<dd>Reconnect to the server.</dd> 
<dt>quit</dt> 
<dd>Exit from radmin.</dd> 
<dt>exit</dt> 
<dd>Exit from radmin.</dd>
</dl>
<p>The other commands are implemented by the server. Type &quot;help&quot; at the prompt for more information.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>debug file /var/log/radius/bob.log</dt> 
<dd>Set debug logs to /var/log/radius/bob.log. There is very little checking of this filename. Rogue administrators may be able use this command to over-write almost any file on the system. If those administrators have write access to &quot;radius.conf&quot;, they can do the same thing without radmin, too.</dd> 
<dt>debug condition '(User-Name == &quot;bob&quot;)'</dt> 
<dd>Enable debugging output for all requests that match the condition. Any &quot;unlang&quot; condition is valid here. The condition is parsed as a string, so it must be enclosed in single or double quotes. Strings enclosed in double-quotes must have back-slashes and the quotation marks escaped inside of the string. <p>Only one debug condition can be active at a time.</p> </dd> 
<dt>debug condition '((User-Name == &quot;bob&quot;) || (Packet-Src-IP-Address == 192.0.2.22))'</dt> 
<dd>A more complex condition that enables debugging output for requests containing User-Name &quot;bob&quot;, or requests that originate from source IP address 192.0.2.22.</dd> 
<dt>debug condition</dt> 
<dd>Disable debug conditionals.</dd>
</dl> <h2>FULL LIST OF COMMANDS</h2>
<dl> 
<dt>add &lt;command&gt;</dt> 
<dd>do sub-command of add</dd> 
<dt>add client &lt;command&gt;</dt> 
<dd>Add client configuration commands</dd> 
<dt>add client file &lt;filename&gt;</dt> 
<dd>Add new client definition from &lt;filename&gt;</dd> 
<dt>debug &lt;command&gt;</dt> 
<dd>debugging commands</dd> 
<dt>debug condition [condition]</dt> 
<dd>Enable debugging for requests matching [condition]</dd> 
<dt>debug level &lt;number&gt;</dt> 
<dd>Set debug level to &lt;number&gt;. Higher is more debugging.</dd> 
<dt>debug file [filename]</dt> 
<dd>Send all debugging output to [filename]</dd> 
<dt>del &lt;command&gt;</dt> 
<dd>do sub-command of del</dd> 
<dt>del client &lt;command&gt;</dt> 
<dd>Delete client configuration commands</dd> 
<dt>del client ipaddr &lt;ipaddr&gt;</dt> 
<dd>Delete a dynamically created client</dd> 
<dt>hup [module]</dt> 
<dd>sends a HUP signal to the server, or optionally to one module</dd> 
<dt>inject &lt;command&gt;</dt> 
<dd>commands to inject packets into a running server</dd> 
<dt>inject to &lt;ipaddr&gt; &lt;port&gt;</dt> 
<dd>Inject packets to the destination IP and port.</dd> 
<dt>inject from &lt;ipaddr&gt;</dt> 
<dd>Inject packets as if they came from &lt;ipaddr&gt;</dd> 
<dt>inject file &lt;input-file&gt; &lt;output-file&gt;</dt> 
<dd>Inject packet from input-file&gt;, with results sent to &lt;output-file&gt;</dd> 
<dt>reconnect</dt> 
<dd>reconnect to a running server</dd> 
<dt>terminate</dt> 
<dd>terminates the server, and cause it to exit</dd> 
<dt>set &lt;command&gt;</dt> 
<dd>do sub-command of set</dd> 
<dt>set module &lt;command&gt;</dt> 
<dd>set module commands</dd> 
<dt>set module config &lt;module&gt; variable value</dt> 
<dd>set configuration for &lt;module&gt;</dd> 
<dt>set module status [alive|dead]</dt> 
<dd>set the module to be alive or dead (always return &quot;fail&quot;)</dd> 
<dt>set home_server &lt;command&gt;</dt> 
<dd>set home server commands</dd> 
<dt>set home_server state &lt;ipaddr&gt; &lt;port&gt; [alive|dead]</dt> 
<dd>set state for given home server</dd> 
<dt>show &lt;command&gt;</dt> 
<dd>do sub-command of show</dd> 
<dt>show client &lt;command&gt;</dt> 
<dd>do sub-command of client</dd> 
<dt>show client config &lt;ipaddr&gt; [udp|tcp]</dt> 
<dd>shows configuration for a given client.</dd> 
<dt>show client list</dt> 
<dd>shows list of global clients</dd> 
<dt>show debug &lt;command&gt;</dt> 
<dd>show debug properties</dd> 
<dt>show debug condition</dt> 
<dd>Shows current debugging condition.</dd> 
<dt>show debug level</dt> 
<dd>Shows current debugging level.</dd> 
<dt>show debug file</dt> 
<dd>Shows current debugging file.</dd> 
<dt>show home_server &lt;command&gt;</dt> 
<dd>do sub-command of home_server</dd> 
<dt>show home_server config &lt;ipaddr&gt; &lt;port&gt;</dt> 
<dd>show configuration for given home server</dd> 
<dt>show home_server list</dt> 
<dd>shows list of home servers</dd> 
<dt>show home_server state &lt;ipaddr&gt; &lt;port&gt;</dt> 
<dd>shows state of given home server</dd> 
<dt>show module &lt;command&gt;</dt> 
<dd>do sub-command of module</dd> 
<dt>show module config &lt;module&gt;</dt> 
<dd>show configuration for given module</dd> 
<dt>show module flags &lt;module&gt;</dt> 
<dd>show other module properties</dd> 
<dt>show module list</dt> 
<dd>shows list of loaded modules</dd> 
<dt>show module methods &lt;module&gt;</dt> 
<dd>show sections where &lt;module&gt; may be used</dd> 
<dt>show uptime</dt> 
<dd>shows time at which server started</dd> 
<dt>show version</dt> 
<dd>Prints version of the running server</dd> 
<dt>show xml &lt;reference&gt;</dt> 
<dd>Prints out configuration as XML</dd> 
<dt>stats &lt;command&gt;</dt> 
<dd>do sub-command of stats</dd> 
<dt>stats client [auth/acct] &lt;ipaddr&gt;</dt> 
<dd>show statistics for given client, or for all clients (auth or acct)</dd> 
<dt>stats home_server [&lt;ipaddr&gt;|auth|acct] &lt;port&gt;</dt> 
<dd>show statistics for given home server (ipaddr and port), or for all home servers (auth or acct)</dd> 
<dt>stats detail &lt;filename&gt;</dt> 
<dd>show statistics for the given detail file</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-unlang/">unlang</a>(5), <a href="/docs/linux/man/5-radiusd-conf/">radiusd.conf</a>(5), raddb/sites-available/control-socket</p> <h2>AUTHOR</h2>
<p>Alan DeKok &lt;aland@freeradius.org&gt;</p>
