---
title: "sepolicy-manpage(8)"
name: "sepolicy-manpage"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sepolicy-manpage/"
description: "sepolicy-manpage – Generate a man page based on the installed SELinux Policy"
---

<p>sepolicy-manpage – Generate a man page based on the installed SELinux Policy</p>
 <h2>SYNOPSIS</h2>
<pre><code>sepolicy manpage [-w] [-h] [-p PATH ] [-r ROOTDIR ] [-a | -d ]</code></pre><h2>DESCRIPTION</h2>
<p>Use <b>sepolicy manpage</b> to generate manpages based on SELinux Policy.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-a, --all</i></dt> 
<dd>Generate Man Pages for All Domains</dd> 
<dt><i>-d, --domain</i></dt> 
<dd>Generate a Man Page for the specified domain. (Supports multiple commands)</dd> 
<dt><i>-h, --help</i></dt> 
<dd>Display help message</dd> 
<dt><i>-o, --os</i></dt> 
<dd>Specify the name of the OS to be used in the man page (only affects HTML man pages)</dd> 
<dt><i>-p, --path</i></dt> 
<dd>Specify the directory to store the created man pages. (Default to /tmp)</dd> 
<dt><i>-r, --root</i></dt> 
<dd>Specify alternative root directory to generate man pages from. (Default to /)</dd> 
<dt><i>--source_files</i></dt> 
<dd>Use file_contexts and policy.xml files from the specified root directory (the alternative root needs to include both files)</dd> 
<dt><i>-w, --web</i></dt> 
<dd>Generate an additional HTML man pages for the specified domain(s)  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>Generate man pages for all available domains
# sepolicy manpage -a
Generate an HTML man page for domain alsa_t, setting the OS name to &quot;My_distro&quot;
# sepolicy manpage -o My_distro -d alsa_t -w
</pre> <h2>AUTHOR</h2>
<p>This man page was written by Daniel Walsh &lt;dwalsh@redhat.com&gt;</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-sepolicy/">sepolicy</a>(8), <a href="/docs/linux/man/8-selinux/">selinux</a>(8)</p>
