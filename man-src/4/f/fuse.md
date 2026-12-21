---
title: "fuse(4)"
name: "fuse"
section: "4"
letter: "f"
url: "/docs/linux/man/4-fuse/"
description: "fuse – Filesystem in Userspace (FUSE) device"
---

<p>fuse – Filesystem in Userspace (FUSE) device</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/fuse.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This device is the primary interface between the FUSE filesystem driver and a user-space process wishing to provide the filesystem (referred to in the rest of this manual page as the <i>filesystem daemon</i>). This manual page is intended for those interested in understanding the kernel interface itself. Those implementing a FUSE filesystem may wish to make use of a user-space library such as <i>libfuse</i> that abstracts away the low-level interface.</p>
<p>At its core, FUSE is a simple client-server protocol, in which the Linux kernel is the client and the daemon is the server. After obtaining a file descriptor for this device, the daemon may <b><a href="/docs/linux/man/2-read/">read</a></b>(2) requests from that file descriptor and is expected to <b><a href="/docs/linux/man/2-write/">write</a></b>(2) back its replies. It is important to note that a file descriptor is associated with a unique FUSE filesystem. In particular, opening a second copy of this device, will not allow access to resources created through the first file descriptor (and vice versa).</p> <h3>The basic protocol</h3>
<p>Every message that is read by the daemon begins with a header described by the following structure:</p>

<pre>struct fuse_in_header {
    uint32_t len;       /* Total size of the data,
                           including this header */
    uint32_t opcode;    /* The kind of operation (see below) */
    uint64_t unique;    /* A unique identifier for this request */
    uint64_t nodeid;    /* ID of the filesystem object
                           being operated on */
    uint32_t uid;       /* UID of the requesting process */
    uint32_t gid;       /* GID of the requesting process */
    uint32_t pid;       /* PID of the requesting process */
    uint32_t padding;
};
</pre><p>The header is followed by a variable-size data portion (which may be empty) specific to the requested operation (the requested operation is indicated by <i>opcode</i>).</p>
<p>The daemon should then process the request and —if applicable— send a reply (almost all operations require a reply; if they do not, this is documented below), by performing a <b><a href="/docs/linux/man/2-write/">write</a></b>(2) to the file descriptor. All replies must start with the following header:</p>

<pre>struct fuse_out_header {
    uint32_t len;       /* Total size of data written to
                           the file descriptor */
    int32_t  error;     /* Any error that occurred (0 if none) */
    uint64_t unique;    /* The value from the
                           corresponding request */
};
</pre><p>This header is also followed by (potentially empty) variable-sized data depending on the executed request. However, if the reply is an error reply (i.e., <i>error</i> is set), then no further payload data should be sent, independent of the request.</p> <h3>Exchanged messages</h3>
<p>This section should contain documentation for each of the messages in the protocol. This manual page is currently incomplete, so not all messages are documented. For each message, first the struct sent by the kernel is given, followed by a description of the semantics of the message.</p>
<dl> 
<dt><b>FUSE_INIT</b></dt> 

<dd><pre>struct fuse_init_in {
    uint32_t major;
    uint32_t minor;
    uint32_t max_readahead; /* Since protocol v7.6 */
    uint32_t flags;         /* Since protocol v7.6 */
};
    </pre> </dd> 
 
<dd>This is the first request sent by the kernel to the daemon. It is used to negotiate the protocol version and other filesystem parameters. Note that the protocol version may affect the layout of any structure in the protocol (including this structure). The daemon must thus remember the negotiated version and flags for each session. As of the writing of this man page, the highest supported kernel protocol version is <i>7.26</i>.</dd> 
 
<dd>Users should be aware that the descriptions in this manual page may be incomplete or incorrect for older or more recent protocol versions.</dd> 
 
<dd>The reply for this request has the following format:</dd> 
 
<dd><pre>struct fuse_init_out {
    uint32_t major;
    uint32_t minor;
    uint32_t max_readahead;   /* Since v7.6 */
    uint32_t flags;           /* Since v7.6; some flags bits
                                 were introduced later */
    uint16_t max_background;  /* Since v7.13 */
    uint16_t congestion_threshold;  /* Since v7.13 */
    uint32_t max_write;       /* Since v7.5 */
    uint32_t time_gran;       /* Since v7.6 */
    uint32_t unused[9];
};
    </pre> </dd> 
 
<dd>If the major version supported by the kernel is larger than that supported by the daemon, the reply shall consist of only <i>uint32_t major</i> (following the usual header), indicating the largest major version supported by the daemon. The kernel will then issue a new <b>FUSE_INIT</b> request conforming to the older version. In the reverse case, the daemon should quietly fall back to the kernel's major version.</dd> 
 
<dd>The negotiated minor version is considered to be the minimum of the minor versions provided by the daemon and the kernel and both parties should use the protocol corresponding to said minor version.</dd></dl>
<dl> 
<dt><b>FUSE_GETATTR</b></dt> 

<dd><pre>struct fuse_getattr_in {
    uint32_t getattr_flags;
    uint32_t dummy;
    uint64_t fh;      /* Set only if
                         (getattr_flags &amp; FUSE_GETATTR_FH)
};
    </pre> </dd> 
 
<dd>The requested operation is to compute the attributes to be returned by <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) and similar operations for the given filesystem object. The object for which the attributes should be computed is indicated either by <i>header-&gt;nodeid</i> or, if the <b>FUSE_GETATTR_FH</b> flag is set, by the file handle <i>fh</i>. The latter case of operation is analogous to <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2).</dd> 
 
<dd>For performance reasons, these attributes may be cached in the kernel for a specified duration of time. While the cache timeout has not been exceeded, the attributes will be served from the cache and will not cause additional <b>FUSE_GETATTR</b> requests.</dd> 
 
<dd>The computed attributes and the requested cache timeout should then be returned in the following structure:</dd> 
 
<dd><pre>struct fuse_attr_out {
    /* Attribute cache duration (seconds + nanoseconds) */
    uint64_t attr_valid;
    uint32_t attr_valid_nsec;
    uint32_t dummy;
    struct fuse_attr {
        uint64_t ino;
        uint64_t size;
        uint64_t blocks;
        uint64_t atime;
        uint64_t mtime;
        uint64_t ctime;
        uint32_t atimensec;
        uint32_t mtimensec;
        uint32_t ctimensec;
        uint32_t mode;
        uint32_t nlink;
        uint32_t uid;
        uint32_t gid;
        uint32_t rdev;
        uint32_t blksize;
        uint32_t padding;
    } attr;
};
    </pre> </dd></dl>
<dl> 
<dt><b>FUSE_ACCESS</b></dt> 

<dd><pre>struct fuse_access_in {
    uint32_t mask;
    uint32_t padding;
};
    </pre> </dd> 
 
<dd>If the <i>default_permissions</i> mount options is not used, this request may be used for permissions checking. No reply data is expected, but errors may be indicated as usual by setting the <i>error</i> field in the reply header (in particular, access denied errors may be indicated by returning <b>-EACCES</b>).</dd></dl>
<dl> 
<dt><b>FUSE_OPEN</b></dt> 
 
<dt><b>FUSE_OPENDIR</b></dt> 
<dd><pre>struct fuse_open_in {
    uint32_t flags;     /* The flags that were passed
                           to the open(2) */
    uint32_t unused;
};
    </pre> </dd>
<dd>The requested operation is to open the node indicated by <i>header-&gt;nodeid</i>. The exact semantics of what this means will depend on the filesystem being implemented. However, at the very least the filesystem should validate that the requested <i>flags</i> are valid for the indicated resource and then send a reply with the following format:</dd> 
 
<dd><pre>struct fuse_open_out {
    uint64_t fh;
    uint32_t open_flags;
    uint32_t padding;
};
    </pre> </dd> 
 
<dd>The <i>fh</i> field is an opaque identifier that the kernel will use to refer to this resource The <i>open_flags</i> field is a bit mask of any number of the flags that indicate properties of this file handle to the kernel:</dd></dl> <dl> 
<dt><b>FOPEN_DIRECT_IO</b></dt> 
<dd>Bypass page cache for this open file.</dd> 
<dt><b>FOPEN_KEEP_CACHE</b></dt> 
<dd>Don't invalidate the data cache on open.</dd> 
<dt><b>FOPEN_NONSEEKABLE</b></dt> 
<dd>The file is not seekable.</dd>
</dl> <dl> 
<dt><b>FUSE_READ</b></dt> 
 
<dt><b>FUSE_READDIR</b></dt> 

<dd><pre>struct fuse_read_in {
    uint64_t fh;
    uint64_t offset;
    uint32_t size;
    uint32_t read_flags;
    uint64_t lock_owner;
    uint32_t flags;
    uint32_t padding;
};
    </pre> </dd> 
 
<dd>The requested action is to read up to <i>size</i> bytes of the file or directory, starting at <i>offset</i>. The bytes should be returned directly following the usual reply header.</dd></dl>
<dl> 
<dt><b>FUSE_INTERRUPT</b></dt> 
<dd><pre>struct fuse_interrupt_in {
    uint64_t unique;
};
    </pre> </dd>
<dd>The requested action is to cancel the pending operation indicated by <i>unique</i>. This request requires no response. However, receipt of this message does not by itself cancel the indicated operation. The kernel will still expect a reply to said operation (e.g., an <i>EINTR</i> error or a short read). At most one <b>FUSE_INTERRUPT</b> request will be issued for a given operation. After issuing said operation, the kernel will wait uninterruptibly for completion of the indicated request.</dd></dl>
<dl> 
<dt><b>FUSE_LOOKUP</b></dt> 
<dd>Directly following the header is a filename to be looked up in the directory indicated by <i>header-&gt;nodeid</i>. The expected reply is of the form:</dd>
<dd><pre>struct fuse_entry_out {
    uint64_t nodeid;            /* Inode ID */
    uint64_t generation;        /* Inode generation */
    uint64_t entry_valid;
    uint64_t attr_valid;
    uint32_t entry_valid_nsec;
    uint32_t attr_valid_nsec;
    struct fuse_attr attr;
};
    </pre> </dd> 
 
<dd>The combination of <i>nodeid</i> and <i>generation</i> must be unique for the filesystem's lifetime.</dd> 
 
<dd>The interpretation of timeouts and <i>attr</i> is as for <b>FUSE_GETATTR</b>.</dd></dl>
<dl> 
<dt><b>FUSE_FLUSH</b></dt> 
<dd><pre>struct fuse_flush_in {
    uint64_t fh;
    uint32_t unused;
    uint32_t padding;
    uint64_t lock_owner;
};
    </pre> </dd>
<dd>The requested action is to flush any pending changes to the indicated file handle. No reply data is expected. However, an empty reply message still needs to be issued once the flush operation is complete.</dd></dl>
<dl> 
<dt><b>FUSE_RELEASE</b></dt> 
 
<dt><b>FUSE_RELEASEDIR</b></dt> 
<dd><pre>struct fuse_release_in {
    uint64_t fh;
    uint32_t flags;
    uint32_t release_flags;
    uint64_t lock_owner;
};
    </pre> </dd>
<dd>These are the converse of <b>FUSE_OPEN</b> and <b>FUSE_OPENDIR</b> respectively. The daemon may now free any resources associated with the file handle <i>fh</i> as the kernel will no longer refer to it. There is no reply data associated with this request, but a reply still needs to be issued once the request has been completely processed.</dd></dl>
<dl> 
<dt><b>FUSE_STATFS</b></dt> 
<dd>This operation implements <b><a href="/docs/linux/man/2-statfs/">statfs</a></b>(2) for this filesystem. There is no input data associated with this request. The expected reply data has the following structure:</dd>
<dd><pre>struct fuse_kstatfs {
    uint64_t blocks;
    uint64_t bfree;
    uint64_t bavail;
    uint64_t files;
    uint64_t ffree;
    uint32_t bsize;
    uint32_t namelen;
    uint32_t frsize;
    uint32_t padding;
    uint32_t spare[6];
};
struct fuse_statfs_out {
    struct fuse_kstatfs st;
};
    </pre> </dd> 
 
<dd>For the interpretation of these fields, see <b><a href="/docs/linux/man/2-statfs/">statfs</a></b>(2).</dd></dl> <h2>ERRORS</h2>
<dl> 
<dt><b>E2BIG</b></dt> 
<dd>Returned from <b><a href="/docs/linux/man/2-read/">read</a></b>(2) operations when the kernel's request is too large for the provided buffer and the request was <b>FUSE_SETXATTR</b>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Returned from <b><a href="/docs/linux/man/2-write/">write</a></b>(2) if validation of the reply failed. Not all mistakes in replies will be caught by this validation. However, basic mistakes, such as short replies or an incorrect <i>unique</i> value, are detected.</dd> 
<dt><b>EIO</b></dt> 
<dd>Returned from <b><a href="/docs/linux/man/2-read/">read</a></b>(2) operations when the kernel's request is too large for the provided buffer.</dd>
<dd><i>Note</i>: There are various ways in which incorrect use of these interfaces can cause operations on the provided filesystem's files and directories to fail with <b>EIO</b>. Among the possible incorrect uses are:</dd></dl> <dl> 
<dt>•</dt> 
<dd>changing <i>mode &amp; S_IFMT</i> for an inode that has previously been reported to the kernel; or</dd> 
<dt>•</dt> 
<dd>giving replies to the kernel that are shorter than what the kernel expected.</dd>
</dl> <dl> 
<dt><b>ENODEV</b></dt> 
<dd>Returned from <b><a href="/docs/linux/man/2-read/">read</a></b>(2) and <b><a href="/docs/linux/man/2-write/">write</a></b>(2) if the FUSE filesystem was unmounted.</dd> 
<dt><b>EPERM</b></dt> 
<dd>Returned from operations on a <i>/dev/fuse</i> file descriptor that has not been mounted.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>NOTES</h2>
<p>The following messages are not yet documented in this manual page:</p>

<pre><b>FUSE_BATCH_FORGET</b>
<b>FUSE_BMAP</b>
<b>FUSE_CREATE</b>
<b>FUSE_DESTROY</b>
<b>FUSE_FALLOCATE</b>
<b>FUSE_FORGET</b>
<b>FUSE_FSYNC</b>
<b>FUSE_FSYNCDIR</b>
<b>FUSE_GETLK</b>
<b>FUSE_GETXATTR</b>
<b>FUSE_IOCTL</b>
<b>FUSE_LINK</b>
<b>FUSE_LISTXATTR</b>
<b>FUSE_LSEEK</b>
<b>FUSE_MKDIR</b>
<b>FUSE_MKNOD</b>
<b>FUSE_NOTIFY_REPLY</b>
<b>FUSE_POLL</b>
<b>FUSE_READDIRPLUS</b>
<b>FUSE_READLINK</b>
<b>FUSE_REMOVEXATTR</b>
<b>FUSE_RENAME</b>
<b>FUSE_RENAME2</b>
<b>FUSE_RMDIR</b>
<b>FUSE_SETATTR</b>
<b>FUSE_SETLK</b>
<b>FUSE_SETLKW</b>
<b>FUSE_SYMLINK</b>
<b>FUSE_UNLINK</b>
<b>FUSE_WRITE</b>
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fusermount/">fusermount</a></b>(1), <b>mount.fuse</b>(8)</p>
