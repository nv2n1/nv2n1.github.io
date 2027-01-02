---
title: "ModuleEchoLink.conf(5)"
name: "moduleecholink-conf"
section: "5"
letter: "m"
url: "/docs/linux/man/5-moduleecholink-conf/"
description: "ModuleEchoLink.conf – Configuration file for the SvxLink server EchoLink module"
---

<p>ModuleEchoLink.conf – Configuration file for the SvxLink server EchoLink module</p> <h2>DESCRIPTION</h2>
<p><b>svxlink</b> is a general purpose voice service system for ham radio use. This man-page describe the SvxLink server configuration for the EchoLink module.</p>
<p>The EchoLink module is used to connect to other EchoLink stations.</p> <h2>CONFIGURATION VARIABLES</h2>
<p>There are a couple of configuration variables that are common to all modules. The documentation for these can be found in the <b>svxlink.conf</b>(5) manual page.</p>
<p>Here is the description of all module specific configuration variables that the SvxLink EchoLink module understands.</p> <h3>ModuleEchoLink</h3>
<dl> 
<dt><b>ALLOW_IP</b></dt> 
<dd>Use this variable very carefully. Connections originating from the given subnet will not be checked against the EchoLink directory server. A typical use of this is if you want to connect to your own svxlink server and both the server and you are behind a IP masquerading firewall.</dd> 
<dt><b>DROP_ALL_INCOMING</b></dt> 
<dd>Silently drop all incoming connections. No message will be sent to the remote station notifying about the drop. The connection will just be ignored and there will be no notification in the application log.</dd> 
<dt><b>DROP_INCOMING</b></dt> 
<dd>Drop all incoming connections where the remote callsign match this regular expression. No message will be sent to the remote station notifying about the drop. The connection will just be ignored. For more information on the syntax, see the <b>REGULAR EXPRESSIONS</b> chapter below.</dd> 
<dt><b>REJECT_INCOMING</b></dt> 
<dd>Reject all incoming connections where the remote callsign match this regular expression. A message will be sent to the remote station indicating that the connection was rejected. The DROP_INCOMING directive will be evaluated before REJECT_INCOMING. For more information on the syntax, see the <b>REGULAR EXPRESSIONS</b> chapter below.</dd> 
<dt><b>ACCEPT_INCOMING</b></dt> 
<dd>Only accept incoming connections where the remote callsign match this regular expression. If the callsign doesn't match, a message will be sent to the remote station indicating that the connection was rejected. The DROP_INCOMING and REJECT_INCOMING directives will be evaluated before ACCEPT_INCOMING. For more information on the syntax, see the <b>REGULAR EXPRESSIONS</b> chapter below.</dd> 
<dt><b>REJECT_OUTGOING</b></dt> 
<dd>Reject all outgoing connections where the remote callsign match this regular expression. For more information on the syntax, see the <b>REGULAR EXPRESSIONS</b> chapter below.</dd> 
<dt><b>REJECT_CONF</b></dt> 
<dd>When this is set to 1, reject all incoming connections where the name of the remote station ends in the word CONF. A message will be sent to the remote station indicating that the connection was rejected. This blocks connects from stations that are in conference mode. When a station enters conference mode after connecting, and transmits towards us, it will be disconnected as well.</dd> 
<dt><b>CHECK_NR_CONNECTS</b></dt> 
<dd>If a station connects to often it can be blocked for a configurable time span. Example: CHECK_NR_CONNECTS=3,300,120 If a station connects more than 3 times with less than 300 seconds in between each connect, that station will be rejected for 120 minutes.</dd> 
<dt><b>ACCEPT_OUTGOING</b></dt> 
<dd>Only accept outgoing connections where the remote callsign match this regular expression. The REJECT_OUTGOING directive will be evaluated before ACCEPT_OUTGOING. For more information on the syntax, see the <b>REGULAR EXPRESSIONS</b> chapter below.</dd> 
<dt><b>SERVERS</b></dt> 
<dd>A space separated list of IP addresses or names of the EchoLink directory servers to use. The specified servers will be tried in order until one is found that works. SvxLink will then stick to that server. If that server fail, SvxLink will again try the next server in the list and when the end of the list has been reached, the search start from the beginning again. Hostnames that resolve to multiple IP addresses, like servers.echolink.org, will also be correctly handled so that all returned IP addresses will be tried if necessary.</dd> 
<dt><b>CALLSIGN</b></dt> 
<dd>The callsign to use to login to the EchoLink directory server.</dd> 
<dt><b>SYSOPNAME</b></dt> 
<dd>The name of the person or club that is responsible for this system.</dd> 
<dt><b>PASSWORD</b></dt> 
<dd>The EchoLink directory server password to use.</dd> 
<dt><b>LOCATION</b></dt> 
<dd>The location of the station. Note: In the default configuration file the value of this configuration variable starts with &quot;[Svx]&quot;. This is of course not necessary but it's fun to see which other stations are running SvxLink.</dd> 
<dt><b>PROXY_SERVER</b></dt> 
<dd>If set, connect to the given EchoLink proxy server host. All EchoLink connections, both incoming and outgoing, will then go through the proxy.</dd> 
<dt><b>PROXY_PORT</b></dt> 
<dd>Set the TCP port used for connecing to an EchoLink proxy server. Default is 8100.</dd> 
<dt><b>PROXY_PASSWORD</b></dt> 
<dd>Set the EchoLink proxy password used when connecting to an EchoLink proxy server. Use the password PUBLIC for public proxy servers.</dd> 
<dt><b>BIND_ADDR</b></dt> 
<dd>This configuration variable can be set to bind the EchoLink network sockets to a specific IP-address/interface. This may be needed if the computer is fitted with more than one ethernet interface and EchoLink should only be used on one of them. <p>Example: BIND_ADDR=192.168.0.1</p> </dd> 
<dt><b>MAX_QSOS</b></dt> 
<dd>The maximum number of stations that can participate in a conference QSO on this node. If more stations try to connect, the connect request will be rejected.</dd> 
<dt><b>USE_GSM_ONLY</b></dt> 
<dd>On smaller systems with a less powerful CPU it is a good idea to prevent SvxLink from switching into the Speex codec when another SvxLink station is connecting via EchoLink. If this param is set to 1 SvxLink remains in the default codec (GSM).</dd> 
<dt><b>DEFAULT_LANG</b></dt> 
<dd>Set the language to use for announcements sent to remote EchoLink stations. If not set, it will be the same as the one chosen for the logic core. The reason for setting this up may be that you want one language for the core and another language for annoncements sent to remote EchoLink stations.</dd> 
<dt><b>MAX_CONNECTIONS</b></dt> 
<dd>When more stations than specified in MAX_QSOS try to connect, a connection will temporarily be established long enough to play a message telling the remote station that the connection was rejected. The connection is then immediately terminated. If the number of connections exceeds MAX_CONNECTIONS, the connect request is just ignored. This variable is typically set to MAX_QSOS+1 or more if using a large number for MAX_QSOS.</dd> 
<dt><b>LINK_IDLE_TIMEOUT</b></dt> 
<dd>The number of seconds that a connection is idle before disconnection will occur. This is to prevent a link to stay open if someone forget to disconnect. Disable this feature by setting this config variable to zero (or comment it out).</dd> 
<dt><b>AUTOCON_ECHOLINK_ID</b></dt> 
<dd>Set this variable to an EchoLink ID that you want to automatically connect to. SvxLink will autoconnect only when no other station is connected.</dd> 
<dt><b>AUTOCON_TIME</b></dt> 
<dd>Set this to the time in seconds that you want in between autoconnect tries.</dd> 
<dt><b>DESCRIPTION</b></dt> 
<dd>A longer description that is sent to remote stations upon connection. This description should typically include detailed station information like QTH, transceiver frequency/power, antenna, CTCSS tone frequency etc.</dd> 
<dt><b>COMMAND_PTY</b></dt> 
<dd>Specify the path to a PTY that can be used to control the EchoLink module from the operating system. Commands: &quot;KILL&quot; will disconnect the current talker, &quot;DISC callsign&quot; will disconnect the station with the given callsign. Commands can be issued using a simple echo command from the shell.</dd> 
<dt><b>LOCAL_RGR_SOUND</b></dt> 
<dd>Set this variable to 0 to disable playing a roger sound (beep) locally when the remote station stops talking. It's enabled by default.</dd> 
<dt><b>REMOTE_RGR_SOUND</b></dt> 
<dd>Set this to 1 to enable sending of a roger sound (beep) to remote Echolink stations when the squelch closes on the local node. It's disabled by default.</dd> 
<dt><b>REMOTE_EVENT_HANDLER</b></dt> 
<dd>The path to the tcl file that handle remote events. The path is normally figured out from the EVENT_HANDLER set in the logic core confguration so only set this configuration variable if you have a good reason. The file that should normally be used to handle remote Echolink events is events.d/EchoLinkRemote.tcl.</dd>
</dl> <h2>REGULAR EXPRESSIONS</h2>
<p>Regular expressions are used in the DROP, REJECT and ACCEPT configuration variables. A regular expression can be quite complex and the syntax is fully described in the <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7) manual page. This is just a quick tutorial for the most important features.</p>
<dl> 
<dt><b>^</b></dt> 
<dd>match the beginning of a string.</dd> 
<dt><b>$</b></dt> 
<dd>match the end of a string.</dd> 
<dt><b>.</b></dt> 
<dd>match one character.</dd> 
<dt><b>*</b></dt> 
<dd>match the previous expression zero or more times.</dd> 
<dt><b>|</b></dt> 
<dd>match the expression before OR after the |.</dd> 
<dt><b>\</b></dt> 
<dd>escape the following character. Note that backslash is also parsed by the SvxLink configuration parser so a backslash must actually be typed as two. For example to include a * in the matching pattern it must be escaped as \\*.</dd> 
<dt><b>()</b></dt> 
<dd>grouping an expression.</dd> 
<dt><b>[]</b></dt> 
<dd>match any of the characters inside of the brackets.</dd>
</dl>
<p>Some examples:</p>
<dl> 
<dt><b>^(AB1CDE|BA5CBA-L)$</b></dt> 
<dd>Match AB1CDE or BA5CBA-L.</dd> 
<dt><b>^(AB1CDE-[LR])$</b></dt> 
<dd>Match AB1CDE-L or AB1CDR-R.</dd> 
<dt><b>^(AB1.*)$</b></dt> 
<dd>Match all callsigns starting with AB1.</dd> 
<dt><b>^(\\\\*.*\</b></dt> 
<dd>Match all conference &quot;callsigns&quot;. We need to escape the star character since it would otherwise be parsed by the regular expression parser. We also need two backslah characters so that the SvxLink configuration reader doesn't parse it as an escape sequence.</dd>
</dl>
<p>The matches in SvxLink are case insensitive so &quot;sm3&quot; and &quot;SM3&quot; are the same. SvxLink use extended regular expressions (see <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7) ). You almost always want to start the regular expression with &quot;^(&quot; and end it with &quot;)$&quot; so that the whole callsign will be used in the match.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/svxlink/svxlink.conf</i> (or deprecated <i>/etc/svxlink.conf</i>)</dt> 
<dd>The system wide configuration file.</dd> 
<dt><i>~/.svxlink/svxlink.conf</i></dt> 
<dd>Per user configuration file.</dd> 
<dt><i>/etc/svxlink/svxlink.d/ModuleEchoLink.conf</i></dt> 
<dd>Global modularized configuration file. Depends on the CFG_DIR configuration variable setting.</dd> 
<dt><i>~/.svxlink/svxlink.d/ModuleEchoLink.conf</i></dt> 
<dd>Per user modularized configuration file. Depends on the CFG_DIR configuration variable setting.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tobias Blomberg (SM0SVX) &lt;sm0svx at svxlink dot org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bugs should be reported using the issue tracker at https://github.com/sm0svx/svxlink.</p>
<p>Questions about SvxLink should not be asked using the issue tracker. Instead use the group set up for this purpose at groups.io: https://groups.io/g/svxlink</p> <h2>SEE ALSO</h2>
<p><b>svxlink.conf</b>(5)</p>
