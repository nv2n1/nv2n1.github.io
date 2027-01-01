---
title: "xenhypfs(1)"
name: "xenhypfs"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xenhypfs/"
description: "xenhypfs – Xen tool to access Xen hypervisor file system"
---

<p>xenhypfs – Xen tool to access Xen hypervisor file system</p> <h2>SYNOPSIS</h2>
<pre><code>xenhypfs subcommand [options] [args]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>xenhypfs</b> program is used to access the Xen hypervisor file system. It can be used to show the available entries, to show their contents and (if allowed) to modify their contents.</p> <h2>SUBCOMMANDS</h2>
<dl> 
<dt><b>ls</b> <i>path</i></dt> 
<dd>List the available entries below <i>path</i>.</dd> 
<dt><b>cat</b> [<i>-b</i>] <i>path</i></dt> 
<dd>Show the contents of the entry specified by <i>path</i>. Non-printable characters other than white space characters (like tab, new line) will be shown as <b>\xnn</b> (<b>nn</b> being a two digit hex number) unless the option <b>-b</b> is specified.</dd> 
<dt><b>write</b> <i>path</i> <i>value</i></dt> 
<dd>Set the contents of the entry specified by <i>path</i> to <i>value</i>.</dd> 
<dt><b>tree</b></dt> 
<dd>Show all the entries of the file system as a tree.</dd>
</dl> <h2>RETURN CODES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success</dd> 
<dt><b>1</b></dt> 
<dd>Invalid usage (e.g. unknown subcommand, unknown option, missing parameter).</dd> 
<dt><b>2</b></dt> 
<dd>Entry not found while traversing the tree.</dd> 
<dt><b>3</b></dt> 
<dd>Access right violation.</dd>
</dl>
