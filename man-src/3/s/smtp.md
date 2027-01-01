---
title: "smtp(3)"
name: "smtp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smtp/"
description: "smtp – Client-side tcl implementation of the smtp protocol"
---

<p>smtp – Client-side tcl implementation of the smtp protocol</p> <h2>SYNOPSIS</h2>
<p>package require Tcl</p><p>package require mime ?1.5.4?</p><p>package require smtp ?1.5.2?</p><p>::smtp::sendmessage token option...</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>smtp</b> library package provides the client side of the Simple Mail Transfer Protocol (SMTP) (1) (2).</p>
<dl> 
<dt><b>::smtp::sendmessage</b> <i>token</i> <i>option</i>...</dt> 
<dd>This command sends the MIME part (see package <b>mime</b>) represented by <i>token</i> to an SMTP server. <i>options</i> is a list of options and their associated values. The recognized options are:</dd>
</dl> <dl> 
<dt><b>-servers</b></dt> 
<dd>A list of SMTP servers. The default is <b>localhost</b>. <p>If multiple servers are specified they are tried in sequence. Note that the <b>-ports</b> are iterated over in tandem with the servers. If there are not enough ports for the number of servers the default port (see below) is used. If there are more ports than servers the superfluous ports are ignored.</p> </dd> 
<dt><b>-ports</b></dt> 
<dd>A list of SMTP ports. The default is <b>25</b>. <p>See option <b>-servers</b> above regardig the behaviour for then multiple servers and ports are specified.</p> </dd> 
<dt><b>-client</b></dt> 
<dd>The name to use as our hostname when connecting to the server. By default this is either localhost if one of the servers is localhost, or is set to the string returned by <b>info hostname</b>.</dd> 
<dt><b>-queue</b></dt> 
<dd>Indicates that the SMTP server should be asked to queue the message for later processing. A boolean value.</dd> 
<dt><b>-atleastone</b></dt> 
<dd>Indicates that the SMTP server must find at least one recipient acceptable for the message to be sent. A boolean value.</dd> 
<dt><b>-originator</b></dt> 
<dd>A string containing an 822-style address specification. If present the header isn't examined for an originator address.</dd> 
<dt><b>-recipients</b></dt> 
<dd>A string containing one or more 822-style address specifications. If present the header isn't examined for recipient addresses). If the string contains more than one address they will be separated by commas.</dd> 
<dt><b>-header</b></dt> 
<dd>A list containing two elements, an smtp header and its associated value (the -header option may occur zero or more times).</dd> 
<dt><b>-usetls</b></dt> 
<dd>This package supports the RFC 3207 TLS extension (3) by default provided the tls package is available. You can turn this off with this boolean option.</dd> 
<dt><b>-tlsimport</b></dt> 
<dd>This boolean flag is <b>false</b> by default. When this flag is set the package will import TLS on a sucessfully opened channel. This is needed for connections using native TLS negotiation instead of <b>STARTTLS</b>. The <b>tls</b> package is automatically required when needed.</dd> 
<dt><b>-tlspolicy</b></dt> 
<dd>This option lets you specify a command to be called if an error occurs during TLS setup. The command is called with the SMTP code and diagnostic message appended. The command should return 'secure' or 'insecure' where insecure will cause the package to continue on the unencrypted channel. Returning 'secure' will cause the socket to be closed and the next server in the <b>-servers</b> list to be tried.</dd> 
<dt><b>-username</b></dt> 
 
<dt><b>-password</b></dt> 
<dd>If your SMTP server requires authentication (RFC 2554 (4)) before accepting mail you can use <b>-username</b> and <b>-password</b> to provide your authentication details to the server. Currently this package supports DIGEST-MD5, CRAM-MD5, LOGIN and PLAIN authentication methods. The most secure method will be tried first and each method tried in turn until we are either authorized or we run out of methods. Note that if the server permits a TLS connection, then the authorization will occur after we begin using the secure channel. <p>Please also read the section on <b>Authentication</b>, it details the necessary prequisites, i.e. packages needed to support these options and authentication.</p> </dd>
</dl> <p>If the <b>-originator</b> option is not present, the originator address is taken from <b>From</b> (or <b>Resent-From</b>); similarly, if the <b>-recipients</b> option is not present, recipient addresses are taken from <b>To</b>, <b>cc</b>, and <b>Bcc</b> (or <b>Resent-To</b>, and so on). Note that the header key/values supplied by the <b>-header</b> option (not those present in the MIME part) are consulted. Regardless, header key/values are added to the outgoing message as necessary to ensure that a valid 822-style message is sent.</p>
<p>The command returns a list indicating which recipients were unacceptable to the SMTP server. Each element of the list is another list, containing the address, an SMTP error code, and a textual diagnostic. Depending on the <b>-atleastone</b> option and the intended recipients, a non-empty list may still indicate that the message was accepted by the server.</p> <h2>AUTHENTICATION</h2>
<p>Beware. SMTP authentication uses <b>SASL</b>. I.e. if the user has to authenticate a connection, i.e. use the options <b>-user</b> and <b>-password</b> (see above) it is necessary to have the <b>sasl</b> package available so that <b>smtp</b> can load it.</p>
<p>This is a soft dependency because not everybody requires authentication, and <b>sasl</b> depends on a lot of the cryptographic (secure) hashes, i.e. all of <b>md5</b>, <b>otp</b>, <b>md4</b>, <b>sha1</b>, and <b>ripemd160</b>.</p> <h2>EXAMPLE</h2> <pre>proc send_simple_message {recipient email_server subject body} {
    package require smtp
    package require mime
    set token [mime::initialize -canonical text/plain \
	-string $body]
    mime::setheader $token Subject $subject
    smtp::sendmessage $token \
	-recipients $recipient -servers $email_server
    mime::finalize $token
}
send_simple_message someone@somewhere.com localhost \
    &quot;This is the subject.&quot; &quot;This is the message.&quot;
</pre> <h2>TLS SECURITY CONSIDERATIONS</h2>
<p>This package uses the <b>TLS</b> package to handle the security for <b>https</b> urls and other socket connections.</p>
<p>Policy decisions like the set of protocols to support and what ciphers to use are not the responsibility of <b>TLS</b>, nor of this package itself however. Such decisions are the responsibility of whichever application is using the package, and are likely influenced by the set of servers the application will talk to as well.</p>
<p>For example, in light of the recent <i>POODLE attack</i> [http://googleonlinesecurity.blogspot.co.uk/2014/10/this-poodle-bites-exploiting-ssl-30.html] discovered by Google many servers will disable support for the SSLv3 protocol. To handle this change the applications using <b>TLS</b> must be patched, and not this package, nor <b>TLS</b> itself. Such a patch may be as simple as generally activating <b>tls1</b> support, as shown in the example below.</p> <pre>    package require tls
    tls::init -tls1 1 ;# forcibly activate support for the TLS1 protocol
    ... your own application code ...
</pre> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd>Jonathan B. Postel, &quot;SIMPLE MAIL TRANSFER PROTOCOL&quot;, RFC 821, August 1982. (<i>http://www.rfc-editor.org/rfc/rfc821.txt</i>)</dd> 
<dt>[2]</dt> 
<dd>J. Klensin, &quot;Simple Mail Transfer Protocol&quot;, RFC 2821, April 2001. (<i>http://www.rfc-editor.org/rfc/rfc2821.txt</i>)</dd> 
<dt>[3]</dt> 
<dd>P. Hoffman, &quot;SMTP Service Extension for Secure SMTP over Transport Layer Security&quot;, RFC 3207, February 2002. (<i>http://www.rfc-editor.org/rfc/rfc3207.txt</i>)</dd> 
<dt>[4]</dt> 
<dd>J. Myers, &quot;SMTP Service Extension for Authentication&quot;, RFC 2554, March 1999. (<i>http://www.rfc-editor.org/rfc/rfc2554.txt</i>)</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>smtp</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>ftp, http, mime, pop3</p> <h2>KEYWORDS</h2>
<p>email, internet, mail, mime, net, rfc 2554, rfc 2821, rfc 3207, rfc 821, rfc 822, smtp, tls</p> <h2>CATEGORY</h2>
<p>Networking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 1999-2000 Marshall T. Rose and others
</pre>
