---
title: "picoirc(3)"
name: "picoirc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-picoirc/"
description: "picoirc – Small and simple embeddable IRC client."
---

<p>picoirc – Small and simple embeddable IRC client.</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require picoirc ?0.14.0?</p><p>::picoirc::connect callback nick ?password? url</p><p>::picoirc::post context channel message</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a general purpose minimal IRC client suitable for embedding in other applications. All communication with the parent application is done via an application provided callback procedure. Each connection has its own state so you can hook up multiple servers in a single application instance.</p>
<p>To initiate an IRC connection you must call <b>picoirc::connect</b> with a callback procedure, a nick-name to use on IRC and the IRC URL that describes the connection. This will return a variable name that is the irc connection context. See <b>CALLBACK</b> for details.</p>
<p>This package is a fairly simple IRC client. If you need something with more capability investigate the <b>irc</b> package.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::picoirc::connect</b> <i>callback</i> <i>nick</i> ?<i>password</i>? <i>url</i></dt> 
<dd>Creates a new irc connection to the server specified by <i>url</i> and login using the <i>nick</i> as the username and optionally <i>password</i>. If the <i>url</i> starts with <i>ircs://</i> then a TLS connection is created. The <i>callback</i> must be as specified in <b>CALLBACK</b>. Returns a package-specific variable that is used when calling other commands in this package. <p><i>Note:</i> For connecting via TLS the Tcl module <i>tls</i> must be already loaded, otherwise an error is raised.</p> </dd>
</dl> <pre># must be loaded for TLS
package require tls
# default arguments
tls::init -autoservername true -command workaround \
    -require 1 -cadir /etc/ssl/certs -tls1 0 -tls1.1 0
# avoid annoying bgerror, errors are already catched internally
proc workaround {state args} {
    if {$state == &quot;verify&quot;} {
        return [lindex $args 3]
    }
}
</pre> <dl> 
<dt><b>::picoirc::post</b> <i>context</i> <i>channel</i> <i>message</i></dt> 
<dd>This should be called to process user input and send it to the server. If <i>message</i> is multiline then each line will be processed and sent individually. A number of commands are recognised when prefixed with a forward-slash (/). Such commands are converted to IRC command sequences and then sent. If <i>channel</i> is empty then all raw output to the server is handled. The default action is to write the <i>message</i> to the irc socket. However, before this happens the callback is called with &quot;debug write&quot;. This permits the application author to inspect the raw IRC data and if desired to return a break error code to halt further processing. In this way the application can override the default send via the callback procedure.</dd>
</dl> <h2>CALLBACK</h2>
<p>The callback must look like:</p> <pre>proc Callback {context state args} {
}
</pre><p>where context is the irc context variable name (in case you need to pass it back to a picoirc procedure). state is one of a number of states as described below.</p><dl> 
<dt><b>init</b></dt> 
<dd>called just before the socket is created</dd> 
<dt><b>connect</b></dt> 
<dd>called once we have connected, before we join any channels</dd> 
<dt><b>close</b></dt> 
<dd>called when the socket gets closed, before the context is deleted. If an error occurs before we get connected the only argument will be the socket error message.</dd> 
<dt><b>userlist</b> <i>channel</i> <i>nicklist</i></dt> 
<dd>called to notify the application of an updated userlist. This is generated when the output of the NAMES irc command is seen. The package collects the entire output which can span a number of output lines from the server and calls this callback when they have all been received.</dd> 
<dt><b>userinfo</b> <i>nick</i> <i>info</i></dt> 
<dd>called as a response of WHOIS command. <i>nick</i> is the user the command was targeted for. <i>info</i> is the dictionary containing detailed information about that user: name, host, channels and userinfo. userinfo typically contains name and version of user's IRC client.</dd> 
<dt><b>chat</b> <i>target</i> <i>nick</i> <i>message</i> <i>type</i></dt> 
<dd>called when a message arrives. <i>target</i> is the identity that the message was targetted for. This can be the logged in nick or a channel name. <i>nick</i> is the name of the sender of the message. <i>message</i> is the message text. <i>type</i> is set to &quot;ACTION&quot; if the message was sent as a CTCP ACTION. <i>type</i> is set to &quot;NOTICE&quot; if the message was sent as a NOTICE command, in that case <i>target</i> is empty if it matches current user nick or it's &quot;*&quot;, in later case empty <i>target</i> means that notice comes from server.</dd> 
<dt><b>mode</b> <i>nick</i> <i>target</i> <i>flags</i></dt> 
<dd>called when mode of user or channel changes. <i>nick</i> is the name of the user who requested a change, can be empty if it's the server. <i>target</i> is the identity that has its mode changed. <i>flags</i> are the changes in mode.</dd> 
<dt><b>system</b> <i>channel</i> <i>message</i></dt> 
<dd>called when a system message is received</dd> 
<dt><b>topic</b> <i>channel</i> <i>topic</i></dt> 
<dd>called when the channel topic string is seen. <i>topic</i> is the text of the channel topic.</dd> 
<dt><b>traffic</b> <i>action</i> <i>channel</i> <i>nick</i> ?<i>newnick</i>?</dt> 
<dd>called when users join, leave or change names. <i>action</i> is either entered, left or nickchange and <i>nick</i> is the user doing the action. <i>newnick</i> is the new name if <i>action</i> is nickchange. <p><i>NOTE</i>: <i>channel</i> is often empty for these messages as nick activities are global for the irc server. You will have to manage the nick for all connected channels yourself.</p> </dd> 
<dt><b>version</b></dt> 
<dd>This is called to request a version string to use to override the internal version. If implemented, you should return as colon delimited string as <p>Appname:Appversion:LibraryVersion</p> <p>For example, the default is</p> <p>PicoIRC:[package provide picoirc]:Tcl [info patchlevel]</p> </dd> 
<dt><b>debug</b> <i>type</i> <i>raw</i></dt> 
<dd>called when data is either being read or written to the network socket. <i>type</i> is set to <b>read</b> when reading data and <b>write</b> if the data is to be written. <i>raw</i> is the unprocessed IRC protocol data. <p>In both cases the application can return a break error code to interrupt further processing of the raw data. If this is a <b>read</b> operation then the package will not handle this line. If the operation is <b>write</b> then the package will not send the data. This callback is intended for debugging protocol issues but could be used to redirect all input and output if desired.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>rfc 1459</p> <h2>KEYWORDS</h2>
<p>chat, irc</p> <h2>CATEGORY</h2>
<p>Networking</p>
