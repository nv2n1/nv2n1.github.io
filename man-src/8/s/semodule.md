---
title: "semodule(8)"
name: "semodule"
section: "8"
letter: "s"
url: "/docs/linux/man/8-semodule/"
description: "semodule – Manage SELinux policy modules."
---

<p>semodule – Manage SELinux policy modules.</p>
 <h2>SYNOPSIS</h2>
<pre><code>semodule [option]... MODE...</code></pre><h2>DESCRIPTION</h2>
<p>semodule is the tool used to manage SELinux policy modules, including installing, upgrading, listing and removing modules. semodule may also be used to force a rebuild of policy from the module store and/or to force a reload of policy without performing any other transaction. semodule acts on module packages created by semodule_package. Conventionally, these files have a .pp suffix (policy package), although this is not mandated in any way.</p>
 <h2>MODES</h2>
<dl> 
<dt><b>-R, --reload</b></dt> 
<dd>force a reload of policy</dd> 
<dt><b>-B, --build</b></dt> 
<dd>force a rebuild of policy (also reloads unless -n is used)</dd> 
<dt><b>--refresh</b></dt> 
<dd>Like --build, but reuses existing linked policy if no changes to module files are detected (by comparing with checksum from the last transaction). One can use this instead of -B to ensure that any changes to the module store done by an external tool (e.g. a package manager) are applied, while automatically skipping the module re-linking if there are no module changes.</dd> 
<dt><b>-D, --disable_dontaudit</b></dt> 
<dd>Temporarily remove dontaudits from policy. Reverts whenever policy is rebuilt</dd> 
<dt><b>-i,--install=MODULE_PKG</b></dt> 
<dd>install/replace a module package</dd> 
<dt><b>-u,--upgrade=MODULE_PKG</b></dt> 
<dd>deprecated, alias for --install</dd> 
<dt><b>-b,--base=MODULE_PKG</b></dt> 
<dd>deprecated, alias for --install</dd> 
<dt><b>-r,--remove=MODULE_NAME</b></dt> 
<dd>remove existing module at desired priority (defaults to -X 400)</dd> 
<dt><b>-l[KIND],--list-modules[=KIND]</b></dt> 
<dd>display list of installed modules (other than base)</dd> 
<dt><b>KIND:</b></dt> 
 
<dt>standard</dt> 
<dd>list highest priority, enabled, non-base modules</dd> 
<dt>full</dt> 
<dd>list all modules</dd> 
<dt><b>-X,--priority=PRIORITY</b></dt> 
<dd>set priority for following operations (1-999)</dd> 
<dt><b>-e,--enable=MODULE_NAME</b></dt> 
<dd>enable module</dd> 
<dt><b>-d,--disable=MODULE_NAME</b></dt> 
<dd>disable module</dd> 
<dt><b>-E,--extract=MODULE_PKG</b></dt> 
<dd>Extract a module from the store as an HLL or CIL file to the current directory. A module is extracted as HLL by default. The name of the module written is &lt;module-name&gt;.&lt;lang_ext&gt;</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s,--store</b></dt> 
<dd>name of the store to operate on</dd> 
<dt><b>-n,--noreload,-N</b></dt> 
<dd>do not reload policy after commit</dd> 
<dt><b>-h,--help</b></dt> 
<dd>prints help message and quit</dd> 
<dt><b>-P,--preserve_tunables</b></dt> 
<dd>Preserve tunables in policy</dd> 
<dt><b>-C,--ignore-module-cache</b></dt> 
<dd>Recompile CIL modules built from HLL files</dd> 
<dt><b>-g,--config=PATH</b></dt> 
<dd>use an alternate path for the semanage config</dd> 
<dt><b>-p,--path</b></dt> 
<dd>Use an alternate path for the policy root</dd> 
<dt><b>-S,--store-path</b></dt> 
<dd>Use an alternate path for the policy store root</dd> 
<dt><b>-v,--verbose</b></dt> 
<dd>be verbose</dd> 
<dt><b>-c,--cil</b></dt> 
<dd>Extract module as a CIL file. This only affects the --extract option and only modules listed in --extract after this option.</dd> 
<dt><b>-H,--hll</b></dt> 
<dd>Extract module as an HLL file. This only affects the --extract option and only modules listed in --extract after this option.</dd> 
<dt><b>-m,--checksum</b></dt> 
<dd>Add SHA256 checksum of modules to the list output.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre># Install or replace a base policy package.
$ semodule -b base.pp
# Install or replace a non-base policy package.
$ semodule -i httpd.pp
# Install or replace all non-base modules in the current directory.
# This syntax can be used with -i/u/r/E, but no other option can be entered after the module names
$ semodule -i *.pp
# Install or replace all modules in the current directory.
$ ls *.pp | grep -Ev &quot;base.pp|enableaudit.pp&quot; | xargs /usr/sbin/semodule -b base.pp -i
# List non-base modules.
$ semodule -l
# List all modules including priorities
$ semodule -lfull
# Remove a module at priority 100
$ semodule -X 100 -r wireshark
# Turn on all AVC Messages for which SELinux currently is &quot;dontaudit&quot;ing.
$ semodule -DB
# Turn &quot;dontaudit&quot; rules back on.
$ semodule -B
# Disable a module (all instances of given module across priorities will be disabled).
$ semodule -d alsa
# Install a module at a specific priority.
$ semodule -X 100 -i alsa.pp
# Set an alternate path for the policy root
$ semodule -B -p &quot;/tmp&quot;
# Set an alternate path for the policy store root
$ semodule -B -S &quot;/tmp/var/lib/selinux&quot;
# Write the HLL version of puppet and the CIL version of wireshark
# modules at priority 400 to the current working directory
$ semodule -X 400 --hll -E puppet --cil -E wireshark
# Check whether a module in &quot;localmodule.pp&quot; file is same as installed module &quot;localmodule&quot;
$ /usr/libexec/selinux/hll/pp localmodule.pp | sha256sum
$ semodule -l -m | grep localmodule
# Translate binary module file into CIL (useful for debugging installation errors)
$ /usr/libexec/selinux/hll/pp alsa.pp &gt; alsa.cil</pre>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-checkmodule/">checkmodule</a></b>(8), <b><a href="/docs/linux/man/8-semodule_package/">semodule_package</a></b>(8)</p> <h2>AUTHORS</h2>
<pre>This manual page was written by Dan Walsh &lt;dwalsh@redhat.com&gt;.
The program was written by Karl MacMillan &lt;kmacmillan@tresys.com&gt;, Joshua Brindle &lt;jbrindle@tresys.com&gt;, Jason Tang &lt;jtang@tresys.com&gt;</pre>
