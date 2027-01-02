---
title: "policyd-rate-limit.yaml(5)"
name: "policyd-rate-limit-yaml"
section: "5"
letter: "p"
url: "/docs/linux/man/5-policyd-rate-limit-yaml/"
description: "policyd-rate-limit.yaml – policyd-rate-limit configuration parameters"
---

<p>policyd-rate-limit.yaml - policyd-rate-limit configuration parameters</p> <h2>Description</h2>
<p><b>policyd-rate-limit</b>(8) was using a <b><a href="/docs/linux/man/1-python/">python</a></b>(1) style configuration file and not use a <b><a href="/docs/linux/man/3-yaml/">yaml</a></b>(3pm) file which is reads on startup. .conf files are the old python format confguration files and .yaml the new ones. Old style configuration files are deprecated and should not be used.</p>
<p>If the <b>--file</b> option if not set, it searches for configuration files on the following paths:</p> 
<pre>~/.config/policyd-rate-limit.conf
~/.config/policyd-rate-limit.yaml
/etc/policyd-rate-limit.conf
/etc/policyd-rate-limit.yaml
</pre>
<p>and exits if not found.</p> <h2>Settings</h2> <dl> 
<dt><b><b>debug</b></b></dt> 
<dd>Make policyd-rate-limit output logs to stderr. The default is True.</dd> 
<dt><b><b>user</b></b></dt> 
<dd>The user policyd-rate-limit will use to drop privileges. The default is &quot;policyd-rate-limit&quot;.</dd> 
<dt><b><b>group</b></b></dt> 
<dd>The group policyd-rate-limit will use to drop privileges. The default is &quot;policyd-rate-limit&quot;.</dd> 
<dt><b><b>pidfile</b></b></dt> 
<dd>path where the program will try to write its pid to. The default is &quot;/var/run/policyd-rate-limit/policyd-rate-limit.pid&quot;. policyd-rate-limit will try to create the parent directory and chown it if it do not exists.</dd> 
<dt><b><b>mysql_config</b></b></dt> 
<dd>The configuration to connect to a mysql server. It should be a dictionary of parameters to give to the MySQLdb.connect function. See the python3-mysqldb documentations.</dd> 
<dt><b><b>pgsql_config</b></b></dt> 
<dd>The configuration to connect to a postgresql server. It should be a dictionary of parameters to give to the psycopg2.connect function. See the python3-psycopg2 documentations.</dd> 
<dt><b><b>sqlite_config</b></b></dt> 
<dd>The configuration to connect to a sqlite3 database. It should be a dictionary of parameters to give to the sqlite3.connect function. See the python3 documentations.</dd> 
<dt><b><b>backend</b></b></dt> 
<dd>Which data backend to use. Possible values are 0 for sqlite3, 1 for mysql and 2 for postgresql. The default is 0, use the sqlite3 backend.</dd> 
<dt><b><b>SOCKET</b></b></dt> 
<dd>The socket to bind to. Can be a path to an unix socket or a couple [ip, port]. The default is &quot;/var/spool/postfix/ratelimit/policy&quot;. policyd-rate-limit will try to create the parent directory and chown it if it do not exists.</dd> 
<dt><b><b>socket_permission</b></b></dt> 
<dd>Permissions on the unix socket (if unix socket used). The default is 0o666.</dd> 
<dt><b><b>limits</b></b></dt> 
<dd>A list of couple [number of emails, number of seconds]. If one of the element of the list is exceeded (more than 'number of emails' on 'number of seconds' for an ip address or an sasl username), postfix will return a temporary failure.</dd> 
<dt><b><b>limits_by_id</b></b></dt> 
<dd>A dictionary of id -&gt; limit list (see limits). Used to override limits and use custom limits for a particular id. Use an empty list for no limits for a particular id. Ids are sasl usernames or ip addresses. The default is {}.</dd> 
<dt><b><b>limit_by_sasl</b></b></dt> 
<dd>Apply limits by sasl usernames. The default is True.</dd> 
<dt><b><b>limit_by_sender</b></b></dt> 
<dd>Apply limits by sender addresses if sasl username is not found. The default is <b>False</b>.</dd> 
<dt><b><b>limit_by_ip</b></b></dt> 
<dd>Apply limits by ip addresses if sasl username is not found. The default is False.</dd> 
<dt><b><b>limited_networks</b></b></dt> 
<dd>A list of ip networks in cidr notation on which limits are applied. An empty list is equal to limit_by_ip = False, put &quot;0.0.0.0/0&quot; and ::/0 for every ip addresses.</dd> 
<dt><b><b>success_action</b></b></dt> 
<dd>If no limits are reach, which action postfix should do. The default is &quot;dunno&quot;. See <b><a href="/docs/linux/man/5-access/">access</a></b>(5) for possible actions.</dd> 
<dt><b><b>fail_action</b></b></dt> 
<dd>If a limit is reach, which action postfix should do. The default is &quot;defer_if_permit Rate limit reach, retry later&quot;. See <b><a href="/docs/linux/man/5-access/">access</a></b>(5) for possible actions.</dd> 
<dt><b><b>db_error_action</b></b></dt> 
<dd>If we are unable to to contect the database backend, which action postfix should do. The default is &quot;dunno&quot;. See <b><a href="/docs/linux/man/5-access/">access</a></b>(5) for possible actions.</dd> 
<dt><b><b>config_file</b></b></dt> 
<dd>This parameter is automatically set to the path of the configuration file currently in use. You can call it in conjunction with <b>--get-config</b> to known which configuration file is used.</dd> 
<dt><b><b>report</b></b></dt> 
<dd>if True, send a report to <b>report_to</b> about users reaching limits each time --clean is called. The default is False.</dd> 
<dt><b><b>report_from</b></b></dt> 
<dd>From who to send emails reports. It must be defined when <b>report</b> is True.</dd> 
<dt><b><b>report_to</b></b></dt> 
<dd>Address to send emails reports to. It must be defined when <b>report</b> is True. It can be a single email address or a list of email addresses.</dd> 
<dt><b><b>report_subject</b></b></dt> 
<dd>Subject of the report email. The default is &quot;policyd-rate-limit report&quot;.</dd> 
<dt><b><b>report_limits</b></b></dt> 
<dd>List of number of seconds from the limits list for which you want to be reported. The default is [86400].</dd> 
<dt><b><b>report_only_if_needed</b></b></dt> 
<dd>Only send a report if some users have reach a reported limit. The default is True.</dd> 
<dt><b><b>smtp_server</b></b></dt> 
<dd>The smtp server to use to send emails [&quot;host&quot;, port]. The default is [&quot;localhost&quot;, 25].</dd> 
<dt><b><b>smtp_starttls</b></b></dt> 
<dd>Should we use starttls to send mails ? (you should set this to True if you use <b>smtp_credentials</b>). The default is False.</dd> 
<dt><b><b>smtp_credentials</b></b></dt> 
<dd>Should we use credentials to connect to smtp_server ? if yes set [&quot;user&quot;, &quot;password&quot;], else null. The default is null.</dd> 
<dt><b><b>count_mode</b></b></dt> 
<dd>How sent mail are counted. Set to <b>0</b>, each RCPT TO are counted individualy. This is the how it was done historically. If set to 0, the postfix check_policy_service must be set in smtpd_recipient_restrictions. This is deprecated and should not be used anymore. Set to <b>1</b> recipient are counted in the DATA stage. The postfix parameter check_policy_service must be defined in smtpd_data_restrictions. This is the new default.</dd>
</dl><h2>See also</h2>
<pre><b>policyd-rate-limit</b>(8)</pre>
 <h2>Author</h2>
<p>Valentin Samir &lt;valentin.samir@crans.org&gt;</p>
<p>title_upper: policyd-rate-limit.yaml</p> <h2>Copyright</h2>
<p>GPL-3</p>
