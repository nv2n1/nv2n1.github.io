---
title: "Mail::MtPolicyd::Plugin::Accounting(3)"
name: "mail-mtpolicyd-plugin-accounting"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-accounting/"
description: "Mail::MtPolicyd::Plugin::Accounting – mtpolicyd plugin for accounting in sql tables"
---

<p>Mail::MtPolicyd::Plugin::Accounting – mtpolicyd plugin for accounting in sql tables</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>SYNOPSIS</h2>
<pre><code>  &lt;Plugin acct-clients&gt;
    module = "Accounting"
    # per ip and user
    fields = "client_address,sasl_username"
    # statistics per month
    time_pattern = "%Y-%m"
    table_prefix = "acct_"
  &lt;/Plugin&gt;</code></pre><p>This will create a table acct_client_address and a table acct_sasl_username.</p><p>If a request is received containing the field the plugin will update the row in the fields table. The key is the fields value(ip or username) and the time string build from the time_pattern.</p><p>For each key the following counters are stored:</p><pre><code>  * count
  * count_rcpt (count per recipient)
  * size
  * size_rcpt  (size * recipients)</code></pre><p>The resulting tables will look like:</p><pre><code>  mysql&gt; select * from acct_client_address;
  +----+--------------+---------+-------+------------+--------+-----------+
  | id | key          | time    | count | count_rcpt | size   | size_rcpt |
  +----+--------------+---------+-------+------------+--------+-----------+
  |  1 | 192.168.0.1  | 2014-12 |    11 |         11 | 147081 |    147081 |
  |  2 | 192.168.1.1  | 2014-12 |     1 |          1 |  13371 |     13371 |
  | 12 | 192.168.2.1  | 2014-12 |    10 |        100 | 133710 |   1337100 |
  ...</code></pre><h3>PARAMETERS</h3><p>The module takes the following parameters:</p><dl> 
<dt>(uc_)enabled (default: on)</dt> 
<dd>Enable/disable this check.</dd> 
<dt>fields (required)</dt> 
<dd>A comma separated list of fields used for accounting. <p>For each field a table will be created.</p> <p>For a list of available fields see postfix documentation:</p> <p>http://www.postfix.org/SMTPD_POLICY_README.html</p> </dd> 
<dt>time_pattern (default: &quot;%Y-%m&quot;)</dt> 
<dd>A format string for building the time key used to store counters. <p>Default is to build counters on a monthly base.</p> <p>For example use:</p>  <pre>  * &quot;%Y-%W&quot; for weekly
  * &quot;%Y-%m-%d&quot; for daily
    </pre> <p>See &quot;man date&quot; for format string sequences.</p> </dd> 
<dt>table_prefix (default: &quot;acct_&quot;)</dt> 
<dd>A prefix to add to every table. <p>The table name will be the prefix + field_name.</p> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This plugin can be used to do accounting based on request fields.</p> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
