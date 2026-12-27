---
title: "io_uring_cancelation(7)"
name: "io_uring_cancelation"
section: "7"
letter: "i"
url: "/docs/linux/man/7-io_uring_cancelation/"
description: "io_uring_cancelation – io_uring request cancelation overview"
---

<p>io_uring_cancelation – io_uring request cancelation overview</p> <h2>DESCRIPTION</h2>
<p>io_uring provides mechanisms to cancel in-flight requests before they complete naturally. This is useful for implementing timeouts, handling connection drops, closing connections that go away, or when a request is no longer needed.</p> <h3>Why cancel requests?</h3>
<p>Common scenarios requiring cancelation:</p>
<ul> <li><b>Timeouts:</b> Cancel a read or accept that has been pending too long</li> <li><b>Connection management:</b> Cancel pending operations when a connection is closed</li> <li><b>Resource cleanup:</b> Cancel operations on a file descriptor being closed</li> <li><b>Multishot termination:</b> Stop a multishot operation that is no longer needed</li>
</ul> <h3>Basic cancelation</h3>
<p>The primary cancelation mechanism is <b>IORING_OP_ASYNC_CANCEL</b> (set up with <b>io_uring_prep_cancel</b>(3) or related functions). By default, it cancels a request matching a specific <i>user_data</i>:</p>

<pre>/* Submit a read with user_data = 1234 */
sqe = io_uring_get_sqe(ring);
io_uring_prep_read(sqe, fd, buf, len, 0);
io_uring_sqe_set_data64(sqe, 1234);
io_uring_submit(ring);
/* Later, cancel it */
sqe = io_uring_get_sqe(ring);
io_uring_prep_cancel64(sqe, 1234, 0);
io_uring_submit(ring);
</pre><h3>Cancelation results</h3>
<p>When a cancelation is submitted, two CQEs are generated:</p>
<p><b>The canceled request's CQE:</b></p> <ul> <li><i>res</i> is set to <b>-ECANCELED</b> (or occasionally <b>-EINTR</b> if the operation was already in progress)</li> <li>The <i>user_data</i> identifies which request was canceled</li>
</ul> <p><b>The cancel request's CQE:</b></p> <ul> <li><i>res</i> is 0 on success (request was found and canceled)</li> <li><i>res</i> is <b>-ENOENT</b> if no matching request was found</li> <li><i>res</i> is <b>-EALREADY</b> if the request was found but already completing</li>
</ul> <p>The order of these CQEs is not guaranteed. The application may receive the cancel CQE before or after the canceled request's CQE.</p> <h3>Cancelation flags</h3>
<p>Various flags modify cancelation behavior:</p>
<p><b>IORING_ASYNC_CANCEL_ALL</b></p>
<p>Cancel all matching requests, not just the first one found. The cancel CQE's <i>res</i> indicates how many requests were canceled.</p>
<p><b>IORING_ASYNC_CANCEL_FD</b></p>
<p>Match requests by file descriptor instead of <i>user_data</i>. Cancels requests operating on the specified fd:</p>
<pre>io_uring_prep_cancel_fd(sqe, fd, IORING_ASYNC_CANCEL_FD);
</pre>
<p><b>IORING_ASYNC_CANCEL_ANY</b></p>
<p>Cancel any single request, ignoring <i>user_data</i> matching. Useful for draining a ring of all pending requests when combined with <b>IORING_ASYNC_CANCEL_ALL</b>.</p>
<p><b>IORING_ASYNC_CANCEL_FD_FIXED</b></p>
<p>The file descriptor is a fixed file (registered file index) rather than a regular fd.</p>
<p>Flags can be combined:</p>

<pre>/* Cancel all requests on a specific fd */
io_uring_prep_cancel_fd(sqe, fd,
    IORING_ASYNC_CANCEL_FD | IORING_ASYNC_CANCEL_ALL);
/* Cancel all pending requests in the ring */
io_uring_prep_cancel(sqe, NULL,
    IORING_ASYNC_CANCEL_ANY | IORING_ASYNC_CANCEL_ALL);
</pre><h3>Race conditions</h3>
<p>Cancelation is inherently racy. Between submitting the cancel request and the kernel processing it:</p>
<ul> <li>The target request may complete successfully</li> <li>The target request may fail for another reason</li> <li>The target request may already be in a non-cancelable state</li>
</ul>
<p>Applications must handle these cases:</p>

<pre>io_uring_wait_cqe(ring, &amp;cqe);
if (cqe-&gt;user_data == cancel_user_data) {
    /* This is the cancel operation's result */
    if (cqe-&gt;res == -ENOENT) {
        /* Request already completed or not found */
    } else if (cqe-&gt;res == -EALREADY) {
        /* Request was found but completing */
    } else if (cqe-&gt;res &gt;= 0) {
        /* Successfully canceled res requests */
    }
} else {
    /* This is the original request's result */
    if (cqe-&gt;res == -ECANCELED) {
        /* Request was canceled */
    } else {
        /* Request completed normally (or with error) */
    }
}
</pre><h3>Link timeouts</h3>
<p>For timing out a single operation, link timeouts are often simpler than explicit cancelation. See <b>io_uring_linked_requests</b>(7) for details:</p>

<pre>sqe = io_uring_get_sqe(ring);
io_uring_prep_read(sqe, fd, buf, len, 0);
sqe-&gt;flags |= IOSQE_IO_LINK;
sqe = io_uring_get_sqe(ring);
io_uring_prep_link_timeout(sqe, &amp;timeout, 0);
</pre><p>The kernel handles the cancelation automatically if the timeout expires.</p> <h3>Canceling multishot requests</h3>
<p>Multishot requests (see <b>io_uring_multishot</b>(7)) continue generating completions until canceled or an error occurs. To stop a multishot request:</p>

<pre>/* Cancel a multishot accept */
io_uring_prep_cancel64(sqe, accept_user_data, 0);
</pre><p>After cancelation:</p>
<ul> <li>The multishot generates a final CQE with <b>-ECANCELED</b></li> <li>The <b>IORING_CQE_F_MORE</b> flag is not set on this final CQE</li> <li>The cancel CQE indicates success</li>
</ul> <h3>Canceling by file descriptor</h3>
<p>When a file descriptor is closed (either via <b><a href="/docs/linux/man/2-close/">close</a></b>(2) or <b>IORING_OP_CLOSE</b>), pending requests operating on that fd are <b>not</b> automatically canceled. This differs from synchronous I/O behavior and is a common source of confusion.</p>
<p>In synchronous I/O, closing a file descriptor is typically the last reference to the underlying file, so the close completes any pending operations. However, io_uring holds its own reference to the file for each pending request. Closing the application's fd does not release these references — the pending read, recv, or other operation continues to hold a reference and will not automatically complete or fail.</p>
<p>If an application expects a pending read on an fd to post a completion when the fd is closed, that will not happen. The request must be explicitly canceled:</p>

<pre>/* Cancel all operations on fd before closing */
sqe = io_uring_get_sqe(ring);
io_uring_prep_cancel_fd(sqe, fd,
    IORING_ASYNC_CANCEL_FD | IORING_ASYNC_CANCEL_ALL);
io_uring_submit(ring);
/* Wait for cancelations, then close */
</pre><h3>Shutdown cancelation</h3>
<p>When an io_uring instance is closed (via <b>io_uring_queue_exit</b>(3) or closing the ring file descriptor), all pending requests are automatically canceled. Manual cancelation before shutdown is not required.</p>
<p>However, if the application needs to ensure all requests are completed before proceeding (e.g., to process their results or free associated resources), explicit cancelation can be used:</p>

<pre>/* Cancel everything */
sqe = io_uring_get_sqe(ring);
io_uring_prep_cancel(sqe, NULL,
    IORING_ASYNC_CANCEL_ANY | IORING_ASYNC_CANCEL_ALL);
io_uring_submit(ring);
/* Wait for all CQEs */
while (pending_count &gt; 0) {
    io_uring_wait_cqe(ring, &amp;cqe);
    pending_count--;
    io_uring_cqe_seen(ring, cqe);
}
</pre><h3>Synchronous cancelation</h3>
<p>For cases where the application needs to cancel requests and wait for the cancelation to complete in a single blocking call, <b>io_uring_register_sync_cancel</b>(3) provides a synchronous interface:</p>

<pre>struct io_uring_sync_cancel_reg reg = {
    .addr = user_data,
    .timeout.tv_sec = 5,
};
ret = io_uring_register_sync_cancel(ring, &amp;reg);
</pre><p>This blocks until the matching request is canceled or the timeout expires. It is useful when the application cannot easily integrate asynchronous cancelation into its event loop.</p> <h2>NOTES</h2>
<ul> <li>Not all operations are cancelable. Operations that have already been submitted to hardware (e.g., disk I/O in progress) typically cannot be canceled.</li> <li>Cancelation is asynchronous. The cancel request itself may take time to complete.</li> <li>When using <b>IORING_ASYNC_CANCEL_ALL</b>, the cancel CQE's <i>res</i> field contains the count of canceled requests.</li> <li>Fixed files can be canceled using <b>IORING_ASYNC_CANCEL_FD_FIXED</b> with the file index instead of a regular fd.</li> <li>Poll operations and multishot requests are generally good candidates for cancelation. Completed disk I/O is not.</li>
</ul> <h2>SEE ALSO</h2>
<p><b>io_uring</b>(7), <b>io_uring_linked_requests</b>(7), <b>io_uring_multishot</b>(7), <b>io_uring_prep_cancel</b>(3), <b>io_uring_prep_cancel64</b>(3), <b>io_uring_prep_cancel_fd</b>(3), <b>io_uring_prep_link_timeout</b>(3), <b>io_uring_register_sync_cancel</b>(3)</p>
