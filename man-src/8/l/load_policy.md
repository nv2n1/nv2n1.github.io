---
title: "load_policy(8)"
name: "load_policy"
section: "8"
letter: "l"
url: "/docs/linux/man/8-load_policy/"
description: "load_policy – load a new SELinux policy into the kernel"
---

<p>load_policy – load a new SELinux policy into the kernel</p>
 <h2>SYNOPSIS</h2>
<pre><code>load_policy [-qi]</code></pre><h2>DESCRIPTION</h2>
<p>load_policy loads the installed policy file into the kernel. The existing policy boolean values are automatically preserved across policy reloads rather than being reset to the default values in the policy file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-q</b></dt> 
<dd>suppress warning messages.</dd> 
<dt><b>-i</b></dt> 
<dd>initial policy load. Only use this if this is the first time policy is being loaded since boot (usually called from initramfs).  </dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success</dd> 
<dt><b>1</b></dt> 
<dd>Invalid option</dd> 
<dt><b>2</b></dt> 
<dd>Policy load failed</dd> 
<dt><b>3</b></dt> 
<dd>Initial policy load failed and enforcing mode requested</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-booleans/">booleans</a></b>(8)</p> <h2>AUTHORS</h2>
<pre>This manual page was written by Dan Walsh &lt;dwalsh@redhat.com&gt;.
The program was written by Stephen Smalley &lt;stephen.smalley.work@gmail.com&gt;.</pre>
