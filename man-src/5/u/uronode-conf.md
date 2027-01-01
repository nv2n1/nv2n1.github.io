---
title: "uronode.conf(5)"
name: "uronode-conf"
section: "5"
letter: "u"
url: "/docs/linux/man/5-uronode-conf/"
description: "uronode.conf – URONode configuration file."
---

<p>uronode.conf – URONode configuration file.</p> <h2>DESCRIPTION</h2>
<p><b>uronode.conf</b> file is read by URONode at program startup and is used to modify the behaviour of the node. The URONode node.conf is no compatible with the LinuxNode file, as it add new entries: FlexId Prompt and PassPromt.</p>
<p>The lines within <b>uronode.conf</b> must either be a comment line, which starts with a # in the first column, or one of the commands listed below. Commands and arguments are delimited by white space. Arguments can contain white space if they are enclosed in double quotes. Also C-style escapes (\n, \x0A, \012 etc.) are parsed within double quotes. Tabs may also be used for delimiting columns.</p>
<p>Available configuration commands are:</p>
<dl> 
<dt><b>Alias &lt;NAme&gt; “&lt;command&gt; [&lt;args...&gt;]”</b></dt> 
<dd>Sets up a command alias. The number of uppercase characters at the beginning of &lt;NAme&gt; specifies how much the user may abbreviate the command. The uppercase part should be long enough to separate the command from other commands starting with the same letters. If there are no uppercase letters in the beginning, the whole name is converted to upper case and user can not abbreviate the command. The command and arguments are subject to <b>parameter expansion</b> (see below).</dd> 
<dt><b>ConnTimeout &lt;timeout&gt;</b></dt> 
<dd>When user is connected to another system via this system and the connection is idle (no data flowing in either direction) for &lt;timeout&gt; seconds the connection is dropped and user disconnected from node. Default is 3600 seconds (1 hour).</dd> 
<dt><b>Email	&lt;your@node.ampr.org&gt;</b></dt> 
<dd>This is your amprnet or commercial email address that's displayed to users on interfaces you require having a password on to access your node, highly suggested on inet interfaces. You may leave off the &lt;&gt;'s. If you do not have an Email line in node.conf then your email address to users will display as (null) and will make you look sloppy :-)</dd> 
<dt><b>EscapeChar &lt;escape&gt;</b></dt> 
<dd>Specifies the escape character. &lt;escape&gt; should be the decimal representation of the ASCII code of the wanted escape character. Setting escape character to -1 disables the feature altogether. The default is 20 (ctrl-t). <p>Note that the escape mechanism breaks 8-bit transparency of URONode and you should either disable it or set the no-escape flag in node.perms for the forwarding stations if (compressed) forward is run trough URONode.</p> </dd> 
<dt><b>ExtCmd &lt;NAme&gt; &lt;flags&gt; &lt;uid&gt; &lt;exec&gt; &lt;args...&gt;</b></dt> 

</dl> <dl> 
<dt><b>NAme</b></dt> 
<dd>This is the name under which the command appears at nodes command list. The number of uppercase characters at the beginning of &lt;NAme&gt; specifies how much the user may abbreviate the command. The uppercase part should be long enough to separate the command from other commands starting with the same letters. If there are no uppercase letters in the beginning, the whole name is converted to upper case and user can not abbreviate the command.</dd> 
<dt><b>flags</b></dt> 
<dd>This is a sum of flags that control the way the external command is executed. Currently two flags are implemented:</dd>
</dl> <dl> 
<dt><b>1</b></dt> 
<dd>Run command through pipe. Without this flag node just fork()s and exec()s the specified command and then waits for it to terminate. The command must it self be aware about the underlying protocol. It must handle packetising and any end of line conversions. With this flag however node sets up a pipe between it self and the command and handles packetising and end of line conversions for it.</dd> 
<dt><b>2</b></dt> 
<dd>Reconnected to flag. If this flag is set, the user gets a reconnected to prompt after the external command is finished.</dd>
</dl> <dl> 
<dt><b>uid</b></dt> 
<dd>This is the userid that the following command should run under when executing.</dd> 
<dt><b>exec</b></dt> 
<dd>This is the executable that should be executed.</dd> 
<dt><b>args...</b></dt> 
<dd>These are the optional arguments that are passed to the executable. The arguments are subject to <small><b>parameter expansion</b></small> (see below).</dd>
</dl> <dl> 
<dt><b>HiddenPorts &lt;portname&gt; ...</b></dt> 
<dd>Marks &lt;portname&gt; as hidden. Hidden ports are not shown to users in Links, Mheard, Ports and Routes commands and can not be used to make AX.25 downlink connections unless user is specially permitted to do so (see node.perms(5)). Up to 32 hidden ports can be specified with this command.</dd> 
<dt><b>HostName &lt;hostname&gt;</b></dt> 
<dd>This is the visible hostname of the node. It will be shown at telnet login and in the node welcome message.</dd> 
<dt><b>IdleTimeout &lt;timeout&gt;</b></dt> 
<dd>After &lt;timeout&gt; seconds of inactivity while waiting for a command user is disconnected from node. Default is 900 seconds (15 mins).</dd> 
<dt><b>LocalNet &lt;network&gt;</b></dt> 
<dd>Defines a &quot;local&quot; network. Users telneting from hosts in this network are treated separately (see node.perms(5)). &lt;network&gt; is a KA9Q NOS style network address consisting of a dotted quad ip address of the network and a number of significant bits separated by a slash. Note that 127.0.0.0/8 (loopback net) is also considered &quot;local&quot; by default.</dd> 
<dt><b>LogLevel &lt;loglevel&gt;</b></dt> 
<dd>Specifies what node should log. The available levels are:</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>Don't log anything.</dd> 
<dt><b>1</b></dt> 
<dd>Log only critical errors.</dd> 
<dt><b>2</b></dt> 
<dd>Log errors and logins/logouts.</dd> 
<dt><b>3</b></dt> 
<dd>Log errors, logins/logouts and all gateway commands.</dd>
</dl>
<p>Default is to log only critical errors.</p> <dl> 
<dt><b>NodeId &lt;nodeid&gt;</b></dt> 
<dd>This is the node id that is shown in every message from node. Default is &quot;URONode&quot;.</dd> 
<dt><b>FlexID &lt;flexid&gt;</b></dt> 
<dd>This is typically your ax25 callsign-ssid that links to flexnet and/or to your user interface set by the sysop in ax25d.conf.</dd> 
<dt><b>RoseID &lt;rosecall@dnic,######&gt;</b></dt> 
<dd>This is your node's rosecall-ssid and your full dnic number typically consisting of your country code, area code, and phone extension. An example is: 3100,860906. The full string would be for this part of the conf file using my config: RoseID n1uro-8@3100860906 or if you do not use rose enter: RoseID none</dd> 
<dt><b>NrPort &lt;portname&gt;</b></dt> 
<dd>This is the name of the netrom port that is used when making outgoing netrom connects. Normally it should match the portname that is used in ax25d.conf to listen for incoming netrom calls. Default is the first netrom port.</dd> 
<dt><b>ReConnect on|off</b></dt> 
<dd>ReConnect flag. If this is on, users gatewaying to another host get reconnected to this node after the remote host closes connection. If it's off connection to the user will also be closed. User can override the default behaviour with a single `s' or `d' at the end of the gatewaying command (connect or telnet). Default is off.</dd> 
<dt><b>Prompt &lt;NodePrompt&gt;</b></dt> 
<dd>This is the prompt string of the node. It's delimited by double quotes. You can use also a &quot;\n&quot; character for a multi-lines prompt.</dd> 
<dt><b>PassPrompt &lt;PasswordPrompt&gt;</b></dt> 
<dd>This is the prompt string for sysop password request. It's delimited by double quotes. You can use also a &quot;\n&quot; character for a multi-lines prompt.</dd>
</dl> <h2>PARAMETER EXPANSION</h2>
<p>The arguments passed to the real command by the Alias and ExtCmd commands are subject to parameter expansion. If a word starts with a %, it is expanded. The following formats are expanded:</p>
<dl> 
<dt><b>%parameter</b></dt> 
<dd>This is substituted with the value of <b>parameter</b></dd> 
<dt><b>%{parameter}</b></dt> 
<dd>The same as above.</dd> 
<dt><b>%{parameter:default}</b></dt> 
<dd>If <b>parameter</b> is defined this is susbtituted with the value of it. If not, the default value is substituted. This currently applies only to positional parameters 0...9.</dd>
</dl>
<p>The following parameters are defined:</p>
<dl> 
<dt><b>0...9</b></dt> 
<dd>The positional parameters.</dd> 
<dt><b>U</b></dt> 
<dd>The username (callsign) of the remote station in upper case without the SSID.</dd> 
<dt><b>u</b></dt> 
<dd>The username (callsign) of the remote station in lower case without the SSID.</dd> 
<dt><b>S</b></dt> 
<dd>The username (callsign) of the remote station in upper case with the SSID.</dd> 
<dt><b>s</b></dt> 
<dd>The username (callsign) of the remote station in lower case with the SSID.</dd> 
<dt><b>P</b></dt> 
<dd>The nodename (callsign) of the remote station (NET/ROM), the portname the user is coming in via (AX.25) or the ip address of the remote host (TCP). In upper case without the SSID.</dd> 
<dt><b>p</b></dt> 
<dd>The nodename (callsign) of the remote station (NET/ROM), the portname the user is coming in via (AX.25) or the ip address of the remote host (TCP). In lower case without the SSID.</dd> 
<dt><b>R</b></dt> 
<dd>The nodename (callsign) of the remote station (NET/ROM), the portname the user is coming in via (AX.25) or the ip address of the remote host (TCP). In upper case with the SSID.</dd> 
<dt><b>r</b></dt> 
<dd>The nodename (callsign) of the remote station (NET/ROM), the portname the user is coming in via (AX.25) or the ip address of the remote host (TCP). In lower case with the SSID.</dd> 
<dt><b>t</b></dt> 
<dd>The type of the user connection (ax25, netrom, rose, inet, host) in lower case.</dd> 
<dt><b>T</b></dt> 
<dd>The type of the user connection (ax25, netrom, rose, inet, host) in upper case.</dd>
</dl>
<p>Anything else after a % is substituted with a %.</p> <h2>FILES</h2>
<p>/usr/local/etc/ax25/uronode.conf</p> <h2>SEE ALSO</h2>
<p><b>uronode</b>(8), <b>uronode.perms</b>(5), <b><a href="/docs/linux/man/5-axports/">axports</a></b>(5), <b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4).</p>
