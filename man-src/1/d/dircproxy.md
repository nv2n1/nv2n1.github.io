---
title: "dircproxy(1)"
name: "dircproxy"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dircproxy/"
description: "dircproxy – Detachable Internal Relay Chat Proxy Server"
---

<p><b>dircproxy</b> - Detachable Internal Relay Chat Proxy Server</p>
 <h2>SYNOPSIS</h2>
<pre><code>dircproxy [-hvDI] [-f config_file] [-P listen_port] [-p pid_file]</code></pre><h2>DESCRIPTION</h2>
<p><b>dircproxy</b> is an IRC proxy server designed for people who use IRC from lots of different workstations or clients, but wish to remain connected and see what they missed while they were away.</p>
<p>You connect to IRC through <b>dircproxy</b>, and it keeps you connected to the server, even after you detach your client from it. While you're detached, it logs channel and private messages as well as important events, and when you re-attach it'll let you know what you missed.</p>
<p>This can be used to give you roughly the same functionality as using ircII and <b>screen</b>(8) together, except you can use whatever IRC client you like, including X ones!</p>
<p>Authentication is provided by a password, and optional hostname checking. This links it to a <i>connection class</i> specified in the configuration file. Only one user may use a connection class at one time, when that user detaches, the connection to the server is kept open. When someone (usually the user) subsequently connects to <b>dircproxy</b> and provides the same password, they are reconnected to the connection to the server, instead of having a new connection created for them.</p>
<p>Multiple connection classes can be defined, allowing multiple people to use the same proxy.</p>
<p><b>dircproxy</b> can use either a <i>.dircproxyrc</i> file in the user's home directory, or a system-wide <i>dircproxyrc</i> file. It will load the first it finds (home directory first, then system-wide). If no configuration file is specified, it will not start.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f <i>config_file</i></b></dt> 
<dd>Specifies the configuration file to be used, overriding the default search list.</dd> 
<dt><b>-h</b></dt> 
<dd>Displays a brief help message detailing the command-line arguments, then exits.</dd> 
<dt><b>-v</b></dt> 
<dd>Displays the <b>dircproxy</b> version number, then exits.</dd> 
<dt><b>-D</b></dt> 
<dd>Run in the foreground and do not fork into the background.</dd> 
<dt><b>-I</b></dt> 
<dd>Use to indicate <b>dircproxy</b> is being run from the <b><a href="/docs/linux/man/8-inetd/">inetd</a></b>(8) daemon. This implies <b>-D</b>. For more information on running <b>dircproxy</b> under <b><a href="/docs/linux/man/8-inetd/">inetd</a></b>(8), see the <i>README.inetd</i> file.</dd> 
<dt><b>-P <i>listen_port</i></b></dt> 
<dd>Specifies an alternate port to use, overriding the default and any value specified in the configuration file.</dd> 
<dt><b>-p <i>pid_file</i></b></dt> 
<dd>Specifies a file to write the process id to, overriding the default and any value specified in the configuration file.  </dd>
</dl> <h2>CONFIGURATION</h2>
<p>The configuration file has the following format:</p>
<p>Empty lines and lines starting with '#' are comments.</p>
<p>Connection classes start with 'connection {' and end with '}'. They obtain default values from all the entries above them in the configuration file, and may contain values of their own.</p>
<p>Otherwise a line is of the format 'keywords arguments'. If the argument contains spaces it should be contained in double quotes ('&quot;with spaces&quot;'). The possible keywords and their meanings are as follows (note that the configuration file is not case-sensitive):</p>

<p><b>LOCAL OPTIONS</b></p>
<p>These options may not be placed inside a connection class as they affect the operation of the entire <b>dircproxy</b> server.</p>

<dl> 
<dt><b>listen_port</b></dt> 
<dd>What port should <b>dircproxy</b> listen for connections from IRC clients on? <p>This can be a numeric port number, or a service name from /etc/services</p>  </dd> 
<dt><b>pid_file</b></dt> 
<dd>File to write the <b>dircproxy</b> process id to on startup. If you start this with a &quot;~/&quot; then it refers to a file in a directory under your home directory. <p> <br/> none = Don't write pid file</p>  </dd> 
<dt><b>client_timeout</b></dt> 
<dd>Maxmimum amount of time (in seconds) a client can take to connect to <b>dircproxy</b> and provide their password and nickname etc.  </dd> 
<dt><b>connect_timeout</b></dt> 
<dd>Maximum amount of time (in seconds) a client has to provide a server to connect to after they've logged in. This only applies if '<b>server_autoconnect</b>' is 'no' for that class.  </dd> 
<dt><b>dns_timeout</b></dt> 
<dd>Maximum amount of time (in seconds) to wait for a reply from a DNS server. If the time exceeds this then the lookup is cancelled.  </dd>
</dl>
<p><b>GLOBAL OPTIONS</b></p>
<p>These options may be placed in a connection class, or outside of one. If they are outside then they only affect those connection classes defined afterwards.</p>

<dl> 
<dt><b>server_port</b></dt> 
<dd>What port do we connect to IRC servers on if the server string doesn't explicitly set one <p>This can be a numeric port number, or a service name from /etc/services</p>  </dd> 
<dt><b>server_retry</b></dt> 
<dd>How many seconds after disconnection or last connection attempt do we wait before retrying again?  </dd> 
<dt><b>server_maxattempts</b></dt> 
<dd>If we are disconnected from the server, how many times should we iterate the server list before giving up and declaring the proxied connection dead? <p>0 = iterate forever</p>  </dd> 
<dt><b>server_maxinitattempts</b></dt> 
<dd>On first connection, how many times should we iterate the server list before giving up and declaring the proxied connection dead? <p> <br/> 0 = iterate forever. This isn't recommended.</p>  </dd> 
<dt><b>server_keepalive</b></dt> 
<dd>This checks whether the <b>dircproxy</b> to server connection is alive at the TCP level. If no data is sent in either direction for a period of time, a TCP keepalive probe is sent. <p> <br/> yes = send keepalive probes <br/> no = don't send keepalive probes</p>  </dd> 
<dt><b>server_pingtimeout</b></dt> 
<dd>For some people, <b>dircproxy</b> doesn't notice that the connection to the server has been dropped because the socket remains open. For example, those behind a NAT'd firewall. <b>dircproxy</b> can ping the server and make sure it gets replies back. If the time since the last reply was received exceeds the number of seconds below the server is assumed to be &quot;stoned&quot; and <b>dircproxy</b> leaves it. If you have a high latency connection to the server, it can wrongly assume the server is stoned because the PINGs don't arrive in time. Either raise the value, or use the '<b>server_keepalive</b>' option instead.  <p> <br/> 0 = don't send PINGs</p>  </dd> 
<dt><b>server_throttle</b></dt> 
<dd>To prevent you from being flooded off the IRC network, <b>dircproxy</b> can throttle the connection to the server to prevent too much being sent within a certain time period. <p>For this you specify a number of bytes, then optionally a time period in seconds seperated by a colon. If the time period is ommitted then per second is assmued.</p> <p> <br/> server_throttle 10 # 10 bytes per second <br/> server_throttle 10:2 # 10 bytes per 2 seconds (5 per second)</p> <p> <br/> 0 = do not throttle the connection</p>  </dd> 
<dt><b>server_autoconnect</b></dt> 
<dd>Should <b>dircproxy</b> automatically connect to the first server in the list when you connect. If you set this to 'no', then '<b>allow_jump</b>' is automatically set to 'yes'. If '<b>allow_jump_new</b>' is also 'yes', then you can create connection classes with no '<b>server</b>' lines. <p> <br/> yes = Automatically connect to the first server <br/> no = Wait for a /DIRCPROXY JUMP from the client</p>  </dd> 
<dt><b>channel_rejoin</b></dt> 
<dd>If we are kicked off a channel, how many seconds do we wait before attempting to rejoin. <p> <br/> -1 = Don't rejoin <br/> 0 = Immediately</p>  </dd> 
<dt><b>channel_leave_on_detach</b></dt> 
<dd>Should <b>dircproxy</b> automatically make you leave all the channels you were on when you detach? <p> <br/> yes = Leave them <br/> no = Remain on them</p>  </dd> 
<dt><b>channel_rejoin_on_attach</b></dt> 
<dd>If '<b>channel_leave_on_detach</b>' is '<b>yes</b>' then should <b>dircproxy</b> rejoin those channels when you attach again? <p> <br/> yes = Rejoin the channels <b>dircproxy</b> automatically left <br/> no = Leave permanently on detach</p>  </dd> 
<dt><b>idle_maxtime</b></dt> 
<dd>Set this to the maximum amount of time you want to appear idle for while on IRC, if you set this then <b>dircproxy</b> will reset your idle time if it reaches this limit (in seconds). <p> <br/> 0 = Don't reset idle time</p>  </dd> 
<dt><b>disconnect_existing_user</b></dt> 
<dd>If, when you connect to <b>dircproxy</b>, another client is already using your connection class (ie, if you forgot to close that one), then this option lets you automatically kill that one off. Make sure you turn any &quot;automatic reconnect to server&quot; options off before using this, otherwise you'll have a fight on your hands. <p> <br/> yes = Yes, disconnect <br/> no = No, don't let me on</p>  </dd> 
<dt><b>disconnect_on_detach</b></dt> 
<dd>When you detach from <b>dircproxy</b> it usually keeps you connected to the server until you connect again. If you don't want this, and you want it to close your server connection as well, then set this. <p> <br/> yes = Close session on disconnection <br/> no = Stay connected to server until reattachment</p>  </dd> 
<dt><b>initial_modes</b></dt> 
<dd>Which user modes should we automatically set when you first connect to a server. Just in case you forget to do it yourself with your irc client. <p>Set to &quot;&quot; to not set any modes.</p>  </dd> 
<dt><b>drop_modes</b></dt> 
<dd>Which user modes to drop automatically when you detach, handy to limit the impact that your client has while connected, or for extra security if you're an IRCop. <p>Set to &quot;&quot; to not drop any modes.</p>  </dd> 
<dt><b>refuse_modes</b></dt> 
<dd>Which user modes to refuse to accept from a server. If the server attempts to set one of these, then the connection to it will be dropped and the next server in the list will be tried. <p>A good setting for many people would be &quot;+r&quot;, as most servers use that to mean your connection is restricted. Don't set it to this if you're on DALnet however, DALnet uses +r to indicate you have registered with NickServ (gee, thanks guys!).</p> <p>Set to &quot;&quot; to not refuse any modes.</p>  </dd> 
<dt><b>local_address</b></dt> 
<dd>Local hostname to use when connecting to an IRC server. This provides the same functionality as the ircII -H parameter. <p> <br/> none = Do not bind any specific hostname</p>  </dd> 
<dt><b>away_message</b></dt> 
<dd>If you don't explicitly set an /AWAY message before you detach, <b>dircproxy</b> can for you, so people don't think you are really at your keyboard when you're not. <p> <br/> none = Do not set an away message for you</p>  </dd> 
<dt><b>quit_message</b></dt> 
<dd>If you don't explicitly give a message when you /DIRCPROXY QUIT, this will be used instead. Also used for when you've sent <b>dircproxy</b> not to remain attached to the server on detachment. <p> <br/> none = Use <b>dircproxy</b> version number as QUIT message</p>  </dd> 
<dt><b>attach_message</b></dt> 
<dd><b>dircproxy</b> can send an announcement onto every channel you are on when you reattach to it, just to let everyone know you are back. If you start this with &quot;/ME &quot; then it will be sent as an ACTION CTCP message (just like the ircII /me command). <p> <br/> none = Do not announce attachment</p>  </dd> 
<dt><b>detach_message</b></dt> 
<dd><b>dircproxy</b> can send an announcement onto every channel you are on when you detach from it, just to let everyone know you are gone. If you start this with &quot;/ME &quot; then it will be sent as an ACTION CTCP message (just like the ircII /me command). <p> <br/> none = Do not announce detachment</p>  </dd> 
<dt><b>detach_nickname</b></dt> 
<dd>Nickname to change to automatically after you detach, to indicate you are away for example. If this contains a '*' character, then that character is replaced with whataver your nickname was before you detached (ie &quot;*_away&quot; adds &quot;_away&quot; to the end of your nickname); <p> <br/> none = Leave nickname as it is</p>  </dd> 
<dt><b>nick_keep</b></dt> 
<dd>Whether <b>dircproxy</b> should attempt to keep the nickname you last set using your client. If this is 'yes' and your nickname is lost while your client is disconnected, then it will keep on trying to get it back until a client connects again. <p> <br/> yes = try to keep my nickname while I'm disconnected <br/> no = if it changes, leave it</p>  </dd> 
<dt><b>ctcp_replies</b></dt> 
<dd>Whether <b>dircproxy</b> should reply to the standard set of CTCP messages while the client is detached. <p> <br/> yes = reply to ctcp messages while client is detached <br/> no = nothing but silence</p>  </dd> 
<dt><b>chan_log_enabled</b></dt> 
<dd>Whether logging of channel text to files should take place. If this is 'yes', then you'll be able to recall channel text when you rejoin and see what you missed. <p> <br/> yes = Channel text is logged to files <br/> no = Channel text is NOT logged to files</p>  </dd> 
<dt><b>chan_log_always</b></dt> 
<dd>Channel text will always be logged while you are offline, so when you come back you can see what you missed. You can also, if you wish, log channel text while online, so if you're only away a short time you can get an idea of any context etc. <p>This only applies if '<b>chan_log_enabled</b>' is 'yes'.</p> <p> <br/> yes = Log channel text while offline and online <br/> no = Log channel text only while offline</p>  </dd> 
<dt><b>chan_log_maxsize</b></dt> 
<dd>To preserve your harddisk space, you can limit the size of a channel log file. Once the log file reaches this number of lines, every line added will result in a line removed from the top. If you know you are never going to want all that logged information, this might be a good setting for you. <p>This only applies if '<b>chan_log_enabled</b>' is 'yes'.</p> <p> <br/> 0 = No limit to log files</p>  </dd> 
<dt><b>chan_log_recall</b></dt> 
<dd>Number of lines from each channel log file to automatically recall to your IRC client when you attach. If this is low, you may not get much useful information, if this is high, it may take a long time for all the information to arrive. <p>This only applies if '<b>chan_log_enabled</b>' is 'yes'.</p> <p> <br/> -1 = Recall the whole log (not recommended if chan_log_always is yes) <br/> 0 = Don't automatically recall anything</p>  </dd> 
<dt><b>chan_log_timestamp</b></dt> 
<dd>Channel text can have a timestamp added to the front to let you know exactly when a message was logged. These timestamps are displayed when you recall the log files, or when automatially dumped. <p>This applies to ordinary channel logs if '<b>chan_log_enabled</b>' is 'yes' and also to the permanent copy if '<b>chan_log_copydir</b>' is set to something other than 'none'.</p> <p> <br/> yes = Include timestamp <br/> no = Do not include timestamp</p>  </dd> 
<dt><b>chan_log_relativetime</b></dt> 
<dd>If '<b>chan_log_timestamp</b>' is 'yes' then you also have the option of using intelligent relative timestamps. If you do, the timestamp shown when log file information is recalled depends on how old that line is, making sure it displays enough information (including date if necessary). Otherwise <b>dircproxy</b> will just tell you the time in HH:MM format which may not be as useful. <p>This does mean that the time itself won't be displayed in the log files themselves, a timestamp is in place instead. This may cause problems if you're doing things with the log files yourself.</p> <p> <br/> yes = Do fancy relative timestamping <br/> no = Do normal timestamping</p>  </dd> 
<dt><b>chan_log_copydir</b></dt> 
<dd>As well as <b>dircproxy</b>'s own log files, it can also keep a permanent copy somewhere for your use. <b>dircproxy</b> will append all channel text seen to this file, but will not use it itself. <p>If you do define it, it'll add to each log as you use it. If you start with &quot;~/&quot; then it will use a directory under your home directory.</p> <p>This is done regardless of the '<b>chan_log_enabled</b>' and '<b>chan_log_always</b>' options, although if those are off then you won't get that text recalled to your client, despite it being in this file. The timestamping options do apply however.</p> <p> <br/> none = Do not make a permanent copy</p>  </dd> 
<dt><b>chan_log_program</b></dt> 
<dd>Program to pipe channel text into. If given, <b>dircproxy</b> will run this program for each log file entry giving the full source information as the first argument, the destination as the second and the text as a single line on standard input. <p>The program can be anywhere in your $PATH, or you can start it with &quot;~/&quot; if its in a directory under your home directory.</p> <p>This is done regardless of the '<b>chan_log_enabled</b>' and '<b>chan_log_always</b>' options.</p> <p> <br/> none = Do not pipe log messages to a program</p>  </dd> 
<dt><b>other_log_enabled</b></dt> 
<dd>Whether logging of server and private messages to files should take place. If this is 'yes', then you'll be able to recall server and private messages when you rejoined and see what you missed. <p> <br/> yes = Server/private messages are logged to files <br/> no = Server/private messages are NOT logged to files</p>  </dd> 
<dt><b>other_log_always</b></dt> 
<dd>Server and private messages will always be logged while you are offline, so when you come back you can see what you missed. You can also, if you wish, log these messages while online, so if you're only away a short time you can get an idea of any context etc. <p>This only applies if '<b>other_log_enabled</b>' is 'yes'.</p> <p> <br/> yes = Log server/private messages while offline and online <br/> no = Log server/private messages only while offline</p>  </dd> 
<dt><b>other_log_maxsize</b></dt> 
<dd>To preserve your harddisk space, you can limit the size of the server/private message log file. Once the log file reaches this number of lines, every line added will result in a line removed from the top. If you know you are never going to want all that logged information, this might be a good setting for you. <p>This only applies if '<b>other_log_enabled</b>' is 'yes'.</p> <p> <br/> 0 = No limit to log file</p>  </dd> 
<dt><b>other_log_recall</b></dt> 
<dd>Number of lines from the server/private message log file to automatically recall to your IRC client when you attach. If this is low, you may not get much useful information, if this is high, it may take a long time for all the information to arrive. <p>This only applies if '<b>other_log_enabled</b>' is 'yes'.</p> <p> <br/> -1 = Recall the whole log (not recommended if other_log_always is yes) <br/> 0 = Don't automatically recall anything</p>  </dd> 
<dt><b>other_log_timestamp</b></dt> 
<dd>Server and private messages can have a timestamp added to the front to let you know exactly when a message was logged. These timestamps are displayed when you recall the log files, or when automatially dumped. <p>This applies to the server/private message log if '<b>other_log_enabled</b>' is 'yes' and also the permanet copy if '<b>other_log_copydir</b>' is set to something other than 'none'.</p> <p> <br/> yes = Include timestamp <br/> no = Do not include timestamp</p>  </dd> 
<dt><b>other_log_relativetime</b></dt> 
<dd>If '<b>other_log_timestamp</b>' is 'yes' then you also have the option of using intelligent relative timestamps. If you do, the timestamp shown when log file information is recalled depends on how old that line is, making sure it displays enough information (including date if necessary). Otherwise <b>dircproxy</b> will just tell you the time in HH:MM format which may not be as useful. <p>This does mean that the time itself won't be displayed in the log files themselves, a timestamp is in place instead. This may cause problems if you're doing things with the log files yourself.</p> <p> <br/> yes = Do fancy relative timestamping <br/> no = Do normal timestamping</p>  </dd> 
<dt><b>other_log_copydir</b></dt> 
<dd>As well as <b>dircproxy</b>'s own log file, it can keep a permanent copy somewhere for your use. <b>dircproxy</b> will append all server and private messages seen to this file, but will not use it itself. <p>If you do define it, it'll add to the log as it uses it. If you start with &quot;~/&quot; then it will use a directory under your home directory.</p> <p>This is done regardless of the '<b>other_log_enabled</b>' and '<b>other_log_always</b>' options, although if those are off then won't get that text recalled to your client, despite it being in this file. The timestamping options do apply however.</p> <p> <br/> none = Do not make a permanent copy</p>  </dd> 
<dt><b>other_log_program</b></dt> 
<dd>Program to pipe server and private messages into. If given, <b>dircproxy</b> will run this program for each log file entry giving the full source information as the first argument, the destination as the second and the text as a single line on standard input. <p>The program can be anywhere in your $PATH, or you can start it with &quot;~/&quot; if its in a directory under your home directory.</p> <p>This is done regardless of the '<b>other_log_enabled</b>' and '<b>other_log_always</b>' options.</p> <p> <br/> none = Do not pipe log messages to a program</p>  </dd> 
<dt><b>log_timeoffset</b></dt> 
<dd>Difference in minutes from your IRC client to the <b>dircproxy</b> machine. So if you're in GMT, but your <b>dircproxy</b> machine is in PST (which is 8 hours behind), then this would be -(8 * 60) = -480. Used for log file timestamps. <p> <br/> 0 = Don't adjust log timestamps.</p>  </dd> 
<dt><b>log_events</b></dt> 
<dd>Events you want <b>dircproxy</b> to log for you. This is a comma seperated list of event names, prefixed with '+' to add the event to the list or '-' to remove an event. You can also specify 'all' to log all events (the default) or 'none' to not log anything. <p>Example, to just log text and action's:</p> <p> <br/> log_events &quot;none,+text,+action&quot;</p> <p>Example, to log everything but server messages:</p> <p> <br/> log_events &quot;all,-server&quot; <br/> # you don't need to specify 'all' <br/> log_events -server</p> <p>The possible events are:</p> <p><b>text</b> <br/> Channel text and private messages</p> <p><b>action</b> <br/> CTCP ACTION events (/me) sent to you or channels</p> <p><b>ctcp</b> <br/> Whether to record whether a CTCP was sent to you</p> <p><b>join</b> <br/> People (including you) joining channels</p> <p><b>part</b> <br/> People (including you) leaving channels</p> <p><b>kick</b> <br/> People (including you) being kicked from channels</p> <p><b>quit</b> <br/> People quit''ing from IRC</p> <p><b>nick</b> <br/> People (including you) changing nickname</p> <p><b>mode</b> <br/> Changes in channel modes or your own personal mode</p> <p><b>topic</b> <br/> Changes to the channel topic</p> <p><b>client</b> <br/> You detaching and attaching</p> <p><b>server</b> <br/> Connections and disconnections from servers</p> <p><b>error</b> <br/> Problems and errors <b>dircproxy</b> encounters (recommended!)</p>  </dd> 
<dt><b>dcc_proxy_incoming</b></dt> 
<dd>Whether <b>dircproxy</b> should proxy DCC chat and send requests sent <b>to</b> you by others on IRC. <p> <br/> yes = Proxy incoming requests. <br/> no = Do not proxy incoming requests.</p>  </dd> 
<dt><b>dcc_proxy_outgoing</b></dt> 
<dd>Whether <b>dircproxy</b> should proxy DCC chat and send requests sent <b>by</b> you to others on IRC. <p> <br/> yes = Proxy outgoing requests. <br/> no = Do not proxy outgoing requests.</p>  </dd> 
<dt><b>dcc_proxy_ports</b></dt> 
<dd>Ports that <b>dircproxy</b> can use to listen for DCC connections on. This is for when you're behind a firewall that only allows certain ports through, or when doing DCC-via-ssh. <p>It is a comma seperated list of port numbers or ranges of ports, for example '57100-57199,57400,57500,57600-57800'</p> <p> <br/> any = Use any port given to us by the kernel.</p>  </dd> 
<dt><b>dcc_proxy_timeout</b></dt> 
<dd>Maxmimum amount of time (in seconds) to allow for both sides of a DCC proxy to be connected.  </dd> 
<dt><b>dcc_proxy_sendreject</b></dt> 
<dd>Whether to send a physical REJECT message via CTCP back to the source of the request in event of failure. <p> <br/> yes = Send reject CTCP message back. <br/> no = Do not send any message back.</p>  </dd> 
<dt><b>dcc_send_fast</b></dt> 
<dd>Whether to ignore the &quot;acknowledgment&quot; packets from the client and just send the file to them as fast as possible. There should be no real danger in doing this. <p> <br/> yes = Send as fast as possible. <br/> no = Wait for each packet to be acknowledged.</p>  </dd> 
<dt><b>dcc_capture_directory</b></dt> 
<dd><b>dircproxy</b> can capture files sent via DCC and store them on the server. Especially useful while you are detached, whether it does it while attached or not depends on '<b>dcc_capture_always</b>'. This is the directory to store those captured files in. <p>If start with &quot;~/&quot; then it will use a directory under your home directory.</p> <p> <br/> none = Do not capture files.</p>  </dd> 
<dt><b>dcc_capture_always</b></dt> 
<dd>If we're capturing DCC send's, should we do it while the client is connected as well? If 'yes', then the client will never see the file, it'll be just stored on the server with a notice sent to the client telling them where. <p> <br/> yes = Capture even when a client is connected. <br/> no = Capture only when client detached.</p>  </dd> 
<dt><b>dcc_capture_withnick</b></dt> 
<dd>Whether to start the filename of the captured file with the nickname of the sender, so you know who it came from. <p> <br/> yes = Start with nickname. <br/> no = Do not alter the filename.</p>  </dd> 
<dt><b>dcc_capture_maxsize</b></dt> 
<dd>Maximum size (in kilobytes) that a captured file can be. If a captured file is larger than this, or becomes larger than this, then the capture will be aborted and the file removed from the disk. Prevents people from filling your disk up while you're detached with a massive file. <p> <br/> 0 = No limit to file size.</p>  </dd> 
<dt><b>dcc_tunnel_incoming</b></dt> 
<dd>Port of a local ssh tunnel leading to another <b>dircproxy</b> client that we should use for incoming DCC requests. This should not be set if '<b>dcc_tunnel_outgoing</b>' is set. <p>See the README.dcc-via-ssh file included with the <b>dircproxy</b> distribution for more information.</p> <p>This can be a numeric port number, or a service name from /etc/services</p> <p> <br/> none = There is no tunnel.</p>  </dd> 
<dt><b>dcc_tunnel_outgoing</b></dt> 
<dd>Port of a local ssh tunnel leading to another <b>dircproxy</b> client that we should use for outgoing DCC requests. This should not be set if '<b>dcc_tunnel_incoming</b>' is set. <p>See the README.dcc-via-ssh file included with the <b>dircproxy</b> distribution for more information.</p> <p>This can be a numeric port number, or a service name from /etc/services</p> <p> <br/> none = There is no tunnel.</p>  </dd> 
<dt><b>switch_user</b></dt> 
<dd>If you're running <b>dircproxy</b> as root, it can switch to a different &quot;effective user id&quot; to create the server connection. This means that your system ident daemon (and therefore IRC, if it queries it) will see your server connection as the user you put here, instead of root. <p>This is most useful if you are sysadmin running a <b>dircproxy</b> server for multiple people and want them to all appear as different usernames without using a hacked identd. Because <b>dircproxy</b> is still running as root, it will have those privileges for all operations, including the <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) for the '<b>local_address</b>' config option if you're using Secure Linux patches.</p> <p>This can only be used if your system supports <b><a href="/docs/linux/man/2-seteuid/">seteuid</a></b>(2) and if you are running <b>dircproxy</b> as the root user, and not just setuid. Attempting otherwise will generate a warning as <b>dircproxy</b> starts.</p> <p>This can be a numeric uid or a username from /etc/passwd.</p> <p> <br/> none = Do not do this.</p>  </dd> 
<dt><b>motd_logo</b></dt> 
<dd>If this is yes, then the <b>dircproxy</b> logo and version number will be included in the message of the day when you connect. Only the picky would turn this off, its pretty! <p> <br/> yes = Show me the pretty logo <br/> no = I don't like logos, I'm boring, I eat llamas.</p>  </dd> 
<dt><b>motd_file</b></dt> 
<dd>Custom message of the day file to send when users connect to <b>dircproxy</b>. The contents of this file will be sent after the logo and before the stats. If you start this with a &quot;~/&quot; then it refers to a file in a directory under your home directory. <p> <br/> none = No custom motd</p>  </dd> 
<dt><b>motd_stats</b></dt> 
<dd>Display information on what channels you were on, and log file sizes etc in the message of the day. This is handy, and lets you know how not only much information you missed, but how much will be sent to you. <p> <br/> yes = Show the stats <br/> no = They don't interest me, don't show them.</p>  </dd> 
<dt><b>allow_persist</b></dt> 
<dd>You can disable the /DIRCPROXY PERSIST command if you do not want people using your proxy to be able to do that. <p> <br/> yes = Command enabled <br/> no = Command disabled</p>  </dd> 
<dt><b>allow_jump</b></dt> 
<dd>You can disable the /DIRCPROXY JUMP command if you do not want people to do that. <p> <br/> yes = Command enabled <br/> no = Command disabled</p>  </dd> 
<dt><b>allow_jump_new</b></dt> 
<dd>If the /DIRCPROXY JUMP commmand is enabled, then you can disable it being used to jump to a server:port not in the list specified in the configuration file. <p> <br/> yes = Can jump to any server <br/> no = Only ones in the config file</p>  </dd> 
<dt><b>allow_host</b></dt> 
<dd>You can disable the /DIRCPROXY HOST command if you do not want people to do that. <p> <br/> yes = Command enabled <br/> no = Command disabled</p>  </dd> 
<dt><b>allow_die</b></dt> 
<dd>You can enable the /DIRCPROXY DIE command if you want people to be able to kill your proxy. This isn't recommended as a global option, instead only enable it for a specific connection class (ie yours). <p> <br/> yes = Command enabled <br/> no = Command disabled</p>  </dd> 
<dt><b>allow_users</b></dt> 
<dd>You can enable the /DIRCPROXY USERS command if you want people to be able to see who's using your proxy. This isn't recommended as a global option, instead only enable it for a specific connection class (ie yours). <p> <br/> yes = Command enabled <br/> no = Command disabled</p>  </dd> 
<dt><b>allow_kill</b></dt> 
<dd>You can enable the /DIRCPROXY KILL command if you want people to be able to disconnect anyone using your proxy (including you!). This isn't recommended as a global option, instead only enable it for a specific connection class (ie yours). <p> <br/> yes = Command enabled <br/> no = Command disabled</p>  </dd>
</dl>
<p>Additionally, the following keywords may go only inside a connection class definition. One '<b>password</b>' and at least one '<b>server</b>' (unless '<b>server_autoconnect</b>' is 'no' and '<b>allow_jump_new</b>' is 'yes') are mandatory.</p>

<dl> 
<dt><b>password</b></dt> 
<dd>Password required to use this connection class. This should be encrypted using your system's <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3) function. It must be the same as the password supplied by the IRC client on connection for this connection class to be used. <p>You can use the included <b>dircproxy-crypt</b>(1) utility to generate these passwords.</p>  </dd> 
<dt><b>server</b></dt> 
<dd>Server to connect to. Multiple servers can be given, in which case they are iterated when the connection to one is dropped. This has the following format: <p>[<b>hostname</b>[:[<b>port</b>][:<b>password</b>]]</p>  </dd> 
<dt><b>from</b></dt> 
<dd>The connection hostname must match this mask, multiple masks can be specified to allow more hosts to connect. The * and ? wildcards may be used.  </dd> 
<dt><b>join</b></dt> 
<dd>Channels to join when you first connect. Multiple channels can be given, either by seperating the names with a comma, or by specifying multiple from the channel name with a space. <p>Note: You <i>must</i> surround the list of channels with quotes to distinguish from comments.</p> <p>For clarification, this is the format of this line:</p> <p>join &quot;<b>channel</b>[ <b>key</b>][,<b>channel</b>[ <b>key</b>]]...&quot;</p>  </dd>
</dl> <h2>SIGNALS</h2>
<p><b>dircproxy</b> will reread its configuration file whenever it receives the hangup signal, <i>SIGHUP</i>.</p>
<p>Sending an interrupt signal, <i>SIGINT</i>, or a terminate signal, <i>SIGTERM</i>, will cause <b>dircproxy</b> to exit cleanly.</p>
 <h2>NOTES</h2>
<p>More information, including announcements of new releases, can be found at:</p>
<p><i>https://github.com/w8tvi/dircproxy</i></p>
 <h2>SEE ALSO</h2>
<p><b>dircproxy-crypt</b>(1) <b><a href="/docs/linux/man/8-inetd/">inetd</a></b>(8) <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3)</p>
 <h2>BUGS</h2>
<p>Please submit and review bug reports at:</p>
<p><i>https://github.com/w8tvi/dircproxy/issues</i></p>
 <h2>AUTHOR</h2>
<p>Written by Scott James Remnant &lt;scott@netsplit.com&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002 Scott James Remnant. All Rights Reserved. <b>dircproxy</b> is distributed under the <i>GNU General Public</i> <i>License</i>.</p>
