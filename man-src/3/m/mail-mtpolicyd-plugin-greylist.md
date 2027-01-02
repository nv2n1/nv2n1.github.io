---
title: "Mail::MtPolicyd::Plugin::Greylist(3)"
name: "mail-mtpolicyd-plugin-greylist"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-greylist/"
description: "Mail::MtPolicyd::Plugin::Greylist – This plugin implements a greylisting mechanism with an auto whitelist."
---

<p>Mail::MtPolicyd::Plugin::Greylist – This plugin implements a greylisting mechanism with an auto whitelist.</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>This plugin implements a greylisting mechanism with an auto whitelist.</p>
<p>If a client connects it will return an defer and create a greylisting &quot;ticket&quot; for the combination of the address of the sender, the senders address and the recipient address. The ticket will be stored in memcached and will contain the time when the client was seen for the first time. The ticket will expire after the max_retry_wait timeout.</p>
<p>The client will be deferred until the min_retry_wait timeout has been reached. Only in the time between the min_retry_wait and max_retry_wait the request will pass the greylisting test.</p>
<p>When the auto-whitelist is enabled (default) a record for every client which passes the greylisting test will be stored in the autowl_table. The table is based on the combination of the sender domain and client_address. If a client passed the test at least autowl_threshold (default 3) times the greylisting test will be skipped. Additional an last_seen time stamp is stored in the record and records which are older then the autowl_expire_days will expire.</p>
<p>Please note the greylisting is done on a triplet based on the</p>

<pre>  client_address + sender + recipient
</pre>
<p>The auto-white list is based on the</p>

<pre>  client_address + sender_domain
</pre> <h2>PARAMETERS</h2>
<dl> 
<dt>(uc_)enabled (default: on)</dt> 
<dd>Enable/disable this check.</dd> 
<dt>score (default: empty)</dt> 
<dd>Apply an score to this message if it _passed_ the greylisting test. In most cases you want to assign a negative score. (eg. -10)</dd> 
<dt>mode (default: passive)</dt> 
<dd>The default is to return no action if the client passed the greylisting test and continue. <p>You can set this 'accept' or 'dunno' if you want skip further checks.</p> </dd> 
<dt>defer_message (default: defer greylisting is active)</dt> 
<dd>This action is returned to the MTA if a message is deferred. <p>If a client retries too fast the time left till min_retry_wait is reach will be appended to the string.</p> </dd> 
<dt>min_retry_wait (default: 300 (5m))</dt> 
<dd>A client will have to wait at least for this timeout. (in seconds)</dd> 
<dt>max_retry_wait (default: 7200 (2h))</dt> 
<dd>A client must retry to deliver the message before this timeout. (in seconds)</dd> 
<dt>use_autowl (default: 1)</dt> 
<dd>Could be used to disable the use of the auto-whitelist.</dd> 
<dt>autowl_threshold (default: 3)</dt> 
<dd>How often a client/sender_domain pair must pass the check before it is whitelisted.</dd> 
<dt>autowl_expire_days (default: 60)</dt> 
<dd>After how many days an auto-whitelist entry will expire if no client with this client/sender pair is seen.</dd> 
<dt>autowl_table (default: autowl)</dt> 
<dd>The name of the table to use. <p>The database handle specified in the global configuration will be used. (see man mtpolicyd)</p> </dd> 
<dt>query_autowl, create_ticket (default: 1)</dt> 
<dd>This options could be used to disable the creation of a new ticket or to query the autowl. <p>This can be used to catch early retries at the begin of your configuration before more expensive checks are processed.</p> <p>Example:</p>  <pre>  &lt;Plugin greylist&gt;
    module = &quot;Greylist&quot;
    score = -5
    mode = &quot;passive&quot;
    create_ticket = 0
    query_autowl = 0
  &lt;/Plugin&gt;
  # ... a lot of RBL checks, etc...
  &lt;Plugin ScoreGreylist&gt;
    module = &quot;ScoreAction&quot;
    threshold = 5
    &lt;Plugin greylist&gt;
      module = &quot;Greylist&quot;
      score = -5
      mode = &quot;passive&quot;
    &lt;/Plugin&gt;
  &lt;/Plugin&gt;
    </pre> <p>This will prevent early retries from running thru all checks.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
