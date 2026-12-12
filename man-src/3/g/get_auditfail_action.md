---

title: "get_auditfail_action(3)"
name: "get_auditfail_action"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_auditfail_action/"
description: "get_auditfail_action – Get failure_action tunable value"
---

<p> get_auditfail_action &#8211; Get failure_action tunable value</p>
<h2>SYNOPSIS</h2>
<p> #include &lt;libaudit.h&gt; </p>
<dl>
<dd>int&nbsp;<code>get_auditfail_action</code>&nbsp;(int *<i>failmode</i>); </dd>
</dl>
<h2>DESCRIPTION</h2>
<p> This function gets the failure_action tunable value stored in <code>/etc/libaudit.conf</code>. <code>get_auditfail_action</code> should be called after an <code>audit_open</code> call returns an error to see what action the admin prefers. </p>
<p> The failure_action value found in <code>/etc/libaudit.conf</code> is copied into the <i>failmode</i> argument upon function return. This value should then be used by the calling application to determine what action should be taken when the audit subsystem is unavailable. </p>
<h2>RETURN VALUE</h2>
<p> Upon success, <code>get_auditfail_action</code> returns a zero, and the <i>failmode</i> argument will hold the failure_action value. The possible values for failure_action are: FAIL_IGNORE (0), FAIL_LOG (1), and FAIL_TERMINATE (2). Upon failure, <code>get_auditfail_action</code> returns a return code of one. </p>
<h2>ERRORS</h2>
<p> An error is returned if there is an error reading <code>/etc/libaudit.conf</code> or if the failure_action tunable is not found in the file. </p>
<h2>EXAMPLES</h2>
<p>&nbsp;/*&nbsp;Sample code&nbsp;*/<br/>
&nbsp;auditfail_t failmode;<tt>&nbsp;&nbsp;&nbsp;&nbsp;</tt></p>
<p>&nbsp;if&nbsp;((fd&nbsp;=&nbsp;audit_open()&nbsp;)&nbsp;&lt;&nbsp;0&nbsp;)&nbsp;{<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;fprintf&nbsp;(stderr,&nbsp;&quot;Cannot open netlink audit socket&quot;); </p>
<p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;/*&nbsp;Get the failure_action&nbsp;*/<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if&nbsp;((rc&nbsp;=&nbsp;get_auditfail_action(&amp;failmode))&nbsp;==&nbsp;0)&nbsp;{<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if&nbsp;(failmode&nbsp;==&nbsp;FAIL_LOG)<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;fprintf&nbsp;(stderr,&nbsp;&quot;Audit subsystem unavailable&quot;);<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;else if&nbsp;(failmode&nbsp;==&nbsp;FAIL_TERMINATE)&nbsp;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;exit&nbsp;(1);<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;/*&nbsp;If failmode&nbsp;==&nbsp;FAIL_IGNORE, do nothing&nbsp;*/<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;}<br/>
&nbsp;} </p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/3-audit_open/">audit_open</a></code>(3), <code><a href="/docs/linux/man/8-auditd/">auditd</a></code>(8). </p>
<h2>AUTHOR</h2>
<p> Lisa M. Smith. </p>
