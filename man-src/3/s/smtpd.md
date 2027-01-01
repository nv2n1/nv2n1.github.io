---
title: "smtpd(3)"
name: "smtpd"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smtpd/"
description: "smtpd – Tcl SMTP server implementation"
---

<p>smtpd – Tcl SMTP server implementation</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require smtpd ?1.6?</p><p>::smtpd::start ?myaddr? ?port?</p><p>::smtpd::stop</p><p>::smptd::configure ?option value? ?option value ...?</p><p>::smtpd::cget ?option?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>smtpd</b> package provides a simple Tcl-only server library for the Simple Mail Transfer Protocol as described in RFC 821 (<i>http://www.rfc-editor.org/rfc/rfc821.txt</i>) and RFC 2821 (<i>http://www.rfc-editor.org/rfc/rfc2821.txt</i>). By default the server will bind to the default network address and the standard SMTP port (25).</p>
<p>This package was designed to permit testing of Mail User Agent code from a developers workstation. <i>It does not attempt to deliver mail to your mailbox.</i> Instead users of this package are expected to write a procedure that will be called when mail arrives. Once this procedure returns, the server has nothing further to do with the mail.</p> <h2>SECURITY</h2>
<p>On Unix platforms binding to the SMTP port requires root privileges. I would not recommend running any script-based server as root unless there is some method for dropping root privileges immediately after the socket is bound. Under Windows platforms, it is not necessary to have root or administrator privileges to bind low numbered sockets. However, security on these platforms is weak anyway.</p>
<p>In short, this code should probably not be used as a permanently running Mail Transfer Agent on an Internet connected server, even though we are careful not to evaluate remote user input. There are many other well tested and security audited programs that can be used as mail servers for internet connected hosts.</p> <h2>TLS SECURITY CONSIDERATIONS</h2>
<p>This package uses the <b>TLS</b> package to handle the security for <b>https</b> urls and other socket connections.</p>
<p>Policy decisions like the set of protocols to support and what ciphers to use are not the responsibility of <b>TLS</b>, nor of this package itself however. Such decisions are the responsibility of whichever application is using the package, and are likely influenced by the set of servers the application will talk to as well.</p>
<p>For example, in light of the recent <i>POODLE attack</i> [http://googleonlinesecurity.blogspot.co.uk/2014/10/this-poodle-bites-exploiting-ssl-30.html] discovered by Google many servers will disable support for the SSLv3 protocol. To handle this change the applications using <b>TLS</b> must be patched, and not this package, nor <b>TLS</b> itself. Such a patch may be as simple as generally activating <b>tls1</b> support, as shown in the example below.</p> <pre>    package require tls
    tls::init -tls1 1 ;# forcibly activate support for the TLS1 protocol
    ... your own application code ...
</pre> <h2>COMMANDS</h2>
<dl> 
<dt><b>::smtpd::start</b> ?<i>myaddr</i>? ?<i>port</i>?</dt> 
<dd>Start the service listening on <i>port</i> or the default port 25. If <i>myaddr</i> is given as a domain-style name or numerical dotted-quad IP address then the server socket will be bound to that network interface. By default the server is bound to all network interfaces. For example:  </dd>
</dl> <pre>  set sock [::smtpd::start [info hostname] 0]
</pre> <p>will bind to the hosts internet interface on the first available port.</p>
<p>At present the package only supports a single instance of a SMTP server. This could be changed if required at the cost of making the package a little more complicated to read. If there is a good reason for running multiple SMTP services then it will only be necessary to fix the <b>options</b> array and the <b>::smtpd::stopped</b> variable usage.</p>
<p>As the server code uses <b>fileevent</b>(3tcl) handlers to process the input on sockets you will need to run the event loop. This means either you should be running from within <b><a href="/docs/linux/man/1-wish/">wish</a></b>(1) or you should <b>vwait</b>(3tcl) on the <b>::smtpd::stopped</b> variable which is set when the server is stopped.</p>
<dl> 
<dt><b>::smtpd::stop</b></dt> 
<dd>Halt the server and release the listening socket. If the server has not been started then this command does nothing. The <b>::smtpd::stopped</b> variable is set for use with <b>vwait</b>(3tcl). <p>It should be noted that stopping the server does not disconnect any currently active sessions as these are operating over an independent channel. Only explicitly tracking and closing these sessions, or exiting the server process will close down all the running sessions. This is similar to the usual unix daemon practice where the server performs a <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and the client session continues on the child process.</p> </dd> 
<dt><b>::smptd::configure</b> ?<i>option</i> <i>value</i>? ?<i>option</i> <i>value</i> <i>...</i>?</dt> 
<dd>Set configuration options for the SMTP server. Most values are the name of a callback procedure to be called at various points in the SMTP protocol. See the <b>CALLBACKS</b> section for details of the procedures.</dd>
</dl> <dl> 
<dt><b>-banner</b> <i>text</i></dt> 
<dd>Text of a custom banner message. The default banner is &quot;tcllib smtpd 1.6&quot;. Note that changing the banner does not affect the bracketing text in the full greeting, printing status 220, server-address, and timestamp.</dd> 
<dt><b>-validate_host</b> <i>proc</i></dt> 
<dd>Callback to authenticate new connections based on the ip-address of the client.</dd> 
<dt><b>-validate_sender</b> <i>proc</i></dt> 
<dd>Callback to authenticate new connections based on the senders email address.</dd> 
<dt><b>-validate_recipient</b> <i>proc</i></dt> 
<dd>Callback to validate and authorize a recipient email address</dd> 
<dt><b>-deliverMIME</b> <i>proc</i></dt> 
<dd>Callback used to deliver mail as a mime token created by the tcllib <b>mime</b> package.</dd> 
<dt><b>-deliver</b> <i>proc</i></dt> 
<dd>Callback used to deliver email. This option has no effect if the <b>-deliverMIME</b> option has been set.</dd>
</dl> <dl> 
<dt><b>::smtpd::cget</b> ?<i>option</i>?</dt> 
<dd>If no <i>option</i> is specified the command will return a list of all options and their current values. If an option is specified it will return the value of that option.</dd>
</dl> <h2>CALLBACKS</h2>
<dl> 
<dt><b>validate_host</b> callback</dt> 
<dd>This procedure is called with the clients ip address as soon as a connection request has been accepted and before any protocol commands are processed. If you wish to deny access to a specific host then an error should be returned by this callback. For example:  </dd>
</dl> <pre> proc validate_host {ipnum} {
    if {[string match &quot;192.168.1.*&quot; $ipnum]} {
       error &quot;go away!&quot;
    }
 }
</pre> <p>If access is denied the client will receive a standard message that includes the text of your error, such as:</p>
 <pre> 550 Access denied: I hate you.
</pre> <p>As per the SMTP protocol, the connection is not closed but we wait for the client to send a QUIT command. Any other commands cause a <b>503 Bad Sequence</b> error.</p>
<dl> 
<dt><b>validate_sender</b> callback</dt> 
<dd>The validate_sender callback is called with the senders mail address during processing of a MAIL command to allow you to accept or reject mail based upon the declared sender. To reject mail you should throw an error. For example, to reject mail from user &quot;denied&quot;:  </dd>
</dl> <pre> proc validate_sender {address} {
    eval array set addr [mime::parseaddress $address]
    if {[string match &quot;denied&quot; $addr(local)]} {
         error &quot;mailbox $addr(local) denied&quot;
    }
    return
 }
</pre> <p>The content of any error message will not be passed back to the client.</p>
<dl> 
<dt><b>validate_recipient</b> callback</dt> 
<dd>The validate_recipient callback is similar to the validate_sender callback and permits you to verify a local mailbox and accept mail for a local user address during RCPT command handling. To reject mail, throw an error as above. The error message is ignored.</dd> 
<dt><b>deliverMIME</b> callback</dt> 
<dd>The deliverMIME callback is called once a mail message has been successfully passed to the server. A mime token is constructed from the sender, recipients and data and the users procedure it called with this single argument. When the call returns, the mime token is cleaned up so if the user wishes to preserve the data she must make a copy.  </dd>
</dl> <pre> proc deliverMIME {token} {
     set sender [lindex [mime::getheader $token From] 0]
     set recipients [lindex [mime::getheader $token To] 0]
     set mail &quot;From $sender [clock format [clock seconds]]&quot;
     append mail &quot;\n&quot; [mime::buildmessage $token]
     puts $mail
 }
</pre> <dl> 
<dt><b>deliver</b> callback</dt> 
<dd>The deliver callback is called once a mail message has been successfully passed to the server and there is no -deliverMIME option set. The procedure is called with the sender, a list of recipients and the text of the mail as a list of lines. For example:  </dd>
</dl> <pre> proc deliver {sender recipients data} {
    set mail &quot;From $sender  [clock format [clock seconds]]&quot;
    append mail &quot;\n&quot; [join $data &quot;\n&quot;]
    puts &quot;$mail&quot;
 }
</pre> <p>Note that the DATA command will return an error if no sender or recipient has yet been defined.</p> <h2>VARIABLES</h2>
<dl> 
<dt><b>::smtpd::stopped</b></dt> 
<dd>This variable is set to <b>true</b> during the <b>::smtpd::stop</b> command to permit the use of the <b>vwait</b>(3tcl) command.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Pat Thoyts <i>mailto:patthoyts@users.sourceforge.net</i>.</p> <h2>LICENSE</h2>
<p>This software is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the file &quot;<i>license.terms</i>&quot; for more details.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>smtpd</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>rfc 2821, rfc 821, services, smtp, smtpd, socket, vwait</p> <h2>CATEGORY</h2>
<p>Networking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) Pat Thoyts &lt;patthoyts@users.sourceforge.net&gt;
</pre>
