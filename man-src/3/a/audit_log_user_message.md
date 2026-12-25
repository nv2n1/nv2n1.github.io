---

title: "audit_log_user_message(3)"
name: "audit_log_user_message"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_log_user_message/"
description: "audit_log_user_message – log a general user message"
---

<p>audit_log_user_message – log a general user message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;
int audit_log_user_message(int audit_fd, int type, const char *message, const char *hostname, const char *addr, const char *tty, int result)"</code></pre><h2>DESCRIPTION</h2>
<p>This function will log a message to the audit system using a predefined message format. This function should be used by all ELF console apps that do not manipulate accounts or groups. If the application is written in Python or another interpreter, then use the <i>audit_log_user_comm_message</i> function instead. The function parameters are as follows:</p>

<pre><i>audit_fd</i> - The fd returned by audit_open
<i>type</i> - type of message, ex: AUDIT_USYS_CONFIG, AUDIT_USER_LOGIN
<i>message</i> - the message text being sent
<i>hostname</i> - the hostname if known, NULL if unknown
<i>addr</i> - The network address of the user, NULL if unknown
<i>tty</i> - The tty of the user, if NULL will attempt to figure out
<i>result</i> - 1 is &quot;success&quot; and 0 is &quot;failed&quot;</pre>
 <h2>RETURN VALUE</h2>
<p>It returns the sequence number which is &gt; 0 on success or &lt;= 0 on error.</p>
 <h2>ERRORS</h2>
<p>This function returns -1 on failure. Examine errno for more info.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-audit_log_user_comm_message/">audit_log_user_comm_message</a></b>(3), <b><a href="/docs/linux/man/3-audit_log_acct_message/">audit_log_acct_message</a></b>(3), <b><a href="/docs/linux/man/3-audit_log_user_avc_message/">audit_log_user_avc_message</a></b>(3), <b><a href="/docs/linux/man/3-audit_log_semanage_message/">audit_log_semanage_message</a></b>(3).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
