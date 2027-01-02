---
title: "Mail::MtPolicyd::Plugin::Honeypot(3)"
name: "mail-mtpolicyd-plugin-honeypot"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-honeypot/"
description: "Mail::MtPolicyd::Plugin::Honeypot – mtpolicyd plugin for creating an honeypot"
---

<p>Mail::MtPolicyd::Plugin::Honeypot – mtpolicyd plugin for creating an honeypot</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>The Honeypot plugin creates an honeypot to trap IPs sending to unused recipient addresses.</p>
<p>The plugin requires that you define unused recipient addresses as honeypots. These addresses can be specified by the recipients and recipients_re parameters.</p>
<p>Each time an IP tries to send an mail to one of these honeypots the message will be reject if mode is 'reject' and an scoring is applied. The IP is also added to a temporary IP blacklist till an timeout is reached (parameter expire). All IPs on this blacklist will also be rejected if mode is 'reject' and scoring is applied.</p> <h2>EXAMPLE</h2>
<pre>  &lt;Plugin honeypot&gt;
    module = &quot;Honeypot&quot;
    recipients = &quot;bob@company.com,joe@company.com&quot;
    recipients_re = &quot;^(tic|tric|trac)@(gmail|googlemail)\.de$&quot;
  &lt;/Plugin&gt;
</pre> <h2>PARAMETERS</h2>
<dl> 
<dt>(uc_)enabled (default: on)</dt> 
<dd>Enable/disable this check.</dd> 
<dt>score (default: empty)</dt> 
<dd>Apply an score to this message if it is send to an honeypot address or it has been added to the honeypot before by sending an mail to an honeypot.</dd> 
<dt>mode (default: reject)</dt> 
<dd>The default is to return an reject. <p>Change to 'passive' if you just want scoring.</p> </dd> 
<dt>recipients (default: '')</dt> 
<dd>A comma separated list of recipients to use as honeypots.</dd> 
<dt>recipients_re (default: '')</dt> 
<dd>A comma separated list of regular expression to match against the recipient to use them as honeypots.</dd> 
<dt>reject_message (default: 'trapped by honeypod')</dt> 
<dd>A string to return with the reject action.</dd> 
<dt>expire (default: 7200 (2h))</dt> 
<dd>Time in seconds till the client_ip is removed from the honeypot.</dd> 
<dt>Plugin (default: empty)</dt> 
<dd>Execute this plugins when the condition matched.</dd>
</dl> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
