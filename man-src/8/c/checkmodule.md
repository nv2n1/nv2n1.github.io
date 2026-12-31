---
title: "checkmodule(8)"
name: "checkmodule"
section: "8"
letter: "c"
url: "/docs/linux/man/8-checkmodule/"
description: "checkmodule – SELinux policy module compiler"
---

<p>checkmodule – SELinux policy module compiler</p> <h2>SYNOPSIS</h2>
<pre><code>checkmodule [-h] [-b] [-c policy_version] [-C] [-E] [-m] [-M] [-N] [-L] [-U handle_unknown] [-V] [-o output_file] [input_file]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes the <b>checkmodule</b> command.</p>
<p><b>checkmodule</b> is a program that checks and compiles a SELinux security policy module into a binary representation. It can generate either a base policy module (default) or a non-base policy module (-m option); typically, you would build a non-base policy module to add to an existing module store that already has a base module provided by the base policy. Use <b><a href="/docs/linux/man/8-semodule_package/">semodule_package</a>(8)</b> to combine this module with its optional file contexts to create a policy package, and then use <b><a href="/docs/linux/man/8-semodule/">semodule</a>(8)</b> to install the module package into the module store and load the resulting policy.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b,--binary</b></dt> 
<dd>Read an existing binary policy module file rather than a source policy module file. This option is a development/debugging aid.</dd> 
<dt><b>-C,--cil</b></dt> 
<dd>Write CIL policy file rather than binary policy file.</dd> 
<dt><b>-E,--werror</b></dt> 
<dd>Treat warnings as errors</dd> 
<dt><b>-h,--help</b></dt> 
<dd>Print usage.</dd> 
<dt><b>-m</b></dt> 
<dd>Generate a non-base policy module.</dd> 
<dt><b>-M,--mls</b></dt> 
<dd>Enable the MLS/MCS support when checking and compiling the policy module.</dd> 
<dt><b>-N,--disable-neverallow</b></dt> 
<dd>Do not check neverallow rules.</dd> 
<dt><b>-L,--line-marker-for-allow</b></dt> 
<dd>Output line markers for allow rules, in addition to neverallow rules. This option increases the size of the output CIL policy file, but the additional line markers helps debugging, especially neverallow failure reports. Can only be used when writing a CIL policy file.</dd> 
<dt><b>-V,--version</b></dt> 
<dd>Show policy versions created by this program.</dd> 
<dt><b>-o,--output filename</b></dt> 
<dd>Write a binary policy module file to the specified filename. Otherwise, checkmodule will only check the syntax of the module source file and will not generate a binary module at all.</dd> 
<dt><b>-U,--handle-unknown &lt;action&gt;</b></dt> 
<dd>Specify how the kernel should handle unknown classes or permissions (deny, allow or reject).</dd> 
<dt><b>-c policyvers</b></dt> 
<dd>Specify the policy version, defaults to the latest.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre># Build a MLS/MCS-enabled non-base policy module.
$ checkmodule -M -m httpd.te -o httpd.mod</pre>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-semodule/">semodule</a>(8), <a href="/docs/linux/man/8-semodule_package/">semodule_package</a>(8)</b> SELinux Reference Policy documentation at https://github.com/SELinuxProject/refpolicy/wiki</p>

 <h2>AUTHOR</h2>
<p>This manual page was copied from the checkpolicy man page written by Árpád Magosányi &lt;mag@bunuel.tii.matav.hu&gt;, and edited by Dan Walsh &lt;dwalsh@redhat.com&gt;.</p>
