---
title: "chcat(8)"
name: "chcat"
section: "8"
letter: "c"
url: "/docs/linux/man/8-chcat/"
description: "chcat – change SELinux security categories of files/users"
---

<p>chcat – change SELinux security categories of files/users</p> <h2>SYNOPSIS</h2>
<pre><code>chcat category file...
chcat -l category user...
chcat [[+|-]category...] file...
chcat -l [[+|-]category...] user...
chcat [-d] file...
chcat -l [-d] user...
chcat -L [ -l ] [ user ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Use +/- to add/remove categories from a <i>file</i> or <i>user</i> (only a single category can be specified at a time). Or specify the desired list/range of categories to be applied (replacing the existing categories).</p>
<p><b>Note:</b> When removing a category you must specify '--' on the command line before using the -Category syntax. This tells the command that you have finished entering options and are now specifying a category name instead.</p>

<dl> 
<dt><b>-d</b></dt> 
<dd>delete all categories from given FILE/USER.</dd> 
<dt><b>-L</b></dt> 
<dd>list available categories.</dd> 
<dt><b>-l</b></dt> 
<dd>Tells chcat to operate on users instead of files.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>Replace categories of user &quot;test&quot; with c0.c6
# chcat -l c0.c6 test
Add category c1023 to user &quot;test&quot;
# chcat -l +c1023 test
Remove category c5 from file &quot;file&quot;
# chcat -- -c5 file
Remove all categories from file &quot;file&quot;
# chcat -d file
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt><a href="/docs/linux/man/1-chcon/">chcon</a>(1), <a href="/docs/linux/man/8-selinux/">selinux</a>(8), <a href="/docs/linux/man/8-semanage/">semanage</a>(8)</dt> 

</dl>
<p>When operating on files this script wraps the chcon command.</p> <h2>FILES</h2>
<p>/etc/selinux/{SELINUXTYPE}/setrans.conf <br/> /etc/selinux/{SELINUXTYPE}/seusers</p>
