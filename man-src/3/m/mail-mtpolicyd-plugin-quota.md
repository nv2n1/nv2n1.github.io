---
title: "Mail::MtPolicyd::Plugin::Quota(3)"
name: "mail-mtpolicyd-plugin-quota"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-quota/"
description: "Mail::MtPolicyd::Plugin::Quota – mtpolicyd plugin for accounting in sql tables"
---

<p>Mail::MtPolicyd::Plugin::Quota – mtpolicyd plugin for accounting in sql tables</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>This plugin can be used to do accounting based on request fields.</p> <h2>Example</h2>
<pre>  &lt;Plugin quota-clients&gt;
    module = &quot;Quota&quot;
    table_prefix = &quot;acct_&quot;
    # per month
    time_pattern = &quot;%Y-%m&quot;
    # per ip
    field = &quot;client_address&quot;
    # allow 1000 mails
    metric = &quot;count&quot;
    threshold = 1000
    action = &quot;defer you exceeded your monthly limit, please insert coin&quot;
  &lt;/Plugin&gt;
</pre> <h2>Configuration</h2> <h3>Parameters</h3>
<p>The module takes the following parameters:</p>
<dl> 
<dt>(uc_)enabled (default: on)</dt> 
<dd>Enable/disable this check.</dd> 
<dt>(uc_)field (required)</dt> 
<dd>The field used for accounting/quota.</dd> 
<dt>(uc_)metric (required)</dt> 
<dd>The metric on which the quota should be based. <p>The Accounting module stores the following metrics:</p> </dd>
</dl> <dl> 
<dt>count</dt> 
<dd>Number of mails recivied.</dd> 
<dt>count_rcpt</dt> 
<dd>Number of mails recivied multiplied with number of recipients.</dd> 
<dt>size</dt> 
<dd>Size of mails recivied.</dd> 
<dt>size_rcpt</dt> 
<dd>Size of mails recivied multiplied with number of recipients.</dd>
</dl> 
<dl> 
<dt>time_pattern (default: &quot;%Y-%m&quot;)</dt> 
<dd>A format string for building the time key used to store counters. <p>Default is to build counters on a monthly base.</p> <p>For example use:</p>  <pre>  * &quot;%Y-%W&quot; for weekly
  * &quot;%Y-%m-%d&quot; for daily
    </pre> <p>See &quot;man date&quot; for format string sequences.</p> <p>You must use the same time_pattern as used in for the Accounting module.</p> </dd> 
<dt>threshold (required)</dt> 
<dd>The quota limit.</dd> 
<dt>action (default: defer smtp traffic quota has been exceeded)</dt> 
<dd>The action to return when the quota limit has been reached.</dd> 
<dt>table_prefix (default: &quot;acct_&quot;)</dt> 
<dd>A prefix to add to every table. <p>The table name will be the prefix + field_name.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
