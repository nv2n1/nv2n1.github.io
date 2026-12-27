---
title: "seccomp_notify_id_valid(3)"
name: "seccomp_notify_id_valid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-seccomp_notify_id_valid/"
description: "seccomp_notify_alloc, seccomp_notify_free, seccomp_notify_receive, seccomp_notify_respond, seccomp_notify_id_valid, seccomp_notify_fd – Manage seccomp notifications"
---

<p>seccomp_notify_alloc, seccomp_notify_free, seccomp_notify_receive, seccomp_notify_respond, seccomp_notify_id_valid, seccomp_notify_fd – Manage seccomp notifications</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;seccomp.h&gt;
int seccomp_notify_alloc(struct seccomp_notif **req, struct seccomp_notif_resp **resp)
void seccomp_notify_free(struct seccomp_notif *req, struct seccomp_notif_resp *resp)
int seccomp_notify_receive(int fd, struct seccomp_notif *req)
int seccomp_notify_respond(int fd, struct seccomp_notif_resp *resp)
int seccomp_notify_id_valid(int fd, uint64_t id)
int seccomp_notify_fd(const scmp_filter_ctx ctx)
Link with -lseccomp.</code></pre><h2>DESCRIPTION</h2>
<p>The <b>seccomp_notify_alloc</b>() function dynamically allocates enough memory for a seccomp notification and response. Note that one should always use these functions and not depend on the structure sizes in headers, since the size can vary depending on the kernel version. This function takes care to ask the kernel how big each structure should be, and allocates the right amount of memory. The <b>seccomp_notify_free</b>() function frees memory allocated by <b>seccomp_notify_alloc</b>().</p>
<p>The <b>seccomp_notify_receive</b>() function receives a notification from a seccomp notify fd (obtained from <b>seccomp_notify_fd</b>()).</p>
<p>The <b>seccomp_notify_respond</b>() function sends a response to a particular notification. The id field should be the same as the id from the request, so that the kernel knows which request this response corresponds to.</p>
<p>The <b>seccomp_notify_id_valid</b>() function checks to see if the syscall from a particular notification request is still valid, i.e. if the task is still alive. See NOTES below for details on race conditions.</p>
<p>The <b>seccomp_notify_fd</b>() returns the notification fd of a filter after it has been loaded.</p> <h2>RETURN VALUE</h2>
<p>The <b>seccomp_notify_fd</b>() returns the notification fd of the loaded filter, -1 if a notification fd has not yet been created, and -EINVAL if the filter context is invalid.</p>
<p>The <b>seccomp_notify_id_valid</b>() returns 0 if the id is valid, and -ENOENT if it is not.</p>
<p>The <b>seccomp_notify_alloc</b>(), <b>seccomp_notify_receive</b>(), and <b>seccomp_notify_respond</b>() functions return zero on success, or one of the following error codes on failure:</p>
<dl> 
<dt><b>-ECANCELED</b></dt> 
<dd>There was a system failure beyond the control of the library, check the <i>errno</i> value for more information.</dd> 
<dt><b>-EFAULT</b></dt> 
<dd>Internal libseccomp failure.</dd> 
<dt><b>-ENOMEM</b></dt> 
<dd>The library was unable to allocate enough memory.</dd> 
<dt><b>-EOPNOTSUPP</b></dt> 
<dd>The library doesn't support the particular operation.</dd>
</dl> <h2>NOTES</h2>
<p>Care should be taken to avoid two different time of check/time of use errors. First, after opening any resources relevant to the pid for a notification (e.g. /proc/pid/mem for reading tracee memory to make policy decisions), applications should call <b>seccomp_notify_id_valid</b>() to make sure that the resources the application has opened correspond to the right pid, i.e. that the pid didn't die and a different task take its place.</p>
<p>Second, the classic time of check/time of use issue with seccomp memory should also be avoided: applications should copy any memory they wish to use to make decisions from the tracee into its own address space before applying any policy decisions, since a multi-threaded tracee may edit the memory at any time, including after it's used to make a policy decision.</p>
<p>A complete example of how to avoid these two races is available in the Linux Kernel source tree at <b>/samples/seccomp/user-trap.c.</b></p> <h2>AUTHOR</h2>
<p>Tycho Andersen &lt;tycho@tycho.ws&gt;</p>
