---
title: "io_uring_clone_buffers_offset(3)"
name: "io_uring_clone_buffers_offset"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_clone_buffers_offset/"
description: "io_uring_clone_buffers – Clones registered buffers between rings"
---

<p>io_uring_clone_buffers – Clones registered buffers between rings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_clone_buffers(struct io_uring *dst,
                           struct io_uring * src);
int __io_uring_clone_buffers(struct io_uring *dst,
                             struct io_uring * src,
                             unsigned int flags);
int io_uring_clone_buffers_offset(struct io_uring *dst,
                                  struct io_uring * src,
                                  unsigned int dst_off,
                                  unsigned int src_off,
                                  unsigned int nr,
                                  unsigned int flags);
int __io_uring_clone_buffers_offset(struct io_uring *dst,
                                    struct io_uring * src,
                                    unsigned int dst_off,
                                    unsigned int src_off,
                                    unsigned int nr,
                                    unsigned int flags);
</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_clone_buffers</b>(3) function clones registered buffers from the ring indicated by <i>src</i> to the ring indicated by <i>dst</i>. Upon successful completion of this operation, <i>src</i> and <i>dst</i> will have the same set of registered buffers. This operation is identical to performing a <b>io_uring_register_buffers</b>(3) operation on the <i>dst</i> ring, if the <i>src</i> ring previously had that same buffer registration operating done.</p>
<p>The <i>dst</i> ring must not have any buffers currently registered. If buffers are currently registered on the destination ring, they must be unregistered with <b>io_uring_unregister_buffers</b>(3) first.</p>
<p>For <b>__io_uring_clone_buffers</b>(3)<b>,</b> the only difference is that it takes a <i>flags</i> argument. By default, if the destination ring has a registered file descriptor through <b>io_uring_register_ring_fd</b>(3) AND the calling application is not the thread that registered that ring, then the kernel doesn't know how to look up the destination. This is problematic as <b>io_uring_clone_buffers</b>(3) defaults to using the registered index if the destination is setup as such. Use <b>__io_uring_clone_buffers</b>(3) which doesn't set <b>IORING_REGISTER_SRC_REGISTERED</b> by default. This requires the application to still have the original ring file descriptor open. See below for the flag definition.</p>
<p>Available since kernel 6.12.</p>
<p>The <b>io_uring_clone_buffers_offset</b>(3) function also clones buffers from the <i>src</i> ring to the <i>dst</i> ring, however it supports cloning only a subset of the buffers, where <b>io_uring_clone_buffers</b>(3) always clones all of them. <i>dst_off</i> indicates at what offset cloning should start in the destination, <i>src_off</i> indicates at what offset cloning should start in the source, and <i>nr</i> indicates how many buffers to clone at the given offset. If both <i>dst_off</i>, <i>src_off</i>, and <i>nr</i> are given as <b>0 ,</b> then <b>io_uring_clone_buffers_offset</b>(3) performs the same action as <b>io_uring_clone_buffers</b>(3)<b>.</b></p>
<p>While <b>io_uring_clone_buffers_offset</b>(3) sets <b>IORING_REGISTER_SRC_REGISTERED</b> by default, the <b>__io_uring_clone_buffers_offset</b>(3) does not. See the explanation for <b>__io_uring_clone_buffers</b>(3) for details.</p>
<p><i>flags</i> may be set to the following value:</p>
<dl> 
<dt><b>IORING_REGISTER_SRC_REGISTERED</b></dt> 
<dd>If the source ring is registered AND the calling thread is the one that originally registered its ring fd, then this flag may be set to lookup the registered index rather than use the normal file descriptor. If the normal file descriptor wasn't closed after registering it, there's no need to set this flag.</dd> 
<dt><b>IORING_REGISTER_DST_REPLACE</b></dt> 
<dd>If set, cloning may happen for a destination ring that already has a buffer table assigned. In that case, existing nodes that overlap with the specified range will be released and replaced.</dd>
</dl>
<p>Available since kernel 6.13.</p>
 <h2>NOTES</h2>
<p>The source and target ring must shared address spaces, and hence internal kernel accounting.</p> <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_clone_buffers</b>(3) and <b>io_uring_clone_buffers_offset</b>(3) return 0. On failure, they returns <b>-errno</b>, specifically</p>
<dl> 
<dt><b>-EBUSY</b></dt> 
<dd>The destination ring already has buffers registered, and <b>IORING_REGISTER_DST_REPLACE</b> wasn't set.</dd> 
<dt><b>-ENOMEM</b></dt> 
<dd>The kernel ran out of memory.</dd> 
<dt><b>-ENXIO</b></dt> 
<dd>The source ring doesn't have any buffers registered.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2), <b>io_uring_unregister_buffers</b>(3), <b>io_uring_register_buffers</b>(3), <b>io_uring_prep_read_fixed</b>(3), <b>io_uring_prep_write_fixed</b>(3)</p>
