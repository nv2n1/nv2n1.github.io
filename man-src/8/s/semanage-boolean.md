---
title: "semanage-boolean(8)"
name: "semanage-boolean"
section: "8"
letter: "s"
url: "/docs/linux/man/8-semanage-boolean/"
description: "semanage-boolean – SELinux Policy Management boolean tool"
---

<p>semanage-boolean &#8211; SELinux Policy Management boolean tool</p>
<h2>Synopsis</h2>
<p><code>semanage boolean [-h] [-n] [-N] [-S STORE] [ --extract | --deleteall | --list [-C] | --modify ( --on | --off ) boolean ]</code> </p>
<h2>Description</h2>
<p>semanage is used to configure certain elements of SELinux policy without requiring modification to or recompilation from policy sources. semanage boolean command controls the settings of booleans in SELinux policy. booleans are if-then-else rules written in SELinux Policy. They can be used to customize the way that SELinux Policy rules effect a confined domain.</p>
<h2>Options</h2>
<dl>
<dt><i>-h, --help</i></dt>
<dd>show this help message and exit</dd>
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
<dd>Disable the boolean </dd>
</dl>
<h2>Example</h2>
<pre>Turn on the apache can send mail boolan
# semanage boolean -m --on httpd_can_sendmail
List customized booleans
# semanage boolean -l -C</pre>
<h2>See Also</h2>
<p><code>selinux (8),</code> <code>semanage (8)</code> <code>setsebool (8)</code> <code>getsebool (8)</code> </p>
<h2>Author</h2>
<p>This man page was written by Daniel Walsh &lt;dwalsh [at] redhat.com&gt;</p>
