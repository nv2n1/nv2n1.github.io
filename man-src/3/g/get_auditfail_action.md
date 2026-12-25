---

title: "get_auditfail_action(3)"
name: "get_auditfail_action"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_auditfail_action/"
description: "get_auditfail_action – Get failure_action tunable value"
---

<p>get_auditfail_action – Get failure_action tunable value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;
int get_auditfail_action(auditfail_t *failmode);</code></pre><h2>DESCRIPTION</h2>
<p>This function gets the failure_action tunable value stored in <b>/etc/libaudit.conf</b>. <b>get_auditfail_action</b> should be called after an <b>audit_open</b> call returns an error to see what action the admin prefers.</p>

<p>The failure_action value found in <b>/etc/libaudit.conf</b> is copied into the <i>failmode</i> argument upon function return. This value should then be used by the calling application to determine what action should be taken when the audit subsystem is unavailable.</p>
 <h2>RETURN VALUE</h2>
<p>Upon success, <b>get_auditfail_action</b> returns a zero, and the <i>failmode</i> argument will hold the failure_action value. The possible values for failure_action are: FAIL_IGNORE (0), FAIL_LOG (1), and FAIL_TERMINATE (2). Upon failure, <b>get_auditfail_action</b> returns a return code of one.</p>
 <h2>ERRORS</h2>
<p>An error is returned if there is an error reading <b>/etc/libaudit.conf</b> or if the failure_action tunable is not found in the file.</p>
 <h2>EXAMPLES</h2><p> /* Sample code */ <br/> auditfail_t failmode;</p>
<p> <br/> if ((fd = audit_open() ) &lt; 0 ) { <br/> fprintf (stderr, &quot;Cannot open netlink audit socket&quot;);</p>
<p> <br/> /* Get the failure_action */ <br/> if ((rc = get_auditfail_action(&amp;failmode)) == 0) { <br/> if (failmode == FAIL_LOG) <br/> fprintf (stderr, &quot;Audit subsystem unavailable&quot;); <br/> else if (failmode == FAIL_TERMINATE) <br/> exit (1); <br/> /* If failmode == FAIL_IGNORE, do nothing */ <br/> } <br/> }</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-audit_open/">audit_open</a></b>(3), <b><a href="/docs/linux/man/8-auditd/">auditd</a></b>(8).</p>
 <h2>AUTHOR</h2>
<p>Lisa M. Smith.</p>
