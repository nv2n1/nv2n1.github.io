---

title: "audit_log_semanage_message(3)"
name: "audit_log_semanage_message"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_log_semanage_message/"
description: "audit_log_semanage_message – log a semanage message"
---

<p>audit_log_semanage_message – log a semanage message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;</code></pre><p>int audit_log_semanage_message(intaudit_fd,int"type,.Bconstchar*"pgname,constchar*"op,constchar*"name,unsignedint"id,.Bconstchar*"new_seuser,constchar*"new_role,constchar*"new_range,.Bconstchar*"old_seuser,constchar*"old_role,constchar*"old_range,.Bconstchar*"host,constchar*"addr,constchar*"tty,int"result);"</p><h2>DESCRIPTION</h2>
<p>This function will log a message to the audit system using a predefined message format. It should be used for all SE Linux user and role manipulation operations. The function parameters are as follows:</p>

<pre><i>audit_fd</i> - The fd returned by audit_open
<i>type</i> - type of message: AUDIT_ROLE_ASSIGN/REMOVE for changing any SE Linux user or role attributes.
<i>pgname</i> - program's name
op  -  operation. &quot;adding-user&quot;, &quot;adding-role&quot;, &quot;deleting-user&quot;, &quot;deleting-role&quot;
<i>name</i> - user's account. If not available use NULL.
id  -  uid that the operation is being performed on. This is used only when name is NULL.
<i>new_seuser</i> - the new seuser that the login user is getting
<i>new_role</i> - the new_role that the login user is getting
<i>new_range</i> - the new mls range that the login user is getting
<i>old_seuser</i> - the old seuser that the login usr had
<i>old_role</i> - the old role that the login user had
<i>old_range</i> - the old mls range that the login usr had
<i>host</i> - The hostname if known
<i>addr</i> - The network address of the user
tty  - The tty of the user
<i>result</i> - 1 is &quot;success&quot; and 0 is &quot;failed&quot;</pre>
 <h2>RETURN VALUE</h2>
<p>It returns the sequence number which is &gt; 0 on success or &lt;= 0 on error.</p>
 <h2>ERRORS</h2>
<p>This function returns -1 on failure. Examine errno for more info.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-audit_log_user_message/">audit_log_user_message</a></b>(3), <b><a href="/docs/linux/man/3-audit_log_acct_message/">audit_log_acct_message</a></b>(3), <b><a href="/docs/linux/man/3-audit_log_user_avc_message/">audit_log_user_avc_message</a></b>(3), <b><a href="/docs/linux/man/3-audit_log_user_comm_message/">audit_log_user_comm_message</a></b>(3).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
