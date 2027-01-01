---
title: "irc(3)"
name: "irc"
section: "3"
letter: "i"
url: "/docs/linux/man/3-irc/"
description: "irc – Create IRC connection and interface."
---

<p>irc – Create IRC connection and interface.</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require irc ?0.8.0?</p><p>::irc::config ?key? ?value?</p><p>::irc::connection</p><p>::irc::connections</p><p>net registerevent event script</p><p>net getevent event script</p><p>net eventexists event script</p><p>net connect hostname ?port?</p><p>net config ?key? ?value?</p><p>net log level message</p><p>net logname</p><p>net connected</p><p>net sockname</p><p>net peername</p><p>net socket</p><p>net user username localhostname localdomainname userinfo</p><p>net nick nick</p><p>net ping target</p><p>net serverping</p><p>net join channel ?key?</p><p>net part channel ?message?</p><p>net quit ?message?</p><p>net privmsg target message</p><p>net notice target message</p><p>net ctcp target message</p><p>net kick channel target ?message?</p><p>net mode target args</p><p>net topic channel message</p><p>net invite channel target</p><p>net send text</p><p>net destroy</p><p>who ?address?</p><p>action</p><p>target</p><p>additional</p><p>header</p><p>msg</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides low-level commands to deal with the IRC protocol (Internet Relay Chat) for immediate and interactive multi-cast communication.</p>
<dl> 
<dt><b>::irc::config</b> ?key? ?value?</dt> 
<dd>Sets configuration ?key? to ?value?. The configuration keys currently defined are the boolean flags <b>logger</b> and <b>debug</b>. <b>logger</b> makes <b>irc</b> use the logger package for printing error. <b>debug</b> requires <b>logger</b> and prints extra debug output. If no ?key? or ?value? is given the current values are returned.</dd> 
<dt><b>::irc::connection</b></dt> 
<dd>The command creates a new object to deal with an IRC connection. Creating this IRC object does not automatically create the network connection. It returns a new irc namespace command which can be used to interact with the new IRC connection. NOTE: the old form of the connection command, which took a hostname and port as arguments, is deprecated. Use <b>connect</b> instead to specify this information.</dd> 
<dt><b>::irc::connections</b></dt> 
<dd>Returns a list of all the current connections that were created with <b>connection</b></dd>
</dl> <h2>PER-CONNECTION COMMANDS</h2>
<p>In the following list of available connection methods <i>net</i> represents a connection command as returned by <b>::irc::connection</b>.</p>
<dl> 
<dt><i>net</i> <b>registerevent</b> <i>event</i> <i>script</i></dt> 
<dd>Registers a callback handler for the specific event. Events available are those described in RFC 1459 <i>http://www.rfc-editor.org/rfc/rfc1459.txt</i>. In addition, there are several other events defined. <b>defaultcmd</b> adds a command that is called if no other callback is present. <b>EOF</b> is called if the connection signals an End of File condition. The events <b>defaultcmd</b>, <b>defaultnumeric</b>, <b>defaultevent</b>, and <b>EOF</b> are required. <i>script</i> is executed in the connection namespace, which can take advantage of several commands (see <b>Callback Commands</b> below) to aid in the parsing of data.</dd> 
<dt><i>net</i> <b>getevent</b> <i>event</i> <i>script</i></dt> 
<dd>Returns the current handler for the event if one exists. Otherwise an empty string is returned.</dd> 
<dt><i>net</i> <b>eventexists</b> <i>event</i> <i>script</i></dt> 
<dd>Returns a boolean value indicating the existence of the event handler.</dd> 
<dt><i>net</i> <b>connect</b> <i>hostname</i> ?port?</dt> 
<dd>This causes the socket to be established. <b>::irc::connection</b> created the namespace and the commands to be used, but did not actually open the socket. This is done here. NOTE: the older form of ´connect' did not require the user to specify a hostname and port, which were specified with 'connection'. That form is deprecated.</dd> 
<dt><i>net</i> <b>config</b> ?key? ?value?</dt> 
<dd>The same as <b>::irc::config</b> but sets and gets options for the <i>net</i> connection only.</dd> 
<dt><i>net</i> <b>log</b> <i>level</i> <i>message</i></dt> 
<dd>If logger is turned on by <b>config</b> this will write a log <i>message</i> at <i>level</i>.</dd> 
<dt><i>net</i> <b>logname</b></dt> 
<dd>Returns the name of the logger instance if logger is turned on.</dd> 
<dt><i>net</i> <b>connected</b></dt> 
<dd>Returns a boolean value indicating if this connection is connected to a server.</dd> 
<dt><i>net</i> <b>sockname</b></dt> 
<dd>Returns a 3 element list consisting of the ip address, the hostname, and the port of the local end of the connection, if currently connected.</dd> 
<dt><i>net</i> <b>peername</b></dt> 
<dd>Returns a 3 element list consisting of the ip address, the hostname, and the port of the remote end of the connection, if currently connected.</dd> 
<dt><i>net</i> <b>socket</b></dt> 
<dd>Return the Tcl channel for the socket used by the connection.</dd> 
<dt><i>net</i> <b>user</b> <i>username</i> <i>localhostname</i> <i>localdomainname</i> <i>userinfo</i></dt> 
<dd>Sends USER command to server. <i>username</i> is the username you want to appear. <i>localhostname</i> is the host portion of your hostname, <i>localdomainname</i> is your domain name, and <i>userinfo</i> is a short description of who you are. The 2nd and 3rd arguments are normally ignored by the IRC server.</dd> 
<dt><i>net</i> <b>nick</b> <i>nick</i></dt> 
<dd>NICK command. <i>nick</i> is the nickname you wish to use for the particular connection.</dd> 
<dt><i>net</i> <b>ping</b> <i>target</i></dt> 
<dd>Send a CTCP PING to <i>target</i>.</dd> 
<dt><i>net</i> <b>serverping</b></dt> 
<dd>PING the server.</dd> 
<dt><i>net</i> <b>join</b> <i>channel</i> ?<i>key</i>?</dt> 
<dd><i>channel</i> is the IRC channel to join. IRC channels typically begin with a hashmark (&quot;#&quot;) or ampersand (&quot;&amp;&quot;).</dd> 
<dt><i>net</i> <b>part</b> <i>channel</i> ?<i>message</i>?</dt> 
<dd>Makes the client leave <i>channel</i>. Some networks may support the optional argument <i>message</i></dd> 
<dt><i>net</i> <b>quit</b> ?<i>message</i>?</dt> 
<dd>Instructs the IRC server to close the current connection. The package will use a generic default if no <i>message</i> was specified.</dd> 
<dt><i>net</i> <b>privmsg</b> <i>target</i> <i>message</i></dt> 
<dd>Sends <i>message</i> to <i>target</i>, which can be either a channel, or another user, in which case their nick is used.</dd> 
<dt><i>net</i> <b>notice</b> <i>target</i> <i>message</i></dt> 
<dd>Sends a <b>notice</b> with message <i>message</i> to <i>target</i>, which can be either a channel, or another user, in which case their nick is used.</dd> 
<dt><i>net</i> <b>ctcp</b> <i>target</i> <i>message</i></dt> 
<dd>Sends a CTCP of type <i>message</i> to <i>target</i></dd> 
<dt><i>net</i> <b>kick</b> <i>channel</i> <i>target</i> ?<i>message</i>?</dt> 
<dd>Kicks the user <i>target</i> from the channel <i>channel</i> with a <i>message</i>. The latter can be left out.</dd> 
<dt><i>net</i> <b>mode</b> <i>target</i> <i>args</i></dt> 
<dd>Sets the mode <i>args</i> on the target <i>target</i>. <i>target</i> may be a channel, a channel user, or yourself.</dd> 
<dt><i>net</i> <b>topic</b> <i>channel</i> <i>message</i></dt> 
<dd>Sets the topic on <i>channel</i> to <i>message</i> specifying an empty string will remove the topic.</dd> 
<dt><i>net</i> <b>invite</b> <i>channel</i> <i>target</i></dt> 
<dd>Invites <i>target</i> to join the channel <i>channel</i></dd> 
<dt><i>net</i> <b>send</b> <i>text</i></dt> 
<dd>Sends <i>text</i> to the IRC server.</dd> 
<dt><i>net</i> <b>destroy</b></dt> 
<dd>Deletes the connection and its associated namespace and information.</dd>
</dl> <h2>CALLBACK COMMANDS</h2>
<p>These commands can be used within callbacks</p>
<dl> 
<dt><b>who</b> ?<b>address</b>?</dt> 
<dd>Returns the nick of the user who performed a command. The optional keyword <b>address</b> causes the command to return the user in the format &quot;username@address&quot;.</dd> 
<dt><b>action</b></dt> 
<dd>Returns the action performed, such as KICK, PRIVMSG, MODE, etc... Normally not useful, as callbacks are bound to a particular event.</dd> 
<dt><b>target</b></dt> 
<dd>Returns the target of a particular command, such as the channel or user to whom a PRIVMSG is sent.</dd> 
<dt><b>additional</b></dt> 
<dd>Returns a list of any additional arguments after the target.</dd> 
<dt><b>header</b></dt> 
<dd>Returns the entire event header (everything up to the :) as a proper list.</dd> 
<dt><b>msg</b></dt> 
<dd>Returns the message portion of the command (the part after the :).</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>irc</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>rfc 1459</p> <h2>KEYWORDS</h2>
<p>chat, irc</p> <h2>CATEGORY</h2>
<p>Networking</p>
