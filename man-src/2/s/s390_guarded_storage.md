---

title: "s390_guarded_storage(2)"
name: "s390_guarded_storage"
section: "2"
letter: "s"
url: "/docs/linux/man/2-s390_guarded_storage/"
description: "s390_guarded_storage – operations with z/Architecture guarded storage facility"
---

<p>s390_guarded_storage – operations with z/Architecture guarded storage facility</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/guarded_storage.h&gt; /* Definition of GS_* constants */
#include &lt;sys/syscall.h&gt;         /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_s390_guarded_storage, int command,
            struct gs_cb *gs_cb);</code></pre><p>Note: glibc provides no wrapper for s390_guarded_storage(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p>The <b>s390_guarded_storage</b>() system call enables the use of the Guarded Storage Facility (a z/Architecture-specific feature) for user-space processes.</p>
<p>The guarded storage facility is a hardware feature that allows marking up to 64 memory regions (as of z14) as guarded; reading a pointer with a newly introduced &quot;Load Guarded&quot; (LGG) or &quot;Load Logical and Shift Guarded&quot; (LLGFSG) instructions will cause a range check on the loaded value and invoke a (previously set up) user-space handler if one of the guarded regions is affected.</p>
<p>The <i>command</i> argument indicates which function to perform. The following commands are supported:</p>
<dl> 
<dt><b>GS_ENABLE</b></dt> 
<dd>Enable the guarded storage facility for the calling task. The initial content of the guarded storage control block will be all zeros. After enablement, user-space code can use the &quot;Load Guarded Storage Controls&quot; (LGSC) instruction (or the <b>load_gs_cb</b>() function wrapper provided in the <i>asm/guarded_storage.h</i> header) to load an arbitrary control block. While a task is enabled, the kernel will save and restore the calling content of the guarded storage registers on context switch.</dd> 
<dt><b>GS_DISABLE</b></dt> 
<dd>Disables the use of the guarded storage facility for the calling task. The kernel will cease to save and restore the content of the guarded storage registers, the task-specific content of these registers is lost.</dd> 
<dt><b>GS_SET_BC_CB</b></dt> 
<dd>Set a broadcast guarded storage control block to the one provided in the <i>gs_cb</i> argument. This is called per thread and associates a specific guarded storage control block with the calling task. This control block will be used in the broadcast command <b>GS_BROADCAST</b>.</dd> 
<dt><b>GS_CLEAR_BC_CB</b></dt> 
<dd>Clears the broadcast guarded storage control block. The guarded storage control block will no longer have the association established by the <b>GS_SET_BC_CB</b> command.</dd> 
<dt><b>GS_BROADCAST</b></dt> 
<dd>Sends a broadcast to all thread siblings of the calling task. Every sibling that has established a broadcast guarded storage control block will load this control block and will be enabled for guarded storage. The broadcast guarded storage control block is consumed; a second broadcast without a refresh of the stored control block with <b>GS_SET_BC_CB</b> will not have any effect.</dd>
</dl>
<p>The <i>gs_cb</i> argument specifies the address of a guarded storage control block structure and is currently used only by the <b>GS_SET_BC_CB</b> command; all other aforementioned commands ignore this argument.</p> <h2>RETURN VALUE</h2>
<p>On success, the return value of <b>s390_guarded_storage</b>() is 0.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>command</i> was <b>GS_SET_BC_CB</b> and the copying of the guarded storage control block structure pointed by the <i>gs_cb</i> argument has failed.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value provided in the <i>command</i> argument was not valid.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd><i>command</i> was one of <b>GS_ENABLE</b> or <b>GS_SET_BC_CB</b>, and the allocation of a new guarded storage control block has failed.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The guarded storage facility is not supported by the hardware.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux on s390.</p> <h2>HISTORY</h2>
<p>Linux 4.12, System z14.</p> <h2>NOTES</h2>
<p>The description of the guarded storage facility along with related instructions and Guarded Storage Control Block and Guarded Storage Event Parameter List structure layouts is available in &quot;z/Architecture Principles of Operations&quot; beginning from the twelfth edition.</p>
<p>The <i>gs_cb</i> structure has a field <i>gsepla</i> (Guarded Storage Event Parameter List Address), which is a user-space pointer to a Guarded Storage Event Parameter List structure (that contains the address of the aforementioned event handler in the <i>gseha</i> field), and its layout is available as a <b>gs_epl</b> structure type definition in the <i>asm/guarded_storage.h</i> header.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2)</p>
