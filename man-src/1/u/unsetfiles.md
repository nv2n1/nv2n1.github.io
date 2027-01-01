---
title: "unsetfiles(1)"
name: "unsetfiles"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unsetfiles/"
description: "unsetfiles – Remove SELinux file security contexts."
---

<p>unsetfiles – Remove SELinux file security contexts.</p> <h2>SYNOPSIS</h2>
<pre><code>unsetfiles [-hnrvx] pathname ...</code></pre><h2>DESCRIPTION</h2>
<p>This program removes the SELinux file security contexts of files. It can help cleaning extended file attributes after disabling SELinux.</p>
<p><b>unsetfiles</b> will only work on SELinux disabled systems, since removing file security contexts is not supported by SELinux.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show usage information and exit.</dd> 
<dt><b>-n</b></dt> 
<dd>Do not actually remove any SELinux file security contexts.</dd> 
<dt><b>-r</b></dt> 
<dd>Remove SELinux file security contexts recursive.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose about performed actions.</dd> 
<dt><b>-x</b></dt> 
<dd>Do not cross filesystem boundaries.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>pathname</i> ...</dt> 
<dd>One or more path names to operate on.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-restorecon/">restorecon</a></b>(8), <b><a href="/docs/linux/man/8-setfiles/">setfiles</a></b>(8)</p>
 <h2>AUTHORS</h2>
<pre>Christian Göttsche (cgzones@googlemail.com)</pre>
