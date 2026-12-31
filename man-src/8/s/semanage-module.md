---
title: "semanage-module(8)"
name: "semanage-module"
section: "8"
letter: "s"
url: "/docs/linux/man/8-semanage-module/"
description: "semanage-module – SELinux Policy Management module mapping tool"
---

<p><b>semanage-module - SELinux Policy Management module mapping tool</b></p> <h2>SYNOPSIS</h2>
<pre><code>semanage module [-h] [-n] [-N] [-S STORE] (-a | -r | -e | -d | --extract | --list [-C] | --deleteall) [module_name]</code></pre><h2>DESCRIPTION</h2>
<p>semanage is used to configure certain elements of SELinux policy without requiring modification to or recompilation from policy sources. <b>semanage module</b> installs, removes, disables, or enables SELinux Policy modules.</p>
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
<dt><i>-a, --add</i></dt> 
<dd>Install specified module. Accepts both binary policy files (.pp) and CIL source files</dd> 
<dt><i>-r, --remove</i></dt> 
<dd>Remove specified module</dd> 
<dt><i>-D, --deleteall</i></dt> 
<dd>Remove all local customizations related to modules</dd> 
<dt><i>-d --disable</i></dt> 
<dd>Disable specified module</dd> 
<dt><i>-e --enable</i></dt> 
<dd>Enable specified module</dd> 
<dt><i>-E, --extract</i></dt> 
<dd>Extract customizable commands, for use within a transaction</dd> 
<dt><i>-l, --list</i></dt> 
<dd>List records of the specified object type</dd> 
<dt><i>-C, --locallist</i></dt> 
<dd>List local customizations  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>List all modules
# semanage module -l
Disable unconfined module
# semanage module --disable unconfined
Install custom apache policy module (same as #semodule -i myapache.pp)
# semanage module -a myapache.pp
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/8-semanage/">semanage</a></b>(8), <b><a href="/docs/linux/man/8-semodule/">semodule</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Daniel Walsh &lt;dwalsh@redhat.com&gt;</p>
