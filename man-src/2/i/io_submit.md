---

title: "io_submit(2)"
name: "io_submit"
section: "2"
letter: "i"
url: "/docs/linux/man/2-io_submit/"
description: "io_submit – submit asynchronous I/O blocks for processing"
---

<p>io_submit – submit asynchronous I/O blocks for processing</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/aio_abi.h&gt;
#include &lt;sys/syscall.h&gt;    /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_io_submit, aio_context_t ctx_id,
            long n, struct iocb *iocbpp[n]);</code></pre><h2>DESCRIPTION</h2>
<p><i>Note</i>: you probably want to use the <b>io_setup</b>(3) wrapper function provided by <i>libaio</i>; see VERSIONS.</p>
<p>The <b>io_submit</b>() system call queues <i>n</i> I/O request blocks for processing in the AIO context <i>ctx_id</i>. The <i>iocbpp</i> argument should be an array of <i>n</i> AIO control blocks, which will be submitted to context <i>ctx_id</i>.</p>
<p>The <i>iocb</i> (I/O control block) structure defined in <i>linux/aio_abi.h</i> defines the parameters that control the I/O operation.</p>

<pre>#include &lt;linux/aio_abi.h&gt;
struct iocb {
    __u64   aio_data;
    __u32   PADDED(aio_key, aio_rw_flags);
    __u16   aio_lio_opcode;
    __s16   aio_reqprio;
    __u32   aio_fildes;
    __u64   aio_buf;
    __u64   aio_nbytes;
    __s64   aio_offset;
    __u64   aio_reserved2;
    __u32   aio_flags;
    __u32   aio_resfd;
};
</pre><p>The fields of this structure are as follows:</p>
<dl> 
<dt><i>aio_data</i></dt> 
<dd>This data is copied into the <i>data</i> field of the <i>io_event</i> structure upon I/O completion (see <b><a href="/docs/linux/man/2-io_getevents/">io_getevents</a></b>(2)).</dd> 
<dt><i>aio_key</i></dt> 
<dd>This is an internal field used by the kernel. Do not modify this field after an <b>io_submit</b>() call.</dd> 
<dt><i>aio_rw_flags</i></dt> 
<dd>This defines the R/W flags passed with structure. The valid values are:</dd>
</dl> <dl> 
<dt><b>RWF_APPEND</b> (since Linux 4.16)</dt> 
<dd>Append data to the end of the file. See the description of the flag of the same name in <b><a href="/docs/linux/man/2-pwritev2/">pwritev2</a></b>(2) as well as the description of <b>O_APPEND</b> in <b><a href="/docs/linux/man/2-open/">open</a></b>(2). The <i>aio_offset</i> field is ignored. The file offset is not changed.</dd> 
<dt><b>RWF_DSYNC</b> (since Linux 4.13)</dt> 
<dd>Write operation complete according to requirement of synchronized I/O data integrity. See the description of the flag of the same name in <b><a href="/docs/linux/man/2-pwritev2/">pwritev2</a></b>(2) as well the description of <b>O_DSYNC</b> in <b><a href="/docs/linux/man/2-open/">open</a></b>(2).</dd> 
<dt><b>RWF_HIPRI</b> (since Linux 4.13)</dt> 
<dd>High priority request, poll if possible</dd> 
<dt><b>RWF_NOWAIT</b> (since Linux 4.14)</dt> 
<dd>Don't wait if the I/O will block for operations such as file block allocations, dirty page flush, mutex locks, or a congested block device inside the kernel. If any of these conditions are met, the control block is returned immediately with a return value of <b>-EAGAIN</b> in the <i>res</i> field of the <i>io_event</i> structure (see <b><a href="/docs/linux/man/2-io_getevents/">io_getevents</a></b>(2)).</dd> 
<dt><b>RWF_SYNC</b> (since Linux 4.13)</dt> 
<dd>Write operation complete according to requirement of synchronized I/O file integrity. See the description of the flag of the same name in <b><a href="/docs/linux/man/2-pwritev2/">pwritev2</a></b>(2) as well the description of <b>O_SYNC</b> in <b><a href="/docs/linux/man/2-open/">open</a></b>(2).</dd> 
<dt><b>RWF_NOAPPEND</b> (since Linux 6.9)</dt> 
<dd>Do not honor <b>O_APPEND</b> <b><a href="/docs/linux/man/2-open/">open</a></b>(2) flag. See the description of <b>RWF_NOAPPEND</b> in <b><a href="/docs/linux/man/2-pwritev2/">pwritev2</a></b>(2).</dd> 
<dt><b>RWF_ATOMIC</b> (since Linux 6.11)</dt> 
<dd>Write a block of data such that a write will never be torn from power fail or similar. See the description of <b>RWF_ATOMIC</b> in <b><a href="/docs/linux/man/2-pwritev2/">pwritev2</a></b>(2). For usage with <b>IOCB_CMD_PWRITEV</b>, the upper vector limit is <i>stx_atomic_write_segments_max.</i> See <b>STATX_WRITE_ATOMIC</b> and <i>stx_atomic_write_segments_max</i> description in <b><a href="/docs/linux/man/2-statx/">statx</a></b>(2).</dd>
</dl> <dl> 
<dt><i>aio_lio_opcode</i></dt> 
<dd>This defines the type of I/O to be performed by the <i>iocb</i> structure. The valid values are defined by the enum defined in <i>linux/aio_abi.h</i>:</dd>
<dd><pre>enum {
    IOCB_CMD_PREAD = 0,
    IOCB_CMD_PWRITE = 1,
    IOCB_CMD_FSYNC = 2,
    IOCB_CMD_FDSYNC = 3,
    IOCB_CMD_POLL = 5,
    IOCB_CMD_NOOP = 6,
    IOCB_CMD_PREADV = 7,
    IOCB_CMD_PWRITEV = 8,
};
    </pre> </dd></dl>
<dl> 
<dt><i>aio_reqprio</i></dt> 
<dd>This defines the requests priority.</dd> 
<dt><i>aio_fildes</i></dt> 
<dd>The file descriptor on which the I/O operation is to be performed.</dd> 
<dt><i>aio_buf</i></dt> 
<dd>This is the buffer used to transfer data for a read or write operation.</dd> 
<dt><i>aio_nbytes</i></dt> 
<dd>This is the size of the buffer pointed to by <i>aio_buf</i>.</dd> 
<dt><i>aio_offset</i></dt> 
<dd>This is the file offset at which the I/O operation is to be performed.</dd> 
<dt><i>aio_flags</i></dt> 
<dd>This is the set of flags associated with the <i>iocb</i> structure. The valid values are:</dd>
</dl> <dl> 
<dt><b>IOCB_FLAG_RESFD</b></dt> 
<dd>Asynchronous I/O control must signal the file descriptor mentioned in <i>aio_resfd</i> upon completion.</dd> 
<dt><b>IOCB_FLAG_IOPRIO</b> (since Linux 4.18)</dt> 
<dd>Interpret the <i>aio_reqprio</i> field as an <b>IOPRIO_VALUE</b> as defined by <i>linux/ioprio.h</i>.</dd>
</dl> <dl> 
<dt><i>aio_resfd</i></dt> 
<dd>The file descriptor to signal in the event of asynchronous I/O completion.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>io_submit</b>() returns the number of <i>iocb</i>s submitted (which may be less than <i>n</i>, or 0 if <i>n</i> is zero).</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>Insufficient resources are available to queue any <i>iocb</i>s.</dd> 
<dt><b>EBADF</b></dt> 
<dd>The file descriptor specified in the first <i>iocb</i> is invalid.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>One of the data structures points to invalid data.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The AIO context specified by <i>ctx_id</i> is invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>n</i> is less than 0.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>iocb</i> at <i>*iocbpp[0]</i> is not properly initialized.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The operation specified is invalid for the file descriptor in the <i>iocb</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value in the <i>aio_reqprio</i> field is invalid.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd><b>io_submit</b>() is not implemented on this architecture.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The <i>aio_reqprio</i> field is set with the class <b>IOPRIO_CLASS_RT</b>, but the submitting context does not have the <b>CAP_SYS_ADMIN</b> capability.</dd>
</dl> <h2>VERSIONS</h2>
<p><a href="https://pagure.io/libaio"><i>libaio</i></a> provides a wrapper function with the same name, but different prototype and return value. You probably want to use that wrapper.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.5.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-io_cancel/">io_cancel</a></b>(2), <b><a href="/docs/linux/man/2-io_destroy/">io_destroy</a></b>(2), <b><a href="/docs/linux/man/2-io_getevents/">io_getevents</a></b>(2), <b><a href="/docs/linux/man/2-io_setup/">io_setup</a></b>(2), <b>io_submit</b>(3), <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7)</p>
