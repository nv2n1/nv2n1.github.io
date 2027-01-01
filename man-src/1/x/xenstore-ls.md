---
title: "xenstore-ls(1)"
name: "xenstore-ls"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xenstore-ls/"
description: "xenstore-ls – list Xenstore keys and values"
---

<p>xenstore-ls – list Xenstore keys and values</p> <h2>SYNOPSIS</h2>
<pre><code>xenstore-ls [OPTION]... [PATH]...</code></pre><h2>DESCRIPTION</h2>
<p>List keys, values and permissions of one or more Xenstore <i>PATH</i>s, using a nested, tree-like view.</p>
<dl> 
<dt><b>-f</b></dt> 
<dd>Show the full path for all keys.</dd> 
<dt><b>-p</b></dt> 
<dd>Show permissions of all the listed keys as comma separated list. The format of each permission is <i>LD</i>, where <i>L</i> is a letter for the type of permission and <i>D</i> is the corresponding domain ID. <p>The types of permission are:</p> </dd>
</dl> <dl> 
<dt><b>r</b></dt> 
<dd>read</dd> 
<dt><b>w</b></dt> 
<dd>write</dd> 
<dt><b>b</b></dt> 
<dd>read and write (both)</dd> 
<dt><b>n</b></dt> 
<dd>no access</dd>
</dl> <p>The first permission entry is the domain owning the key (the owner) <i>and</i> the permissions for any domain not explicitly listed in subsequent entries. The key owner always has full access (read, write, and set permissions).</p> <h2>BUGS</h2>
<p>Send bugs to xen-devel@lists.xenproject.org, see https://wiki.xenproject.org/wiki/Reporting_Bugs_against_Xen_Project on how to send bug reports.</p>
