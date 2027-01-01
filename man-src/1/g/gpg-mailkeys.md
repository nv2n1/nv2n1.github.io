---
title: "gpg-mailkeys(1)"
name: "gpg-mailkeys"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpg-mailkeys/"
description: "gpg-mailkeys – sends emails containing keys to their owners"
---

<p><b>gpg-mailkeys</b> - sends emails containing keys to their owners</p> <h2>SYNOPSIS</h2>
<pre><code>gpg-mailkeys id...</code></pre><h2>DESCRIPTION</h2>
<p><b>gpg-mailkeys</b> sends the owners of the keys listed on the command line a mail each, containing their public key. After signing, you can use this tool to send everyone the new signatures they just got.</p>
<p>If you're interested in encrypting the signature before it's sent, in order to verify that the associated address actually belongs to the key owner, you should check out <b>caff</b></p> <h2>OPTIONS</h2>
<p>None</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>NAME</i></dt> 
<dd>Set the name to use when sending messages</dd> 
<dt><i>EMAIL</i></dt> 
<dd>Set the email address to use when sending messages</dd> 
<dt><i>SUBJECT</i></dt> 
<dd>Set the subject of the messages you send</dd> 
<dt><i>TEXT</i></dt> 
<dd>Set the body text of the messages</dd> 
<dt><i>SENDMAIL</i></dt> 
<dd>Set the path to sendmail. Default: /usr/sbin/sendmail</dd> 
<dt><i>SENDMAIL_ARGS</i></dt> 
<dd>Set arguments to pass to $SENDMAIL. This can be useful to set credentials in order to authenticate to an smtp server when using ssmtp for example.</dd> 
<dt><i>HOME</i></dt> 
<dd>Set the default home directory.</dd> 
<dt><i>GNUPGBIN</i></dt> 
<dd>Set the gpg binary. Default: &quot;gpg&quot;.</dd> 
<dt><i>GNUPGHOME</i></dt> 
<dd>Set the default working directory for gpg. Default: &quot;~/.gnupg&quot;.  </dd>
</dl> <h2>FILES</h2>
<p>The behavior of <b>gpg-mailkeys</b> can be updated through some files available in the user home directory.</p>
<p>Thus, <b>~/.gpg-mailkeysrc</b> allows the user to overwrite the default value for the above environment variables, and any text in <b>~/.signature</b> will be appended to the end of the body text of the message.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1),<b>caff</b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Simon Richter &lt;sjr@debian.org&gt;.</p>
