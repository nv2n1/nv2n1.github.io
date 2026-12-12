---
title: "semanage-interface(8)"
name: "semanage-interface"
section: "8"
letter: "s"
url: "/docs/linux/man/8-semanage-interface/"
description: "semanage-interface – SELinux Policy Management network interface tool"
---

<p><code>semanage-interface -- SELinux Policy Management network interface tool</code></p>
<h2>Synopsis</h2>
<p><code>semanage interface [-h] [-n] [-N] [-S STORE] [ --add -t TYPE -r RANGE interface | --delete interface | --deleteall | --extract | --list [-C] | --modify -t TYPE -r RANGE interface ]</code> </p>
<h2>Description</h2>
<p>semanage is used to configure certain elements of SELinux policy without requiring modification to or recompilation from policy sources. semanage interface controls the labels assigned to network interfaces. </p>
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
<dt><i>-a, --add</i></dt>
<dd>Add a record of the specified object type</dd>
<dt><i>-d, --delete</i></dt>
<dd>Delete a record of the specified object type</dd>
<dt><i>-m, --modify</i></dt>
<dd>Modify a record of the specified object type</dd>
<dt><i>-l, --list</i></dt>
<dd>List records of the specified object type</dd>
<dt><i>-E, --extract</i></dt>
<dd>Extract customizable commands, for use within a transaction</dd>
<dt><i>-D, --deleteall</i></dt>
<dd>Remove all local customizations</dd>
<dt><i>-t TYPE, --type TYPE</i></dt>
<dd>SELinux type for the object</dd>
<dt><i>-r RANGE, --range RANGE</i></dt>
<dd>MLS/MCS Security Range (MLS/MCS Systems only) SELinux Range for SELinux login mapping defaults to the SELinux user record range. SELinux Range for SELinux user defaults to s0. </dd>
</dl>
<h2>Example</h2>
<pre>list all interface definitions
# semanage interface -l</pre>
<h2>See Also</h2>
<p><code>selinux (8),</code> <code>semanage (8)</code> </p>
<h2>Author</h2>
<p>This man page was written by Daniel Walsh &lt;dwalsh [at] redhat.com&gt;</p>
