---
title: "xenstore-chmod(1)"
name: "xenstore-chmod"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xenstore-chmod/"
description: "xenstore-chmod – set the permissions of a Xenstore key"
---

<p>xenstore-chmod – set the permissions of a Xenstore key</p> <h2>SYNOPSIS</h2>
<pre><code>xenstore-chmod [OPTION]... [KEY] [PERM]...</code></pre><h2>DESCRIPTION</h2>
<p>Sets the permissions of the Xenstore <i>KEY</i>.</p>
<p><i>PERM</i> has the format <i>LD</i>, where <i>L</i> is a letter for the type of permission and <i>D</i> is the corresponding domain ID.</p>
<p>The types of permission are:</p>
<dl> 
<dt><b>r</b></dt> 
<dd>read</dd> 
<dt><b>w</b></dt> 
<dd>write</dd> 
<dt><b>b</b></dt> 
<dd>read and write (both)</dd> 
<dt><b>n</b></dt> 
<dd>no access</dd>
</dl>
<p>The first permission entry is the domain owning the key (the owner) <i>and</i> the permissions for any domain not explicitly listed in subsequent entries. The key owner always has full access (read, write, and set permissions).</p>
<dl> 
<dt><b>-r</b></dt> 
<dd>Apply the permissions to the key and all its <i>children</i>.</dd> 
<dt><b>-u</b></dt> 
<dd>Apply the permissions to the key and all its <i>parents</i>.</dd>
</dl> <h2>BUGS</h2>
<p>Send bugs to xen-devel@lists.xenproject.org, see https://wiki.xenproject.org/wiki/Reporting_Bugs_against_Xen_Project on how to send bug reports.</p>
