---

title: "getseuserbyname(3)"
name: "getseuserbyname"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getseuserbyname/"
description: "getseuserbyname – get SELinux username and level for a given Linux username"
---

<p>getseuserbyname – get SELinux username and level for a given Linux username</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
int getseuserbyname(const char *linuxuser, char
    **selinuxuser, char **level);</code></pre><h2>DESCRIPTION</h2>
<p><b>getseuserbyname</b>() retrieves the SELinux username and security level associated with a given Linux username. The SELinux username and security level can then be passed to other libselinux functions such as <b><a href="/docs/linux/man/3-get_ordered_context_list_with_level/">get_ordered_context_list_with_level</a></b>(3) and <b><a href="/docs/linux/man/3-get_default_context_with_level/">get_default_context_with_level</a></b>(3).</p>
<p>The returned SELinux username and level should be freed by the caller using free.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On failure, -1 is returned and <i>errno</i> is set appropriately.</p>
<p>The errors documented for the <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) system call are also applicable here.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>
