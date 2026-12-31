---
title: "checkpolicy(8)"
name: "checkpolicy"
section: "8"
letter: "c"
url: "/docs/linux/man/8-checkpolicy/"
description: "checkpolicy – SELinux policy compiler"
---

<p>checkpolicy – SELinux policy compiler</p> <h2>SYNOPSIS</h2>
<pre><code>checkpolicy [-b[F]] [-C] [-d] [-U handle_unknown (allow,deny,reject)] [-M] [-N] [-L] [-c policyvers] [-o output_file|-] [-S] [-t target_platform (selinux,xen)] [-O] [-E] [-V] [input_file]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes the <b>checkpolicy</b> command.</p>
<p><b>checkpolicy</b> is a program that checks and compiles a SELinux security policy configuration into a binary representation that can be loaded into the kernel. If no input file name is specified, <b>checkpolicy</b> will attempt to read from policy.conf or policy, depending on whether the -b flag is specified.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b,--binary</b></dt> 
<dd>Read an existing binary policy file rather than a source policy.conf file.</dd> 
<dt><b>-F,--conf</b></dt> 
<dd>Write policy.conf file rather than binary policy file. Can only be used with binary policy file.</dd> 
<dt><b>-C,--cil</b></dt> 
<dd>Write CIL policy file rather than binary policy file.</dd> 
<dt><b>-d,--debug</b></dt> 
<dd>Enter debug mode after loading the policy.</dd> 
<dt><b>-U,--handle-unknown &lt;action&gt;</b></dt> 
<dd>Specify how the kernel should handle unknown classes or permissions (deny, allow or reject).</dd> 
<dt><b>-M,--mls</b></dt> 
<dd>Enable the MLS policy when checking and compiling the policy.</dd> 
<dt><b>-N,--disable-neverallow</b></dt> 
<dd>Do not check neverallow rules.</dd> 
<dt><b>-L,--line-marker-for-allow</b></dt> 
<dd>Output line markers for allow rules, in addition to neverallow rules. This option increases the size of the output CIL policy file, but the additional line markers helps debugging, especially neverallow failure reports. Can only be used when writing a CIL policy file.</dd> 
<dt><b>-c policyvers</b></dt> 
<dd>Specify the policy version, defaults to the latest.</dd> 
<dt><b>-o,--output filename</b></dt> 
<dd>Write a policy file (binary, policy.conf, or CIL policy) to the specified filename. If - is given as filename, write it to standard output.</dd> 
<dt><b>-S,--sort</b></dt> 
<dd>Sort ocontexts before writing out the binary policy. This option makes output of checkpolicy consistent with binary policies created by semanage and secilc.</dd> 
<dt><b>-t,--target</b></dt> 
<dd>Specify the target platform (selinux or xen).</dd> 
<dt><b>-O,--optimize</b></dt> 
<dd>Optimize the final kernel policy (remove redundant rules).</dd> 
<dt><b>-E,--werror</b></dt> 
<dd>Treat warnings as errors</dd> 
<dt><b>-V,--version</b></dt> 
<dd>Show version information.</dd> 
<dt><b>-h,--help</b></dt> 
<dd>Show usage information.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>Generate policy.conf based on the system policy
# checkpolicy -b -M -F /etc/selinux/targeted/policy/policy.33 -o policy.conf
Recompile system policy so that unknown permissions are denied (uses policy.conf from ^^).
Note that binary policy extension represents its version, which is subject to change
# checkpolicy -M -U deny -o /etc/selinux/targeted/policy/policy.33 policy.conf
# load_policy
Generate CIL representation of current system policy
# checkpolicy -b -M -C /etc/selinux/targeted/policy/policy.33 -o policy.out
</pre> <h2>SEE ALSO</h2>
<p>SELinux Reference Policy documentation at https://github.com/SELinuxProject/refpolicy/wiki</p>

 <h2>AUTHOR</h2>
<p>This manual page was written by Árpád Magosányi &lt;mag@bunuel.tii.matav.hu&gt;, and edited by Stephen Smalley &lt;stephen.smalley.work@gmail.com&gt;. The program was written by Stephen Smalley &lt;stephen.smalley.work@gmail.com&gt;.</p>
