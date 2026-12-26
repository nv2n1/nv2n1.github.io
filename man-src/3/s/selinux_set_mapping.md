---
title: "selinux_set_mapping(3)"
name: "selinux_set_mapping"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selinux_set_mapping/"
description: "selinux_set_mapping – establish dynamic object class and permission mapping"
---

<p>selinux_set_mapping – establish dynamic object class and permission mapping</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
struct security_class_mapping {
	const char *name;
	const char *perms[];
};
int selinux_set_mapping(const struct security_class_mapping
    *map);</code></pre><h2>DESCRIPTION</h2>
<p><b>selinux_set_mapping</b>() establishes a mapping from a user-provided ordering of object classes and permissions to the numbers actually used by the loaded system policy. If using this function, applications should also set a <b>SELINUX_CB_POLICYLOAD</b> callback via <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a>(3)</b> that calls this function again upon a policy reload to re-create the mapping in case the class or permission values change in the new policy. Generally it is preferred to instead use <b><a href="/docs/linux/man/3-selinux_check_access/">selinux_check_access</a>(3)</b> instead of <b><a href="/docs/linux/man/3-avc_has_perm/">avc_has_perm</a>(3)</b> or <b><a href="/docs/linux/man/3-security_compute_av/">security_compute_av</a>(3)</b> and not use this function at all.</p>
<p>After the mapping is established, all libselinux functions that operate on class and permission values take the user-provided numbers, which are determined as follows:</p>
<p>The <i>map</i> argument consists of an array of <b>security_class_mapping</b> structures, which must be terminated by a structure having a NULL name field. Except for this last structure, the <i>name</i> field should refer to the string name of an object class, and the corresponding <i>perms</i> field should refer to an array of permission bit names terminated by a NULL string.</p>
<p>The object classes named in the mapping and the bit indexes of each set of permission bits named in the mapping are numbered in order starting from 1. These numbers are the values that should be passed to subsequent libselinux calls.</p> <h2>RETURN VALUE</h2>
<p>Zero is returned on success. On error, -1 is returned and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>One of the class or permission names requested in the mapping is not present in the loaded policy.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>An attempt to allocate memory failed.</dd>
</dl> <h2>EXAMPLE</h2> <pre>struct security_class_mapping map[] = {
	{ &quot;file&quot;, { &quot;create&quot;, &quot;unlink&quot;, &quot;read&quot;, &quot;write&quot;, NULL } },
	{ &quot;socket&quot;, { &quot;bind&quot;, NULL } },
	{ &quot;process&quot;, { &quot;signal&quot;, NULL } },
	{ NULL }
};
if (selinux_set_mapping(map) &lt; 0)
	exit(1);</pre> <p>In this example, after the call has succeeded, classes <b>file</b>, <b>socket</b>, and <b>process</b> will be identified by 1, 2 and 3, respectively. Permissions <i>create</i>, <i>unlink</i>, <i>read</i>, and <i>write</i> (for the <b>file</b> class) will be identified by 1, 2, 4, and 8 respectively. Classes and permissions not listed in the mapping cannot be used.</p> <h2>AUTHOR</h2>
<p>Originally Eamon Walsh. Updated by Stephen Smalley &lt;stephen.smalley.work@gmail.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-selinux_check_access/">selinux_check_access</a></b>(3), <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a></b>(3), <b><a href="/docs/linux/man/3-avc_has_perm/">avc_has_perm</a></b>(3), <b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>
