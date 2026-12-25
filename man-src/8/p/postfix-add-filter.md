---
title: "postfix-add-filter(8)"
name: "postfix-add-filter"
section: "8"
letter: "p"
url: "/docs/linux/man/8-postfix-add-filter/"
description: "postfix-add-filter – add filter service to Postfix master.cf"
---

<p>postfix-add-filter – add filter service to Postfix master.cf</p> <h2>SYNOPSIS</h2>
<pre><code>postfix-add-filter [smtp service name...] [smtpd port...]</code></pre><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/8-postfix-add-filter/">postfix-add-filter</a></b>(8) command adds an smtp service named <i>smtp service name</i> and an smtpd server listening on <i>smtpd port</i> to /etc/postfix/master.cf to facilitate integration of SMTP filters such as amavisd-new or clamsmtp. The configuration is based on the upstream recommendations for amavisd-new 2.6.0. Administrators should verify it is appropriate for their requirements.</p>
<p>The original file is copied prior to modification and left in /etc/postfix to make it possible to revert changes easily.</p>
<p>Available in the Debian package for Postfix version 2.5.3 and later.</p>
 <h2>DIAGNOSTICS</h2><p>If the given <i>smtp service name</i> or <i>smtpd port</i> already appear in the master.cf, a message will be printed to standard out and master.cf will not be modified.</p>
 <h2>ENVIRONMENT</h2>
<pre></pre>
<dl> 
<dt><b>MAIL_CONFIG</b></dt> 
<dd>Directory with Postfix configuration files. <p>The <b><a href="/docs/linux/man/8-postfix-add-filter/">postfix-add-filter</a></b>(8) command should use this, but it currently doesn't. It is hard coded to /etc/postfix. This should be changed.</p> </dd>
</dl> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>None</p> <h2>FILES</h2>
<pre>/etc/postfix/master.cf</pre> <h2>SEE ALSO</h2>
<pre>postconf(5), Postfix configuration</pre> <h2>LICENSE</h2>
<pre></pre>
<p>This software is licensed under the MIT open source license.</p> <h2>AUTHOR(S)</h2>
<pre>Scott Kitterman
&lt;scott@kitterman.com&gt;</pre>
