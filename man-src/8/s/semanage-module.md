---
title: "semanage-module(8)"
name: "semanage-module"
section: "8"
letter: "s"
url: "/docs/linux/man/8-semanage-module/"
description: "semanage-module – SELinux Policy Management module mapping tool"
---

<p><code>semanage-module -- SELinux Policy Management module mapping tool</code></p>
<h2>Synopsis</h2>
<p><code>semanage module [-h] [-n] [-N] [-S STORE] (-a | -r | -e | -d | --extract | --list [-C] | --deleteall) [module_name]</code> </p>
<h2>Description</h2>
<p>semanage is used to configure certain elements of SELinux policy without requiring modification to or recompilation from policy sources. semanage module installs, removes, disables SELinux Policy modules. </p>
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
<dt><i>-a, --add</i></dt>
<dd>Install specified module</dd>
<dt><i>-r, --remove</i></dt>
<dd>Remove specified module</dd>
<dt><i>-d --disable</i></dt>
<dd>Disable specified module</dd>
<dt><i>-e --enable</i></dt>
<dd>Enable specified module</dd>
<dt><i>-E, --extract</i></dt>
<dd>Extract customizable commands, for use within a transaction</dd>
<dt><i>-l, --list</i></dt>
<dd>List records of the specified object type</dd>
<dt><i>-C, --locallist</i></dt>
<dd>List local customizations </dd>
</dl>
<h2>Example</h2>
<pre>List all modules
# semanage module -l
Disable unconfined module
# semanage module --disable unconfined
Install custom apache policy module
# semanage module -a myapache</pre>
<h2>See Also</h2>
<p><code>selinux (8),</code> <code>semanage (8)</code> <code>semodule (8)</code> </p>
<h2>Author</h2>
<p>This man page was written by Daniel Walsh &lt;dwalsh [at] redhat.com&gt;</p>
