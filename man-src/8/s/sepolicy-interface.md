---
title: "sepolicy-interface(8)"
name: "sepolicy-interface"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sepolicy-interface/"
description: "sepolicy-interface – Print interface information based on the installed SELinux Policy"
---

<p>sepolicy-interface &#8211; Print interface information based on the installed SELinux Policy </p>
<h2>Synopsis</h2>
<p><code>sepolicy interface [-h] [-c] [-v] [-a | -u | -l | -i INTERFACE [INTERFACE &#8230; ]]</code> </p>
<h2>Description</h2>
<p>Use sepolicy interface to print interfaces information based on SELinux Policy. </p>
<h2>Options</h2>
<dl>
<dt><i>-a, --list_admin</i></dt>
<dd>List all domains with admin interface</dd>
<dt><i>-c, --compile</i></dt>
<dd>Test compile of interfaces</dd>
<dt><i>-h, --help </i></dt>
<dd>Display help message</dd>
<dt><i>-i, --interface</i></dt>
<dd>Interface(s) to be displayed</dd>
<dt><i>-l, --list</i></dt>
<dd>List all interfaces</dd>
<dt><i>-u, --list_user</i></dt>
<dd>List all domains with SELinux user role interface</dd>
<dt><i>-v, --verbose</i></dt>
<dd>Display extended information about the interface including parameters and desctiprion if available. </dd>
</dl>
<h2>Author</h2>
<p>This man page was written by Daniel Walsh &lt;dwalsh [at] redhat.com&gt;</p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/8-sepolicy/">sepolicy</a>(8), <a href="/docs/linux/man/8-selinux/">selinux</a>(8) </p>
