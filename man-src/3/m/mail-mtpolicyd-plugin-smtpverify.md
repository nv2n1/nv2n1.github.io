---
title: "Mail::MtPolicyd::Plugin::SMTPVerify(3)"
name: "mail-mtpolicyd-plugin-smtpverify"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-smtpverify/"
description: "Mail::MtPolicyd::Plugin::SMTPVerify – mtpolicyd plugin for remote SMTP address checks"
---

<p>Mail::MtPolicyd::Plugin::SMTPVerify – mtpolicyd plugin for remote SMTP address checks</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>This plugin can be used to do remote SMTP verification of addresses.</p> <h2>Example</h2>
<p>To check if the recipient exists on a internal relay and mailbox is able to receive a message of this size:</p>

<pre>  &lt;Plugin smtp-rcpt-check&gt;
    module = &quot;SMTPVerify&quot;
    
    host = &quot;mail.company.internal&quot;
    sender_field = &quot;sender&quot;
    recipient_field = &quot;recipient&quot;
    # send SIZE to check quota
    size_field = &quot;size&quot;
    temp_fail_action = &quot;defer %MSG%&quot;
    perm_fail_action = &quot;reject %MSG%&quot;
  &lt;/Plugin&gt;
</pre>
<p>Do some very strict checks on sender address:</p>

<pre>  &lt;Plugin sender-sender-check&gt;
    module = &quot;SMTPVerify&quot;
    # use a verifiable address in MAIL FROM:
    sender = &quot;horst@mydomain.tld&quot;
    recipient_field = &quot;sender&quot;
    no_starttls_action = &quot;reject sender address does not support STARTTLS&quot;
    temp_fail_action = &quot;defer sender address failed verification: %MSG%&quot;
    perm_fail_action = &quot;reject sender address does not accept mail: %MSG%&quot;
  &lt;/Plugin&gt;
</pre>
<p>Or do advanced checking of sender address and apply a score:</p>

<pre>  &lt;Plugin sender-sender-check&gt;
    module = &quot;SMTPVerify&quot;
    # use a verifiable address in MAIL FROM:
    sender = &quot;horst@mydomain.tld&quot;
    recipient_field = &quot;sender&quot;
    check_tlsa = &quot;on&quot;
    check_openpgp = &quot;on&quot;
    temp_fail_score = &quot;1&quot;
    perm_fail_score = &quot;3&quot;
    has_starttls_score = &quot;-1&quot;
    no_starttls_score = &quot;5&quot;
    has_tlsa_score = &quot;-3&quot;
    has_openpgp_score = &quot;-3&quot;
  &lt;/Plugin&gt;
</pre>
<p>Based on the score you can later apply greylisting or other actions.</p> <h2>Configuration</h2> <h3>Parameters</h3>
<p>The module takes the following parameters:</p>
<dl> 
<dt>(uc_)enabled (default: on)</dt> 
<dd>Enable/disable this check.</dd> 
<dt>host (default: empty)</dt> 
<dd>If defined this host will be used for checks instead of a MX.</dd> 
<dt>port (default: 25)</dt> 
<dd>Port to use for connection.</dd> 
<dt>check_tlsa (default: off)</dt> 
<dd>Set to 'on' to enable check if an TLSA record for the MX exists. <p>This requires that your DNS resolver returns the AD flag for DNSSEC secured records.</p> </dd> 
<dt>check_openpgp (default: off)</dt> 
<dd>Set to 'on' to enable check if an OPENPGPKEY records for the recipients exists.</dd> 
<dt>sender_field (default: recipient)</dt> 
<dd>Field to take the MAIL FROM address from.</dd> 
<dt>sender (default: empty)</dt> 
<dd>If set use this fixed sender in MAIL FROM instead of sender_field.</dd> 
<dt>recipient_field (default: sender)</dt> 
<dd>Field to take the RCPT TO address from.</dd> 
<dt>size_field (default: size)</dt> 
<dd>Field to take the message SIZE from.</dd> 
<dt>perm_fail_action (default: empty)</dt> 
<dd>Action to return if the remote server returned an permanent error for this recipient. <p>The string &quot;%MSG%&quot; will be replaced by the smtp message:</p>  <pre>  perm_fail_action = &quot;reject %MSG%&quot;
    </pre> </dd> 
<dt>temp_fail_action (default: empty)</dt> 
<dd>Like perm_fail_action but this message is returned when an temporary error is returned by the remote smtp server.  <pre>  temp_fail_action = &quot;defer %MSG%&quot;
    </pre> </dd> 
<dt>perm_fail_score (default: empty)</dt> 
<dd>Score to apply when a permanent error is returned for this recipient.</dd> 
<dt>temp_fail_score (default: empty)</dt> 
<dd>Score to apply when a temporary error is returned for this recipient.</dd> 
<dt>has_starttls_score (default: emtpy)</dt> 
 
<dt>no_starttls_score (default: emtpy)</dt> 
<dd>Score to apply when the smtp server of the recipient announces support for STARTTLS extension.</dd> 
<dt>has_tlsa_score (default: empty)</dt> 
 
<dt>no_tlsa_score (default: empty)</dt> 
<dd>Score to apply when there is a TLSA or no TLSA record for the remote SMTP server.</dd> 
<dt>has_openpgp_score (default: empty)</dt> 
 
<dt>no_openpgp_score (default: empty)</dt> 
<dd>Score to apply when a OPENPGPKEY record for the recipient exists or not exists.</dd>
</dl> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
