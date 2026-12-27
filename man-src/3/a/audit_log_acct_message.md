---

title: "audit_log_acct_message(3)"
name: "audit_log_acct_message"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_log_acct_message/"
description: "audit_log_acct_message – log a user account message"
---

<p>audit_log_acct_message – log a user account message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;</code></pre><p>int audit_log_acct_message(intaudit_fd,int"type,constchar*"pgname,constchar*"op,constchar*"name,unsignedint"id,constchar*"host,constchar*"addr,constchar*"tty,int"result);"</p><h2>DESCRIPTION</h2>
<p>This function will log a message to the audit system using a predefined message format. It should be used for all account manipulation operations. The function parameters are as follows:</p>
 <dl> 
<dt><i>audit_fd</i> - The fd returned by audit_open</dt> 
 
<dt><i>type</i> - type of message: AUDIT_USER_CHAUTHTOK for changing any account attributes.</dt> 
 
<dt><i>pgname</i> - program's name, if NULL will attempt to figure out</dt> 
 
<dt>op - operation. Ex: &quot;adding-user&quot;, &quot;changing-finger-info&quot;, &quot;deleting-group&quot;. This value should have a dash or underscore between the words so that report parsers group them together.</dt> 
 
<dt><i>name</i> - user's account or group name. If not available use NULL.</dt> 
 
<dt>id - uid or gid that the operation is being performed on. If the user is unknown, pass a -1 and fill in the name parameter. This is used only when user is NULL.</dt> 
 
<dt><i>host</i> - The hostname if known. If not available pass a NULL.</dt> 
 
<dt><i>addr</i> - The network address of the user. If not available pass a NULL.</dt> 
 
<dt>tty - The tty of the user, if NULL will attempt to figure out</dt> 
 
<dt><i>result</i> - 1 is &quot;success&quot; and 0 is &quot;failed&quot;</dt> 

</dl>  <h2>RETURN VALUE</h2>
<p>It returns the sequence number which is &gt; 0 on success or &lt;= 0 on error.</p>
 <h2>ERRORS</h2>
<p>This function returns -1 on failure. Examine errno for more info.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-audit_log_user_message/">audit_log_user_message</a></b>(3), <b><a href="/docs/linux/man/3-audit_log_user_comm_message/">audit_log_user_comm_message</a></b>(3), <b><a href="/docs/linux/man/3-audit_log_user_avc_message/">audit_log_user_avc_message</a></b>(3), <b><a href="/docs/linux/man/3-audit_log_semanage_message/">audit_log_semanage_message</a></b>(3).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
