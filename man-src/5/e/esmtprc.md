---
title: "esmtprc(5)"
name: "esmtprc"
section: "5"
letter: "e"
url: "/docs/linux/man/5-esmtprc/"
description: "esmtprc – esmtp configuration file."
---

<p>esmtprc – <b>esmtp</b> configuration file.</p>
 <h2>DESCRIPTION</h2>
<p>A <b>esmtp</b> configuration file consists of several options. The options format is:</p>

<pre>    <i>keyword</i>=<i>value</i></pre>
<p>The equal sign is optional and can be replaced by whitespace. The <i>value</i> may be enclosed in simple or double quotes, in which case special characters can be escaped as in normal C strings.</p>
<p>Comments are delimited by the '#' character up to the newline character.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>hostname</b></dt> 
<dd>Set SMTP host and service (port). <p>The format is:</p>  <pre>    host.example.org[:<i>service</i>]</pre> <p>With no whitespace surrounding the colon if service is specified. <i>service</i> may be a name from /etc/services or a decimal port number. If not specified the port defaults to 587.</p> <p>Note (from <b>libESMTP</b> documentation): the default port number is set to 587 since this is the port that should be used for mail submission, see RFC 2476. By choosing this default now, the API does not change behavior unexpectedly in the future as use of the new standard becomes commonplace. The host-port notation simplifies things for the application, the user can type &quot;localhost:smtp&quot; or &quot;localhost:25&quot; where the application expects a host name.</p>  </dd> 
<dt><b>username</b></dt> 
<dd>Set the username for authentication with the SMTP server. <p>Do NOT set the username and password in the system configuration file unless you are the only user of this machine. <b>Esmtp</b> is not run with suid privileges therefore the system configuration file must be readable by everyone. If your SMTP server requires authentication and you are not the only user then specify your personal SMTP account details in the user configuration file.</p>  </dd> 
<dt><b>password</b></dt> 
<dd>Set the password for authentication with the SMTP server.  </dd> 
<dt><b>starttls</b></dt> 
<dd>Whether to use the StartTLS extension. <p>It can be one of <b>enabled</b>, <b>disabled</b> or <b>required</b>. It defaults to <b>disabled</b>.</p>  </dd> 
<dt><b>certificate_passphrase</b></dt> 
<dd>Set the certificate passphrase for the StartTLS extension.  </dd> 
<dt><b>helo</b></dt> 
<dd>Set the hostname to identify as when sending HELO or EHLO commands. (This is a per identity option, as it should be the name you are seen as from the connected host, which may vary with host to host due to NAT or different naming schemes).  </dd> 
<dt><b>qualifydomain</b></dt> 
<dd>Make all local addresses to remote ones by adding @ and this name.  </dd> 
<dt><b>force sender</b></dt> 
<dd>Set a &quot;Sender:&quot; header and ignore those in the message. &quot;%u&quot; will be replaced with the username. &quot;%%&quot; by &quot;%&quot;.  </dd> 
<dt><b>force reverse_path</b></dt> 
<dd>Set the envelope from address. The address given to -f will only be used as &quot;From:&quot; when the message contains none. &quot;%u&quot; will be replaced with the username. &quot;%%&quot; by &quot;%&quot;.  </dd> 
<dt><b>message_id</b></dt> 
<dd>Whether to set the Message-ID field of the message before sending. Normally the receiving MTA sets the Message-ID if missing, so you can turn this off if your sending host does not have a fully qualified domain name. <p>Allowed values are either <b>enabled</b> or <b>disabled</b>. It defaults to <b>enabled</b></p>  </dd> 
<dt><b>preconnect</b></dt> 
<dd>Shell command to execute prior to opening an SMTP connection. <p>This may be useful in conjunction with application-level transports (e.g. <b>ssh</b> with its port-forwarding functionality) to secure the SMTP connection. <b>Esmtp</b> will wait for the command to exit before proceeding. If the command returns a non-zero status, delivery will be aborted.</p>  </dd> 
<dt><b>identity</b></dt> 
<dd>Define an identity. <p>An identity is a set of options associated with a given address. For example:</p>  <pre>    identity = myself@somewhere.com
        hostname = smtp.somewhere.com:25
        username = &quot;myself&quot;
        password = &quot;secret&quot;</pre> <p>Identities are be selected by the address specified in the <b>-f</b> flag. You can have as many you like.</p> <p>The options in the global section (up to the first <b>identity</b> option) constitute the default identity. If no options in the global section are given then the first defined identity is taken as the default one.</p> <p>Note that the default identity settings are not shared by the other identities. Everything (username, password, etc.) must be specified for every identity even if they don't differ from the default identity.</p>  </dd> 
<dt><b>mda</b></dt> 
<dd>Set the Mail Delivery Agent (MDA). <p><b>Esmtp</b> relies upon a MDA for local mail delivery, i.e., addresses without a '@' character. A non-zero error status tells <b>esmtp</b> that delivery failed.</p> <p>The local delivery addresses will be inserted into the MDA command wherever you place a %T. The mail message's <b>From</b> address will be inserted where you place an %F.</p> <p>Some common MDAs are &quot;/usr/bin/procmail -d %T&quot;, &quot;/usr/bin/deliver&quot; and &quot;/usr/lib/mail.local %T&quot;.</p>  </dd> 
<dt><b>force_mda</b></dt> 
<dd>Force mail to be delivered by the MDA. <p>When set, any mail from anywhere to anywhere will instead be delivered to the value of force_mda. It will also only be delivered locally, via the mda. This will let you have a very minimal mail set-up, which can ONLY handle local mail.</p> <p>For example:</p>  <pre>    mda = &quot;procmail -d %T&quot;
    force_mda = &quot;<i>someuser</i>&quot;</pre>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-esmtp/">esmtp</a>(1)</p>
 <h2>AUTHOR</h2>
<p>José Fonseca</p>
