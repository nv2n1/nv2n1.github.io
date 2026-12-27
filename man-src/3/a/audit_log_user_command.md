---

title: "audit_log_user_command(3)"
name: "audit_log_user_command"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_log_user_command/"
description: "audit_log_user_command – log a user command"
---

<p>audit_log_user_command – log a user command</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;</code></pre><p>int audit_log_user_command(intaudit_fd,int"type,constchar*"command,constchar*"tty,int"result);"</p><h2>DESCRIPTION</h2>
<p>This function will log a command to the audit system using a predefined message format. It encodes the command as the audit system expects for untrusted strings. This function should be used by all apps need to record commands. The function parameters are as follows:</p>

<pre><i>audit_fd</i> - The fd returned by audit_open
<i>type</i> - type of message, ex: AUDIT_USYS_CONFIG, AUDIT_USER_LOGIN
<i>command</i> - the command being logged
<i>tty</i> - The tty of the user, if NULL will attempt to figure out
<i>result</i> - 1 is &quot;success&quot; and 0 is &quot;failed&quot;</pre>
 <h2>RETURN VALUE</h2>
<p>It returns the sequence number which is &gt; 0 on success or &lt;= 0 on error.</p>
 <h2>ERRORS</h2>
<p>This function returns -1 on failure. Examine errno for more info.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-audit_log_user_message/">audit_log_user_message</a></b>(3), <b><a href="/docs/linux/man/3-audit_log_user_comm_message/">audit_log_user_comm_message</a></b>(3), <b><a href="/docs/linux/man/3-audit_log_acct_message/">audit_log_acct_message</a></b>(3), <b><a href="/docs/linux/man/3-audit_log_user_avc_message/">audit_log_user_avc_message</a></b>(3), <b><a href="/docs/linux/man/3-audit_log_semanage_message/">audit_log_semanage_message</a></b>(3).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
