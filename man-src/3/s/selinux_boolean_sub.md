---
title: "selinux_boolean_sub(3)"
name: "selinux_boolean_sub"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selinux_boolean_sub/"
description: "selinux_boolean_sub – Search the translated name for a boolean_name record"
---

<p>selinux_boolean_sub – Search the translated name for a boolean_name record</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
char *selinux_boolean_sub(const char
    *boolean_name);</code></pre><h2>DESCRIPTION</h2>
<p><b>selinux_boolean_sub</b>() searches the <i>/etc/selinux/{POLICYTYPE}/booleans.subs_dist</i> file for a matching boolean_name record. If the record exists the boolean substitution name is returned. If not <b>selinux_boolean_sub</b>() returns the original <i>boolean_name</i>.</p>
 <h2>RETURN VALUE</h2>
<p><b>selinux_boolean_sub</b>() returns the <i>boolean_name</i> or the substituted name on success. The returned value must be freed with <b><a href="/docs/linux/man/3-free/">free</a></b>(3). <b>selinux_boolean_sub</b>() returns NULL on error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-security_get_boolean_names/">security_get_boolean_names</a></b>(3)</p>
