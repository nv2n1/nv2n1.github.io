---
title: "sendmailconfig(8)"
name: "sendmailconfig"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sendmailconfig/"
description: "sendmailconfig – configure sendmail for Debian systems"
---

<p>sendmailconfig – configure sendmail for Debian systems</p> <h2>SYNOPSIS</h2>
<pre><code>sendmailconfig [--no-reload]</code></pre><h2>DESCRIPTION</h2>
<p><b>sendmailconfig</b> is used to simplify the configuration of sendmail(8) for use on Debian systems.</p>
<p>In the simplest case, you may run this program to (re)configure sendmail for your Debian system at any time. It will modify the file /etc/mail/sendmail.mc in order to create a working sendmail configuration which will be written to the file /etc/mail/sendmail.cf.</p>
<p>For advanced configurations, you can modify the sendmail.mc file before generating sendmail.cf. Future invocations of <b>sendmailconfig</b> will preserve these changes provided they are made at the end of the file.</p>
<p>Normally <b>sendmailconfig</b> will ask if you want to reload sendmail after making changes to its configuration. The --no-reload option will avoid this question.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/mail/sendmail.mc</dt> 
<dd>sendmail m4 input to generate sendmail.cf</dd> 
<dt>/etc/mail/sendmail.cf</dt> 
<dd>actual sendmail configuration file</dd> 
<dt>/etc/mail/sendmail.cw</dt> 
<dd>names for which we will accept mail in the standard configuration</dd> 
<dt>/etc/mail/sendmail.ct</dt> 
<dd>names of trusted users in the standard configuration</dd>
</dl> <h2>SEE ALSO</h2>
<p>sendmail(8)</p> <h2>AUTHOR</h2>
<p>Robert Leslie &lt;rob@mars.org&gt;</p>
