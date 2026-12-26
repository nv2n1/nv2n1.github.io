---
title: "selinux_file_context_verify(3)"
name: "selinux_file_context_verify"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selinux_file_context_verify/"
description: "selinux_file_context_verify – Compare the SELinux security context on disk to the default security context required by the policy file contexts file"
---

<p>selinux_file_context_verify – Compare the SELinux security context on disk to the default security context required by the policy file contexts file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
int selinux_file_context_verify(const char *path,
    mode_t mode);</code></pre><h2>DESCRIPTION</h2>
<p><b>selinux_file_context_verify</b>() compares the context of the specified <i>path</i> that is held on disk (in the extended attribute), to the system default entry held in the file contexts series of files.</p>
<p>The <i>mode</i> may be zero.</p>
<p>Note that the two contexts are compared for &quot;significant&quot; differences (i.e. the user component of the contexts are ignored) as shown in the <b>EXAMPLE</b> section.</p> <h2>RETURN VALUE</h2>
<p>If the contexts significantly match, 1 (one) is returned.</p>
<p>If the contexts do not match 0 (zero) is returned and <i>errno</i> is set to either <b>ENOENT</b> or <b>EINVAL</b> for the reasons listed in the <b>ERRORS</b> section, or if <i>errno</i> = 0 then the contexts did not match.</p>
<p>On failure -1 is returned and <i>errno</i> set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOTSUP</b></dt> 
<dd>if extended attributes are not supported by the file system.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>if there is no entry in the file contexts series of files or <i>path</i> does not exist.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>if the entry in the file contexts series of files or <i>path</i> are invalid, or the returned context fails validation.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>if attempt to allocate memory failed.</dd>
</dl> <h2>FILES</h2>
<p>The following configuration files (the file contexts series of files) supporting the active policy will be used (should they exist) to determine the <i>path</i> default context:</p>

<p><i>contexts/files/file_contexts</i> - This file must exist.</p><p><i>contexts/files/file_contexts.local</i> - If exists has local customizations.</p>
<p><i>contexts/files/file_contexts.homedirs</i> - If exists has users home directory customizations.</p>
<p><i>contexts/files/file_contexts.subs</i> - If exists has substitutions that are then applied to the 'in memory' version of the file contexts files.</p> <h2>EXAMPLE</h2>
<p>If the files context is:</p>
<p>unconfined_u:object_r:admin_home_t:s0</p>
<p>and the default context defined in the file contexts file is:</p>
<p>system_u:object_r:admin_home_t:s0</p>
<p>then the actual strings compared are:</p>
<p>:object_r:admin_home_t:s0 and :object_r:admin_home_t:s0</p>
<p>Therefore they will match and <b>selinux_file_context_verify</b>() will return 1.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>
