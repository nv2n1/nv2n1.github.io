---
title: "Mail::MtPolicyd::Cookbook::HowtoAccountingQuota(3)"
name: "mail-mtpolicyd-cookbook-howtoaccountingquota"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-cookbook-howtoaccountingquota/"
description: "Mail::MtPolicyd::Cookbook::HowtoAccountingQuota – How to setup smtp level accounting and quotas"
---

<p>Mail::MtPolicyd::Cookbook::HowtoAccountingQuota – How to setup smtp level accounting and quotas</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>SMTP level accounting and quotas with mtpolicyd</h2>
<p>The mtpolicyd could be used to implement a smtp level accounting and quota system.</p>
<p>This guide explains how to setup accounting and quotas based on the sender ip on a monthly base and configurable quota limits.</p>
<p>The how to expects that mtpolicyd is already installed, working and assumes a MySQL database is used to hold accounting data and quota configuration.</p> <h3>Set up Accounting</h3>
<p>The accounting and quota checks should be implemented in postfix smtpd_end_of_data_restrictions. If you're already using mtpolicyd for other check it may be necessary to setup a second virtual host for the accounting/quota configuration. Otherwise you can use the default port 12345 virual host.</p>
<p><i>Setup a second virtual host</i></p>
<p>First tell mtpolicyd to also listen on an addition port. In the global configuration add the new port to the port option:</p>

<pre>  port=&quot;127.0.0.1:12345,127.0.0.1:12346&quot;
</pre>
<p>Then add a new virtual host at the end of the configuration file:</p>

<pre>  &lt;VirtualHost 12346&gt;
    name=&quot;accounting&quot;
    # TODO: add plugins...
  &lt;/VirtualHost&gt;
</pre>
<p><i>Configure the Accounting plugin</i></p>
<p>Now add the Accounting plugin to your virtual host:</p>

<pre>  &lt;Plugin AcctIP&gt;
    module = &quot;Accounting&quot;
    fields = &quot;client_address&quot;
    # time_pattern = &quot;%Y-%m&quot;
    # table_prefix = &quot;acct_&quot;
  &lt;/Plugin&gt;
</pre>
<p>And the restart mtpolicyd to reload the configuration.</p>
<p>The plugin will create a table for every field listed in &quot;fields&quot;. By default the table prefix is acct_ so the table name will be acct_client_address in our example. The plugin will create a row within this table for every client_address and expanded time_pattern:</p>

<pre>  mysql&gt; select * from acct_client_address;
  +----+-------------------+---------+-------+------------+---------+-----------+
  | id | key               | time    | count | count_rcpt | size    | size_rcpt |
  +----+-------------------+---------+-------+------------+---------+-----------+
  |  1 | 2604:8d00:0:1::3  | 2015-01 |    18 |         18 |   95559 |     95559 |
  |  2 | 2604:8d00:0:1::4  | 2015-01 |    21 |         21 |   99818 |     99818 |
  ...
  +----+-------------------+---------+-------+------------+---------+-----------+
</pre>
<p><i>Activate the check in postfix</i></p>
<p>To active the check add the policyd to your smtpd_end_of_data_restrictions in main.cf:</p>

<pre>  smtpd_end_of_data_restrictions = check_policy_service inet:127.0.0.1:12346
</pre>
<p>If you have multiple smtpd process configured in a smtp-filter setup make sure only one smtpd is doing accounting/quota checks. Deactivate the restrictions by adding the following option the the re-inject smtpd processes in master.cf:</p>

<pre>  -o smtpd_end_of_data_restrictions=
</pre> <h3>Setup quota limits</h3>
<p>To limit the number of messages a client_address is allowed to send add the following Quota plugin to your virtual host configuration <b>before</b> the Accounting plugin:</p>

<pre>  &lt;Plugin QuotaIP&gt;
    module = &quot;Quota&quot;
    field = &quot;client_address&quot;
    metric = &quot;count&quot;
    threshold = 1000
    action = &quot;defer you exceeded your monthly limit, please insert coin&quot;
    # time_pattern = &quot;%Y-%m&quot;
    # table_prefix = &quot;acct_&quot;
  &lt;/Plugin&gt;
</pre> <h3>Using per client_address quota limits</h3>
<p>Create the following table structure in your MySQL database:</p>

<pre>  CREATE TABLE `relay_policies` (
    `id` int(11) NOT NULL auto_increment,
    `desc` VARCHAR(64) NOT NULL,
    `config` TEXT NOT NULL,
    PRIMARY KEY  (`id`)
  ) ENGINE=InnoDB;
  INSERT INTO relay_policies VALUES(1, 'standard relay host', '{&quot;quota_count&quot;:&quot;10000&quot;}');
  INSERT INTO relay_policies VALUES(2, 'premium relay host', '{&quot;quota_count&quot;:&quot;100000&quot;}');
  CREATE TABLE `relay_hosts` (
    `id` int(11) NOT NULL auto_increment,
    `client_address` VARCHAR(64) NOT NULL,
    `relay_policy` int(11) NOT NULL,
    PRIMARY KEY  (`id`),
    KEY `relay_policy` (`relay_policy`),
    CONSTRAINT `relay_hosts_ibfk_1` FOREIGN KEY (`relay_policy`) REFERENCES `relay_policies` (`id`)
  ) ENGINE=InnoDB;
  INSERT INTO relay_hosts VALUES(NULL, '2604:8d00:0:1::3', 1);
  INSERT INTO relay_hosts VALUES(NULL, '2604:8d00:0:1::4', 2);
</pre>
<p>You can use the following SELECT statement to retrieve the configuration for a relay_host:</p>

<pre>  mysql&gt; SELECT p.config FROM relay_policies p JOIN relay_hosts h ON (h.relay_policy = p.id) WHERE h.client_address = '2604:8d00:0:1::4';
  +--------------------------+
  | config                   |
  +--------------------------+
  | {&quot;quota_count&quot;:&quot;100000&quot;} |
  +--------------------------+
  1 row in set (0.00 sec)
</pre>
<p>To load the (JSON) configuration into the mtpolicyd session variables use the SqlUserConfig plugin and this SQL statement:</p>

<pre>  &lt;Plugin QuotaPolicyConfig&gt;
    module = &quot;SqlUserConfig&quot;
    sql_query = &quot;SELECT p.config FROM relay_policies p JOIN relay_hosts h ON (h.relay_policy = p.id) WHERE h.client_address=?&quot;
    field = &quot;client_address&quot;
  &lt;/Plugin&gt;
</pre>
<p>This plugin must be added <b>before</b> your Accounting and Quota plugins.</p>
<p>To use the quota_count value instead of the default threshold adjust your Quota plugin configuration:</p>

<pre>  &lt;Plugin QuotaIP&gt;
    module = &quot;Quota&quot;
    field = &quot;client_address&quot;
    metric = &quot;count&quot;
    threshold = 1000
    uc_threshold = &quot;quota_count&quot;
    action = &quot;defer you exceeded your monthly limit, please insert coin&quot;
    # time_pattern = &quot;%Y-%m&quot;
    # table_prefix = &quot;acct_&quot;
  &lt;/Plugin&gt;
</pre>
<p>If the session variable quota_count is defined it will be used as threshold instead of the value configured in mtpolicyd.conf.</p> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
