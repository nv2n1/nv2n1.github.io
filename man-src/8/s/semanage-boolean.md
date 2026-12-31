---
title: "semanage-boolean(8)"
name: "semanage-boolean"
section: "8"
letter: "s"
url: "/docs/linux/man/8-semanage-boolean/"
description: "semanage-boolean – SELinux Policy Management boolean tool"
---

<p>semanage-boolean – SELinux Policy Management boolean tool</p> <h2>SYNOPSIS</h2>
<pre><code>semanage boolean [-h] [-n] [-N] [-S STORE] [ --extract | --deleteall | --list [-C] | --modify ( --on | --off ) boolean ]</code></pre><h2>DESCRIPTION</h2>
<p>semanage is used to configure certain elements of SELinux policy without requiring modification to or recompilation from policy sources. <b>semanage boolean</b> command controls the settings of booleans in SELinux policy. Booleans are if-then-else rules written in SELinux Policy. They can be used to customize the way that SELinux Policy rules effect a confined domain.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-h, --help</i></dt> 
<dd>Show this help message and exit</dd> 
<dt><i>-n, --noheading</i></dt> 
<dd>Do not print heading when listing the specified object type</dd> 
<dt><i>-N, --noreload</i></dt> 
<dd>Do not reload policy after commit</dd> 
<dt><i>-S STORE, --store STORE</i></dt> 
<dd>Select an alternate SELinux Policy Store to manage</dd> 
<dt><i>-C, --locallist</i></dt> 
<dd>List local customizations</dd> 
<dt><i>-m, --modify</i></dt> 
<dd>Modify a record of the specified object type</dd> 
<dt><i>-l, --list</i></dt> 
<dd>List records of the specified object type</dd> 
<dt><i>-E, --extract</i></dt> 
<dd>Extract customizable commands, for use within a transaction</dd> 
<dt><i>-D, --deleteall</i></dt> 
<dd>Remove all local customizations</dd> 
<dt><i>-1, --on</i></dt> 
<dd>Enable the boolean</dd> 
<dt><i>-0, --off</i></dt> 
<dd>Disable the boolean  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>Turn on the &quot;apache can send mail&quot; boolean (persistent version of #setsebool httpd_can_sendmail on)
# semanage boolean -m --on httpd_can_sendmail
List customized booleans
# semanage boolean -l -C
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/8-semanage/">semanage</a></b>(8), <b><a href="/docs/linux/man/8-setsebool/">setsebool</a></b>(8), <b><a href="/docs/linux/man/8-getsebool/">getsebool</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Daniel Walsh &lt;dwalsh@redhat.com&gt;</p>
