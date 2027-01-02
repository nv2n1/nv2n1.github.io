---
title: "policyd-rate-limit(8)"
name: "policyd-rate-limit"
section: "8"
letter: "p"
url: "/docs/linux/man/8-policyd-rate-limit/"
description: "policyd-rate-limit – rate limiter SMTP policy daemon"
---

<p>policyd-rate-limit - rate limiter SMTP policy daemon</p> <h2>Synopsis</h2>
<pre><code>policyd-rate-limit [-h] [--clean] [--get-config configname] [--file configpath]</code></pre><h2>Description</h2>
<p><b>policyd-rate-limit</b>(8) is a SMTP policy daemon written in <b><a href="/docs/linux/man/1-python3/">python3</a></b>(1) for <b><a href="/docs/linux/man/1-postfix/">postfix</a></b>(1). It keep track of the number of mails sent by sasl usernames and/or ip addresses over time sliding window. A configurable action (see <b><a href="/docs/linux/man/5-access/">access</a></b>(5)) is done then a user and/or ip address exceeds one or more configurable limits.</p> <h2>Setup</h2>
<p>For example, for postfix 3.0 and later, you can set in postfix <b>/etc/postfix/main.cf</b> configuration file:</p> 
<pre>smtpd_data_restrictions =
  ...,
  check_policy_service { unix:ratelimit/policy, default_action=DUNNO },
  ...
</pre>
<p>Postfix will ask policyd-rate-limit what to do on mail reception (success or fail action) and will accept mail if policyd-rate-limit become unavailable.</p>
<p>On previous postfix versions, you must use:</p> 
<pre>smtpd_data_restrictions =
  ...,
  check_policy_service unix:ratelimit/policy,
  ...
</pre>
<h2>Options</h2> <dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b><b>--clean</b></b></dt> 
<dd>clean old records from the database</dd> 
<dt><b><b>--get-config</b> <i>configname</i></b></dt> 
<dd>return the value of the <i>configname</i> configuration parameter. You can get a value in a dictionary by using a dotted notation. For instance, for getting the key KEY in the dictionary DICT, you should use DICT.KEY for <i>configname</i>. You can call the configuration parameter <i>config_file</i> to known which configuration file is used.</dd> 
<dt><b><b>-f</b>, <b>--file</b></b></dt> 
<dd>path to a policyd-rate-limit configuration file</dd>
</dl>
<h2>Logging</h2>
<p>Logging is output to stderr and redirected to <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) by systemd. Logs are produced only if the <b>debug</b> configuration parameter is set to True.</p> <h2>Configuration</h2>
<p>If the option <b>--file</b> is not specified, <b>policyd-rate-limit</b>(8) try to read its configuration from the following path and choose the first existing file:</p> 
<pre>~/.config/policyd-rate-limit.conf
~/.config/policyd-rate-limit.yaml
/etc/policyd-rate-limit.conf
/etc/policyd-rate-limit.yaml
</pre>
<p>The .conf are the old configuration format. It was a python module and should not be used. The .yaml are the new configuration format using the YAML syntax. See <a href="/docs/linux/man/3-yaml/">YAML</a>(3pm) for an overview of the format. See <b>policyd-rate-limit.yaml</b>(5) for possible settings.</p> <h2>Exit values</h2> <p><b>0</b> Normal exit.</p><p><b>1</b> Only return then the option <b>--get-config</b> is used. Configuration parameter not found.</p>
<p><b>2</b> User or group set in the configuration file do not exists.</p>
<p><b>3</b> Another instance is already running</p>
<p><b>4</b> The configuration parameter SOCKET is malformed</p>
<p><b>5</b> Configuration file not found</p>
<p><b>6</b> Some error was raised during runtime</p>
<p><b>8</b> Error during cleaning</p>
<h2>See also</h2>
<pre><b>policyd-rate-limit.yaml</b>(5): policyd-rate-limit configuration file
<b>master</b>(5), Postfix master.cf file syntax
<b>access</b>(5), Postfix SMTP access control table</pre>
 <h2>Author</h2>
<p>Valentin Samir &lt;valentin.samir@crans.org&gt;</p>
<p>title_upper: policyd-rate-limit</p> <h2>Copyright</h2>
<p>GPL-3</p>
