---
title: "io_uring_prep_cmd_discard(3)"
name: "io_uring_prep_cmd_discard"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_cmd_discard/"
description: "io_uring_prep_cmd_discard – prepare a discard command"
---

<p>io_uring_prep_cmd_discard – prepare a discard command</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_cmd_discard(struct io_uring_sqe *sqe,
                          int fd,
                          uint64_t offset,
                          uint64_t nbytes);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_cmd_discard</b>(3) function prepares a discard command request. The submission queue entry <i>sqe</i> is setup to use the file descriptor <i>fd</i> to start discarding <i>nbytes</i> at the specified <i>offset</i>.</p>
<p>The command is an asynchronous equivalent of <b>BLOCK_URING_CMD_DISCARD</b> ioctl with a few differences. It allows multiple parallel discards, and it does not exclude concurrent writes and reads. As a result, it may lead to races for the data on the disk, if the application has IO inflight for the same ranges that the discard operates on. It's the user's responsibility to account for that. Furthermore, only best efforts are done to invalidate page caches. The user has to make sure that no other inflight requests are modifying or reading the range(s). If that is the case, it might result in stale page cache and data inconsistencies.</p>
<p>Available since 6.12.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. On success, this field will be set to <b>0 .</b> On error, a negative error value is returned. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3),</p>
