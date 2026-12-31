---
title: "sepolicy-booleans(8)"
name: "sepolicy-booleans"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sepolicy-booleans/"
description: "sepolicy-booleans – Query SELinux Policy to see description of booleans"
---

<p>sepolicy-booleans – Query SELinux Policy to see description of booleans</p>
 <h2>SYNOPSIS</h2>
<pre><code>sepolicy booleans [-h] [ -a | -b booleanname ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>sepolicy booleans</b> will show all booleans and their descriptions, or you can choose individual booleans to display. Please make sure that selinux-policy-devel is present in your system since it contains boolean descriptions extracted from the policy source code. Otherwise <b>sepolicy booleans</b> will only show descriptions generated based on boolean names.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-h, --help</i></dt> 
<dd>Display help message</dd> 
<dt><i>-a, --all</i></dt> 
<dd>Display all boolean descriptions</dd> 
<dt><i>-b, --boolean</i></dt> 
<dd>boolean to get description  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>List descriptions of samba_create_home_dirs and samba_enable_home_dirs booleans
# sepolicy booleans -b samba_create_home_dirs samba_enable_home_dirs
</pre> <h2>AUTHOR</h2>
<p>This man page was written by Daniel Walsh &lt;dwalsh@redhat.com&gt;</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-sepolicy/">sepolicy</a>(8), <a href="/docs/linux/man/8-selinux/">selinux</a>(8), <a href="/docs/linux/man/8-getsebool/">getsebool</a>(8), <a href="/docs/linux/man/8-setsebool/">setsebool</a>(8)</p>
