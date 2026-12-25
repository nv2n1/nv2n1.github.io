---

title: "audit_log_user_comm_message(3)"
name: "audit_log_user_comm_message"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_log_user_comm_message/"
description: "audit_log_user_comm_message – log a user message from a console app"
---

<p>audit_log_user_comm_message – log a user message from a console app</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;</code></pre><p>int audit_log_user_comm_message(intaudit_fd,int"type,constchar*"message,constchar*"comm,constchar*"hostname,constchar*"addr,constchar*"tty,int"result);"</p><h2>DESCRIPTION</h2>
<p>This function will log a message to the audit system using a predefined message format. This function should be used by all non-ELF console apps that do not manipulate accounts, groups, or need to log execution of a script. An example would be a Python script recording an event. The function parameters are as follows:</p>

<pre><i>audit_fd</i> - The fd returned by audit_open
<i>type</i> - type of message, ex: AUDIT_USYS_CONFIG, AUDIT_USER_LOGIN
<i>message</i> - the message text being sent
<i>comm</i> - the program command line name, NULL if unknown
<i>hostname</i> - the hostname if known, NULL if unknown
<i>addr</i> - The network address of the user, NULL if unknown
<i>tty</i> - The tty of the user, if NULL will attempt to figure out
<i>result</i> - 1 is &quot;success&quot; and 0 is &quot;failed&quot;</pre>
 <h2>RETURN VALUE</h2>
<p>It returns the sequence number which is &gt; 0 on success or &lt;= 0 on error.</p>
 <h2>ERRORS</h2>
<p>This function returns -1 on failure. Examine errno for more info.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-audit_log_user_message/">audit_log_user_message</a></b>(3), <b><a href="/docs/linux/man/3-audit_log_acct_message/">audit_log_acct_message</a></b>(3), <b><a href="/docs/linux/man/3-audit_log_user_avc_message/">audit_log_user_avc_message</a></b>(3), <b><a href="/docs/linux/man/3-audit_log_semanage_message/">audit_log_semanage_message</a></b>(3).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
