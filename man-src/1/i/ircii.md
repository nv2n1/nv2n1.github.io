---
title: "ircII(1)"
name: "ircii"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ircii/"
description: "ircII – interface to the Internet Relay Chat system"
---

<p><code>ircII</code> – interface to the Internet Relay Chat system</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>irc</code></td> <td>[<code>-abdFfqrSsTtv</code>] [<code>-c</code> <var>chan</var>] [<code>-D</code> <var>level</var>] [<code>-e</code> <var>protocol level</var>] [<code>-H</code> <var>host</var>[<var>:port</var>]] [<code>-h</code> <var>host</var>[<var>:port</var>]] [<code>-I</code> <var>ircrcquick</var>] [<code>-icb</code>] [<code>-irc</code>] [<code>-l</code> <var>ircrc</var>] [<code>-o</code> <var>file</var>] [<code>-P</code> <var>portno</var>] [<code>-p</code> <var>portno</var>] [<code>-R</code> <var>host</var>[<var>:port</var>]] [<var>nickname</var> [<var>server list</var>]] [<code>-</code><code>-</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>ircII</code> program is a full screen, termcap based interface to Internet Relay Chat. It gives full access to all of the normal IRC functions, plus a variety of additional options.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><code>-a</code></dt> 
<dd>This adds the normal irc server list to the command line list of irc servers.</dd> 
<dt><code>-b</code></dt> 
<dd>Load the .ircrc file before connection to a server, not afterwards.</dd> 
<dt><code>-c</code> <var>chan</var></dt> 
<dd>Automatically join channel <var>chan</var>.</dd> 
<dt><code>-d</code></dt> 
<dd>Start in non-full screen mode. All input is taken directly from stdin and all output goes to stdout without using any of the <a href="/docs/linux/man/5-termcap/">termcap</a>(5) screen control codes.</dd> 
<dt><code>-D</code> <var>level</var></dt> 
<dd>Enable debugging of <var>level</var>. This option is only available if <code>ircII</code> is built with <code>-DDEBUG</code>.</dd> 
<dt><code>-e</code> <var>protocol level</var></dt> 
<dd>For protocol <var>protocol</var>, set the default encryption (SSL) level to <var>level</var>. Currently, only &quot;IRC&quot; is supported for the <var>protocol</var> and the values that <var>level</var> can take are &quot;check&quot;, &quot;nocheck&quot;, and &quot;off&quot;. Please also see the description of the &quot;server list&quot; below.</dd> 
<dt><code>-F</code></dt> 
<dd>Don't use flow control (^S and ^Q) to stop start the display. This switch is ignored if the <code>-d</code> switch is used.</dd> 
<dt><code>-f</code></dt> 
<dd>Use flow control (^S and ^Q) to stop/start the display. Normally these are both bound to other functions within <code>ircII</code>. This switch is ignored if the <code>-d</code> switch is used.</dd> 
<dt><code>-H</code> <var>host</var>[<var>:port</var>]</dt> 
<dd>This option instructs <code>ircII</code> to use the given <var>host</var> as the local address for DCC, and works otherwise identically to the <code>-h</code> option.</dd> 
<dt><code>-h</code> <var>host</var>[<var>:port</var>]</dt> 
<dd>This option instructs <code>ircII</code> to use the given <var>host</var> as the local address. Useful only on multi-homed hosts. If the optional port segment is included, <code>ircII</code> will attempt to bind to this local port as well as local host address. If <var>host</var> is an IPv6 &quot;number&quot;, it must be provided in the common <var>file ...</var> [12:34:ab:cd] format. This means for an IPv6 &quot;number&quot; and port, it would be written <var>[12:34:ab:cd]:6669</var>.</dd> 
<dt><code>-icb</code></dt> 
<dd>Use ICB connections by default.</dd> 
<dt><code>-irc</code></dt> 
<dd>Use IRC connections by default.</dd> 
<dt><code>-l</code> <var>ircrc</var></dt> 
<dd>Use <var>ircrc</var> Instead of the default ~/.ircrc.</dd> 
<dt><code>-o</code> <var>file</var></dt> 
<dd>Set the debug output file to <var>file</var>. This option is only available if <code>ircII</code> is built with <code>-DDEBUG</code>.</dd> 
<dt><code>-P</code> <var>portno</var></dt> 
<dd>Set the ICB port number to <var>portno</var> (default: 7326, the standard ICB port).</dd> 
<dt><code>-p</code> <var>portno</var></dt> 
<dd>Set the IRC port number to <var>portno</var> (default: 6667, the standard IRC port). Only supply this if you connect to a server which uses a port other than 6667.</dd> 
<dt><code>-q</code></dt> 
<dd>Start up <code>ircII</code> quickly. Don't load the IRCRC file, only the quick IRCRC file set by the</dd> 
<dt><code>-I</code></dt> 
<dd>option.</dd> 
<dt><code>-R</code> <var>host</var>[<var>:port</var>]</dt> 
<dd>Set the default HTTP proxy host for server connections to <var>host:port</var>.</dd> 
<dt><code>-r</code></dt> 
<dd>Reverse the normal default foreground and background colours.</dd> 
<dt><code>-S</code></dt> 
<dd>Start up the ircio process to connect to the IRC server.</dd> 
<dt><code>-s</code></dt> 
<dd>Don't start up the ircio process to connect to the IRC server (default).</dd> 
<dt><code>-T</code></dt> 
<dd>Do use the termcap <code>ti</code> and <code>te</code> sequences when starting and exiting if they exist.</dd> 
<dt><code>-t</code></dt> 
<dd>Don't use the termcap <code>ti</code> and <code>te</code> sequences when starting and exiting (default).</dd> 
<dt><code>-v</code></dt> 
<dd>Print the version and release date of <code>ircII</code> and exit.</dd> 
<dt><code>-</code><code>-</code></dt> 
<dd>End all option processing.</dd>
</dl>
<p>The remaining command line arguments are:</p>
<ul> <li><var>nickname</var> Set the nickname (overrides the environment variable <code>IRCNICK</code>; default: the username).</li> <li><var>server list</var> Set the list of servers with which <code>ircII</code> will try to connect upon startup. This list is also used by the program's <code>/server</code> command.</li>
</ul>
<p>For IRC connections, the format is: <var>host</var>[<var>:portno</var>[<var>:password</var>[<var>:nick</var>]]]</p>
<p>For ICB connections, the format is: <var>ICB/host</var> [<var>:portno</var>[<var>:nick</var>[<var>:group</var>[<var>:mode</var>]]]] with <var>group</var> being the initial group and <var>mode</var> being the initial group mode. See <code>/HELP ICB</code> for more information about ICB.</p>
<p>If the <var>host</var> is in the format <var>:servergroup:host.com</var> then <var>servergroup</var> is taken to be the Server Group for this server entry.</p>
<p>If the <var>host</var> is prefixed with <code>SSLIRC/</code> or <code>SSLIRCNOCHECK/</code> then an attempt will be made to initiate an SSL/TLS connection for this host. The <code>SSLIRCNOCHECK/</code> form does not verify the remote server's certificate, which may have security implications. Please see SSL/TLS documentation for more information.</p>
<p>If the <var>host</var> is prefixed with <code>PROXY/host:port/</code> then this server will be connected via specified HTTP proxy server. The <code>NO_PROXY/</code> prefix will disable any global proxy setting for this server.</p> <h2>DETAILED DESCRIPTION</h2> <h3>The Screen</h3>
<p>The screen is split into two parts, separated by an inverse-video status line (if supported). The upper (larger) part of the screen displays responses from the IRC server. The lower part of the screen (a single line) accepts keyboard input.</p>
<p>Some terminals do not support certain features required by <code>ircII</code>, in which case you receive a message stating this. If this occurs, try changing the terminal type or run <code>ircII</code> with the <code>-d</code> option.</p> <h3>IRC Commands</h3>
<p>Any line beginning with the slash character (‘/’) is regarded as an <code>ircII</code> command (the command character may be changed; type <code>/help set cmdchar</code>). Any line not beginning with this character is treated as a message to be sent to the current channel. To produce a listing of commands, type <code>/help ?</code>. To receive information about the commands type <code>/help &lt;command&gt;</code>.</p> <h3>The .ircrc File</h3>
<p>When <code>ircII</code> is executed, it checks the user's home directory for a .ircrc file, executing the commands in the file. Commands in this file do not need to have a leading slash character (‘/’). This allows predefinition of aliases and other features.</p> <h2>ENVIRONMENT</h2>
<p>It can be helpful to predefine certain variables in in the .cshrc, .profile, or .login file:</p>
<dl> 
<dt><code>IRCNICK</code></dt> 
<dd>The user's <code>ircII</code> nickname.</dd> 
<dt><code>IRCNAME</code></dt> 
<dd>The user's IRC realname (otherwise retrieved from /etc/passwd)</dd> 
<dt><code>IRCSERVER</code></dt> 
<dd>The default IRC server(s) (see server option for details)</dd> 
<dt><code>IRCSERVERSFILE</code></dt> 
<dd>The file containing the default list of server(s), usually PREFIX/share/irc/ircII.servers. This file should contain one server entry per line.</dd> 
<dt><code>HOME</code></dt> 
<dd>Overrides the default home path in /etc/passwd.</dd> 
<dt><code>TERM</code></dt> 
<dd>The type of terminal in use.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.ircrc</dt> 
<dd>default initialization file</dd> 
<dt>~/.irc/</dt> 
<dd>directory into which you can put your own <code>ircII</code> scripts, that can then be loaded with <code>/load</code></dd> 
<dt>.../share/irc/</dt> 
<dd>directory containing message-of-the-day, master initialization, help files, and <code>ircII</code> scripts</dd> 
<dt>.../share/irc/script/global</dt> 
<dd>file loaded at the start of every <code>ircII</code> session.</dd> 
<dt>PREFIX/share/irc/ircII.servers</dt> 
<dd>The initial list of servers if none are provided on the command line.</dd> 
<dt>PREFIX/share/irc/ircII.motd</dt> 
<dd>Message of the day. This file is displayed only once each time it is changed.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Connect IRC to port number 5555 of the default host and enter on channel #users:</p>

<p><code>irc -c #users -p 5555</code></p>
<p>Use the nickname “Mermaid”:</p>

<p><code>irc Mermaid</code></p>
<p>Use the nickname “Mermaid” and the modified server list:</p>

<p><code>irc Mermaid server1:5000 server2::passwd server3</code></p>
<p>Use the nickname “piglet3”, initially connecting to irc.au.lamenet.org, with also irc.us.lamenet.org added to the server list, both having a server group name “ln”:</p>

<p><code>irc piglet3 :ln:irc1.lamenet.org :ln:irc.us.lamenet.org</code></p>
<p>Use the nick “oink” making an ICB connection to evolve.icb.net:</p>

<p><code>irc oink ICB/evolve.icb.net</code></p>
<p>Use dumb mode:</p>

<p><code>irc -d</code></p>
<p>Allow use of ^S/^Q to stop/start screen display:</p>

<p><code>irc -f</code></p>
<p>Set the username (if not specified elsewhere) to “Mermaid”. The user's name (when provided inside parentheses in response to a <code>WHOIS</code> command) is set to “The one and only :)”:</p> <pre>setenv IRCNICK Mermaid
setenv IRCNAME &quot;The one and only :)&quot;
irc</pre> <h2>THE HELP FILES</h2>
<p>All of the <code>ircII</code> commands are fully described in the help files package. The best way to start here is with the <code>/HELP ?</code> command as this prints a listing of all available help files.</p>
<p>Access to HTML version of the help files is available from <a href="http://eterna23.net/ircii/help/">http://eterna23.net/ircii/help/</a>. Note that these are generated from the builtin help files and may have formatting issues.</p> <h2>SIGNALS</h2>
<p><code>ircII</code> handles the following signals</p>
<dl> 
<dt><code>SIGUSR1</code></dt> 
<dd>Closes all DCC connections and EXEC'ed processes.</dd> 
<dt><code>SIGUSR2</code></dt> 
<dd>Drops <code>ircII</code> back to the command line.</dd>
</dl> <h2>SEE ALSO</h2>
<p>irc(1), <a href="/docs/linux/man/8-ircd/">ircd</a>(8)</p> <h2>AUTHORS</h2>
<p>Program written by Michael Sandrof &lt;<a href="mailto:ms5n+@andrew.cmu.edu">ms5n+@andrew.cmu.edu</a>&gt;. Now being maintained by Matthew R. Green &lt;<a href="mailto:mrg@eterna23.net">mrg@eterna23.net</a>&gt;. Names of contributors and contact address can be retrieved with the <code>/info</code> command. This manual page written by Darren Reed &lt;<a href="mailto:avalon@coombs.anu.EDU.AU">avalon@coombs.anu.EDU.AU</a>&gt;, revised by R. P. C. Rodgers &lt;<a href="mailto:rodgers@maxwell.mmwb.ucsf.edu">rodgers@maxwell.mmwb.ucsf.edu</a>&gt;, by the lynX, and by Matthew R. Green &lt;<a href="mailto:mrg@eterna23.net">mrg@eterna23.net</a>&gt;.</p> <h2>BUGS</h2>
<p>Please notify the current developer of the software of any bugs in current versions.</p>
