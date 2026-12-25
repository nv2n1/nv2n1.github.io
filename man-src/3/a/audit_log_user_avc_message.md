---

title: "audit_log_user_avc_message(3)"
name: "audit_log_user_avc_message"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_log_user_avc_message/"
description: "audit_log_user_avc_message – log a user avc message"
---

<p>audit_log_user_avc_message – log a user avc message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;</code></pre><p>int audit_log_user_avc_message(intaudit_fd,int"type,constchar*"message,constchar*"hostname,constchar*"addr,constchar*"tty,uid_t"auid);"</p><h2>DESCRIPTION</h2>
<p>This function will log a message to the audit system using a predefined message format. This function should be used by all apps that are SE Linux object managers. The function parameters are as follows:</p>

<pre><i>audit_fd</i> - The fd returned by audit_open
<i>type</i> - type of message, ex: AUDIT_USER_AVC
<i>message</i> - the message being sent
<i>hostname</i> - the hostname if known
<i>addr</i> - The network address of the user
<i>tty</i> - The tty of the user, if NULL will attempt to figure out
<i>auid</i> - The auid of the person related to the avc message</pre>
<p>These values should correspond to who the message is about.</p>
 <h2>RETURN VALUE</h2>
<p>It returns the sequence number which is &gt; 0 on success or &lt;= 0 on error.</p>
 <h2>ERRORS</h2>
<p>This function returns -1 on failure. Examine errno for more info.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-audit_log_user_message/">audit_log_user_message</a></b>(3), <b><a href="/docs/linux/man/3-audit_log_acct_message/">audit_log_acct_message</a></b>(3), <b><a href="/docs/linux/man/3-audit_log_user_comm_message/">audit_log_user_comm_message</a></b>(3), <b><a href="/docs/linux/man/3-audit_log_semanage_message/">audit_log_semanage_message</a></b>(3).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
