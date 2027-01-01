---
title: "Mail::SpamAssassin::Plugin::AWL(3)"
name: "mail-spamassassin-plugin-awl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-awl/"
description: "Mail::SpamAssassin::Plugin::AWL – Normalize scores via auto-welcomelist"
---

<p>Mail::SpamAssassin::Plugin::AWL – Normalize scores via auto-welcomelist</p> <h2>SYNOPSIS</h2>
<p>To try this out, add this or uncomment this line in init.pre:</p><pre><code>  loadplugin     Mail::SpamAssassin::Plugin::AWL</code></pre><p>Use the supplied 60_awl.cf file (ie you don't have to do anything) or add these lines to a .cf file:</p><pre><code>  header AWL             eval:check_from_in_auto_welcomelist()
  describe AWL           From: address is in the auto welcome-list
  tflags AWL             userconf noautolearn
  priority AWL           1000</code></pre><h2>DESCRIPTION</h2>
<p>This plugin module provides support for the auto-welcomelist. It keeps track of the average SpamAssassin score for senders. Senders are tracked using a combination of their From: address and their IP address. It then uses that average score to reduce the variability in scoring from message to message and modifies the final score by pushing the result towards the historical average. This improves the accuracy of filtering for most email.</p> <h2>TEMPLATE TAGS</h2>
<p>This plugin module adds the following &quot;tags&quot; that can be used as placeholders in certain options. See &quot;Mail::SpamAssassin::Conf&quot; for more information on TEMPLATE TAGS.</p>

<pre> _AWL_             AWL modifier
 _AWLMEAN_         Mean score on which AWL modification is based
 _AWLCOUNT_        Number of messages on which AWL modification is based
 _AWLPRESCORE_     Score before AWL
</pre> <h2>USER PREFERENCES</h2>
<p>The following options can be used in both site-wide (&quot;local.cf&quot;) and user-specific (&quot;user_prefs&quot;) configuration files to customize how SpamAssassin handles incoming email messages.</p>
<dl> 
<dt>use_auto_welcomelist ( 0 | 1 )		(default: 1)</dt> 
<dd>Previously use_auto_whitelist which will work interchangeably until 4.1. <p>Whether to use auto-welcomelists. Auto-welcomelists track the long-term average score for each sender and then shift the score of new messages toward that long-term average. This can increase or decrease the score for messages, depending on the long-term behavior of the particular correspondent.</p> <p>For more information about the auto-welcomelist system, please look at the &quot;Automatic Welcomelist System&quot; section of the README file. The auto-welcomelist is not intended as a general-purpose replacement for static welcomelist entries added to your config files.</p> <p>Note that certain tests are ignored when determining the final message score:</p>  <pre> - rules with tflags set to 'noautolearn'
    </pre> </dd> 
<dt>auto_welcomelist_factor n	(default: 0.5, range [0..1])</dt> 
<dd>Previously auto_whitelist_factor which will work interchangeably until 4.1. <p>How much towards the long-term mean for the sender to regress a message. Basically, the algorithm is to track the long-term mean score of messages for the sender (&quot;mean&quot;), and then once we have otherwise fully calculated the score for this message (&quot;score&quot;), we calculate the final score for the message as:</p> <p>&quot;finalscore&quot; = &quot;score&quot; + (&quot;mean&quot; - &quot;score&quot;) * &quot;factor&quot;</p> <p>So if &quot;factor&quot; = 0.5, then we'll move to half way between the calculated score and the mean. If &quot;factor&quot; = 0.3, then we'll move about 1/3 of the way from the score toward the mean. &quot;factor&quot; = 1 means just use the long-term mean; &quot;factor&quot; = 0 mean just use the calculated score.</p> </dd> 
<dt>auto_welcomelist_ipv4_mask_len n	(default: 16, range [0..32])</dt> 
<dd>Previously auto_whitelist_ipv4_mask_len which will work interchangeably until 4.1. <p>The AWL database keeps only the specified number of most-significant bits of an IPv4 address in its fields, so that different individual IP addresses within a subnet belonging to the same owner are managed under a single database record. As we have no information available on the allocated address ranges of senders, this CIDR mask length is only an approximation. The default is 16 bits, corresponding to a former class B. Increase the number if a finer granularity is desired, e.g. to 24 (class C) or 32. A value 0 is allowed but is not particularly useful, as it would treat the whole internet as a single organization. The number need not be a multiple of 8, any split is allowed.</p> </dd> 
<dt>auto_welcomelist_ipv6_mask_len n	(default: 48, range [0..128])</dt> 
<dd>Previously auto_whitelist_ipv6_mask_len which will work interchangeably until 4.1. <p>The AWL database keeps only the specified number of most-significant bits of an IPv6 address in its fields, so that different individual IP addresses within a subnet belonging to the same owner are managed under a single database record. As we have no information available on the allocated address ranges of senders, this CIDR mask length is only an approximation. The default is 48 bits, corresponding to an address range commonly allocated to individual (smaller) organizations. Increase the number for a finer granularity, e.g. to 64 or 96 or 128, or decrease for wider ranges, e.g. 32. A value 0 is allowed but is not particularly useful, as it would treat the whole internet as a single organization. The number need not be a multiple of 4, any split is allowed.</p> </dd> 
<dt>user_awl_sql_override_username</dt> 
<dd>Used by the SQLBasedAddrList storage implementation. <p>If this option is set the SQLBasedAddrList module will override the set username with the value given. This can be useful for implementing global or group based auto-welcomelist databases.</p> </dd> 
<dt>auto_welcomelist_distinguish_signed</dt> 
<dd>Previously auto_whitelist_distinguish_signed which will work interchangeably until 4.1. <p>Used by the SQLBasedAddrList storage implementation.</p> <p>If this option is set the SQLBasedAddrList module will keep separate database entries for DKIM-validated e-mail addresses and for non-validated ones. A pre-requisite when setting this option is that a field awl.signedby exists in a SQL table, otherwise SQL operations will fail (which is why we need this option at all - for compatibility with pre-3.3.0 database schema). A plugin DKIM should also be enabled, as otherwise there is no benefit from turning on this option.</p> </dd>
</dl> <h2>ADMINISTRATOR SETTINGS</h2>
<p>These settings differ from the ones above, in that they are considered 'more privileged' -- even more than the ones in the <b>PRIVILEGED SETTINGS</b> section. No matter what &quot;allow_user_rules&quot; is set to, these can never be set from a user's &quot;user_prefs&quot; file.</p>
<dl> 
<dt>auto_welcomelist_factory module (default: Mail::SpamAssassin::DBBasedAddrList)</dt> 
<dd>Previously auto_whitelist_factory which will work interchangeably until 4.1. <p>Select alternative welcomelist factory module.</p> </dd> 
<dt>auto_welcomelist_path /path/filename (default: ~/.spamassassin/auto-welcomelist)</dt> 
<dd>Previously auto_whitelist_path which will work interchangeably until 4.1. <p>This is the automatic-welcomelist directory and filename. By default, each user has their own welcomelist database in their &quot;~/.spamassassin&quot; directory with mode 0700. For system-wide SpamAssassin use, you may want to share this across all users, although that is not recommended.</p> </dd> 
<dt>auto_welcomelist_db_modules Module ...	(default: see below)</dt> 
<dd>Previously auto_whitelist_db_modules which will work interchangeably until 4.1. <p>What database modules should be used for the auto-welcomelist storage database file. The first named module that can be loaded from the perl include path will be used. The format is:</p>  <pre>  PreferredModuleName SecondBest ThirdBest ...
    </pre> <p>ie. a space-separated list of perl module names. The default is:</p>  <pre>  DB_File GDBM_File SDBM_File
    </pre> <p>NDBM_File is no longer supported, since it appears to have bugs that preclude its use for the AWL (see SpamAssassin bug 4353).</p> </dd> 
<dt>auto_welcomelist_file_mode		(default: 0700)</dt> 
<dd>Previously auto_whitelist_file_mode which will work interchangeably until 4.1. <p>The file mode bits used for the automatic-welcomelist directory or file.</p> <p>Make sure you specify this using the 'x' mode bits set, as it may also be used to create directories. However, if a file is created, the resulting file will not have any execute bits set (the umask is set to 0111).</p> </dd> 
<dt>user_awl_dsn DBI:databasetype:databasename:hostname:port</dt> 
<dd>Used by the SQLBasedAddrList storage implementation. <p>This will set the DSN used to connect. Example: &quot;DBI:mysql:spamassassin:localhost&quot;</p> </dd> 
<dt>user_awl_sql_username username</dt> 
<dd>Used by the SQLBasedAddrList storage implementation. <p>The authorized username to connect to the above DSN.</p> </dd> 
<dt>user_awl_sql_password password</dt> 
<dd>Used by the SQLBasedAddrList storage implementation. <p>The password for the database username, for the above DSN.</p> </dd> 
<dt>user_awl_sql_table tablename</dt> 
<dd>Used by the SQLBasedAddrList storage implementation. <p>The table user auto-welcomelists are stored in, for the above DSN.</p> </dd>
</dl>
