---

title: "audit_add_watch(3)"
name: "audit_add_watch"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_add_watch/"
description: "audit_add_watch – create a rule layout for a watch"
---

<p>audit_add_watch – create a rule layout for a watch</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;
int audit_add_watch(struct audit_rule_data **rulep, const char *path);"</code></pre><h2>DESCRIPTION</h2>
<p>audit_add_watch will create a watch rule in the pointer to a pointer <i>rulep</i>. All that you need to pass it is the full <i>path</i> to a file and it will initialize the audit_rule_data structure for a watch.</p>
 <h2>RETURN VALUE</h2>
<p>Returns -1 if an error occurs; otherwise, 0 for success.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-audit_add_rule_data/">audit_add_rule_data</a></b>(3), <b><a href="/docs/linux/man/3-audit_delete_rule_data/">audit_delete_rule_data</a></b>(3).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
