---
title: "selinux_set_callback(3)"
name: "selinux_set_callback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selinux_set_callback/"
description: "selinux_set_callback – userspace SELinux callback facilities"
---

<p>selinux_set_callback – userspace SELinux callback facilities</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
void selinux_set_callback(int type, union
    selinux_callback callback);</code></pre><h2>DESCRIPTION</h2>
<p><b>selinux_set_callback</b>() sets the callback indicated by <i>type</i> to the value of <i>callback</i>, which should be passed as a function pointer cast to type <b>union</b> <b>selinux_callback</b>.</p>
<p>All callback functions should return a negative value with <i>errno</i> set appropriately on error.</p>
<p>The available values for <i>type</i> are:</p>
<dl> 
<dt><b>SELINUX_CB_LOG</b></dt> 
<dd><b>int (*</b><i>func_log</i><b>) (int </b><i>type</i><b>, const char *</b><i>fmt</i><b>, ...);</b> <p>This callback is used for logging and should process the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) style <i>fmt</i> string and arguments as appropriate. The <i>type</i> argument indicates the type of message and will be set to one of the following:</p> <p><b>SELINUX_ERROR</b></p> <p><b>SELINUX_WARNING</b></p> <p><b>SELINUX_INFO</b></p> <p><b>SELINUX_AVC</b></p> <p><b>SELINUX_POLICYLOAD</b></p> <p><b>SELINUX_SETENFORCE</b></p> <p>SELINUX_ERROR, SELINUX_WARNING, and SELINUX_INFO indicate standard log severity levels and are not auditable messages.</p> <p>The SELINUX_AVC, SELINUX_POLICYLOAD, and SELINUX_SETENFORCE message types can be audited with AUDIT_USER_AVC, AUDIT_USER_MAC_POLICY_LOAD, and AUDIT_USER_MAC_STATUS values from libaudit, respectively. If they are not audited, SELINUX_AVC should be considered equivalent to SELINUX_ERROR; similarly, SELINUX_POLICYLOAD and SELINUX_SETENFORCE should be considered equivalent to SELINUX_INFO.</p>  </dd> 
<dt><b>SELINUX_CB_AUDIT</b></dt> 
<dd><b>int (*</b><i>func_audit</i><b>) (void *</b><i>auditdata</i><b>, security_class_t </b><i>cls</i><b>,</b> <br/> <b>char *</b><i>msgbuf</i><b>, size_t </b><i>msgbufsize</i><b>);</b> <br/> <p>This callback is used for supplemental auditing in AVC messages. The <i>auditdata</i> and <i>cls</i> arguments are the values passed to <b><a href="/docs/linux/man/3-avc_has_perm/">avc_has_perm</a></b>(3). A human-readable interpretation should be printed to <i>msgbuf</i> using no more than <i>msgbufsize</i> characters.</p> </dd> 
<dt><b>SELINUX_CB_VALIDATE</b></dt> 
<dd><b>int (*</b><i>func_validate</i><b>) (char **</b><i>ctx</i><b>);</b> <p>This callback is used for context validation. The callback may optionally modify the input context by setting the target of the <i>ctx</i> pointer to a new context. In this case, the old value should be freed with <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3). The value of <i>errno</i> should be set to <b>EINVAL</b> to indicate an invalid context.</p> </dd> 
<dt><b>SELINUX_CB_SETENFORCE</b></dt> 
<dd><b>int (*</b><i>func_setenforce</i><b>) (int </b><i>enforcing</i><b>);</b> <p>This callback is invoked when the system enforcing state changes. The <i>enforcing</i> argument indicates the new value and is set to <i>1</i> for enforcing mode, and <i>0</i> for permissive mode.</p> </dd> 
<dt><b>SELINUX_CB_POLICYLOAD</b></dt> 
<dd><b>int (*</b><i>func_policyload</i><b>) (int </b><i>seqno</i><b>);</b> <p>This callback is invoked when the system security policy is reloaded. The <i>seqno</i> argument is the current sequential number of the policy generation in the system.</p> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>AUTHOR</h2>
<p>Eamon Walsh &lt;ewalsh@tycho.nsa.gov&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-selabel_open/">selabel_open</a></b>(3), <b><a href="/docs/linux/man/3-avc_init/">avc_init</a></b>(3), <b><a href="/docs/linux/man/3-avc_netlink_open/">avc_netlink_open</a></b>(3), <b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>
