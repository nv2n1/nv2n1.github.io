---
title: "io_uring_prep_waitid(3)"
name: "io_uring_prep_waitid"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_waitid/"
description: "io_uring_prep_waitid – prepare a waitid request"
---

<p>io_uring_prep_waitid – prepare a waitid request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/wait.h&gt;
#include &lt;liburing.h&gt;
void io_uring_prep_waitid(struct io_uring_sqe *sqe,
                          idtype_t idtype,
                          id_t id,
                          siginfo_t *infop,
                          int options,
                          unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_waitid</b>(3) function prepares a waitid request. The submission queue entry <i>sqe</i> is setup to use the <i>idtype</i> and <i>id</i> arguments select the child(ren), and <i>options</i> to specify the child state changes to wait for. Upon successful return, it fills <i>infop</i> with information of the child process, if any. <i>flags</i> is io_uring specific modifier flags. They are currently unused, and hence <b>0</b> should be passed.</p>
<p>This function prepares an async <b><a href="/docs/linux/man/2-waitid/">waitid</a></b>(2) request. See that man page for details.</p>
<p>Available since kernel 6.7.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b><a href="/docs/linux/man/2-waitid/">waitid</a></b>(2)</p>
