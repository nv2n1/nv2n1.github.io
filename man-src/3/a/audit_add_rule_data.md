---

title: "audit_add_rule_data(3)"
name: "audit_add_rule_data"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_add_rule_data/"
description: "audit_add_rule_data – Add new audit rule"
---

<p>audit_add_rule_data – Add new audit rule</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;
int audit_add_rule_data(int fd, struct audit_rule_data *rule, int flags, int action);"</code></pre><h2>DESCRIPTION</h2>
<p>audit_add_rule_data adds an audit rule previously constructed with audit_rule_fieldpair_data(3) to one of several kernel event filters. The filter is specified by the <i>fd</i> file descriptor and the <i>flags</i> argument. Possible values for <i>flags</i> are:</p>

<dl> 
<dt>•</dt> 
<dd>AUDIT_FILTER_USER - Apply rule to userspace generated messages. This is the user filter. Normally all user space originating events are accepted. Rules on this filter are typically written to block specific events.</dd> 
<dt>•</dt> 
<dd>AUDIT_FILTER_TASK - Apply rule at task creation (not syscall). This is the task filter. It's normally used to exclude an application from being audited.</dd> 
<dt>•</dt> 
<dd>AUDIT_FILTER_EXIT - Apply rule at syscall exit. This is the main filter that is used for syscalls and filesystem watches. Normally all syscall do not trigger events, so this is normally used to specify events that are of interest.</dd> 
<dt>•</dt> 
<dd>AUDIT_FILTER_EXCLUDE - Apply rule at audit_log_start. This is the exclude filter which discards any records that match. The action type is ignored for this filter, defaulting to &quot;never&quot;.</dd> 
<dt>•</dt> 
<dd>AUDIT_FILTER_FS - Apply rule when adding PATH auxiliary records to SYSCALL events. This is the filesystem filter. This is used to ignore PATH records that are not of interest.</dd>
</dl>
<p>The rule's action has two possible values:</p>

<dl> 
<dt>•</dt> 
<dd>AUDIT_NEVER - Do not build context if rule matches.</dd> 
<dt>•</dt> 
<dd>AUDIT_ALWAYS - Generate audit record if rule matches.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The return value is &lt;= 0 on error, otherwise it is the netlink sequence id number. This function can have any error that sendto would encounter.</p>
 <h2>SEE ALSO</h2>
<p><b>audit_rule_fieldpair_data</b>(3), <b><a href="/docs/linux/man/3-audit_delete_rule_data/">audit_delete_rule_data</a></b>(3), <b><a href="/docs/linux/man/8-auditctl/">auditctl</a></b>(8).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb.</p>
