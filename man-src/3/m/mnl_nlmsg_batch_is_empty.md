---
title: "mnl_nlmsg_batch_is_empty(3)"
name: "mnl_nlmsg_batch_is_empty"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mnl_nlmsg_batch_is_empty/"
description: "batch – Netlink message batch helpers"
---

<p>batch – Netlink message batch helpers</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>struct mnl_nlmsg_batch * mnl_nlmsg_batch_start (void *buf, size_t limit)
void mnl_nlmsg_batch_stop (struct mnl_nlmsg_batch *b)
bool mnl_nlmsg_batch_next (struct mnl_nlmsg_batch *b)
void mnl_nlmsg_batch_reset (struct mnl_nlmsg_batch *b)
size_t mnl_nlmsg_batch_size (struct mnl_nlmsg_batch *b)
void * mnl_nlmsg_batch_head (struct mnl_nlmsg_batch *b)
void * mnl_nlmsg_batch_current (struct mnl_nlmsg_batch *b)
bool mnl_nlmsg_batch_is_empty (struct mnl_nlmsg_batch *b)</code></pre><h2>Detailed Description</h2>
<p>This library provides helpers to batch several messages into one single datagram. These helpers do not perform strict memory boundary checkings.</p>

<p>The following figure represents a Netlink message batch:</p>

<pre>   |&lt;-------------- MNL_SOCKET_BUFFER_SIZE -------------&gt;|
   |&lt;-------------------- batch ------------------&gt;|     |
   |-----------|-----------|-----------|-----------|-----------|
   |&lt;- nlmsg -&gt;|&lt;- nlmsg -&gt;|&lt;- nlmsg -&gt;|&lt;- nlmsg -&gt;|&lt;- nlmsg -&gt;|
   |-----------|-----------|-----------|-----------|-----------|
                                             ^           ^
                                             |           |
                                        message N   message N+1
</pre>
<p>To start the batch, you have to call <b>mnl_nlmsg_batch_start()</b> and you can use <b>mnl_nlmsg_batch_stop()</b> to release it.</p>

<p>You have to invoke <b>mnl_nlmsg_batch_next()</b> to get room for a new message in the batch. If this function returns NULL, it means that the last message that was added (message N+1 in the figure above) does not fit the batch. Thus, you have to send the batch (which includes until message N) and, then, you have to call <b>mnl_nlmsg_batch_reset()</b> to re-initialize the batch (this moves message N+1 to the head of the buffer). For that reason, the buffer that you have to use to store the batch must be double of MNL_SOCKET_BUFFER_SIZE to ensure that the last message (message N+1) that did not fit into the batch is written inside valid memory boundaries.</p> <h2>Function Documentation</h2> <h3>void * mnl_nlmsg_batch_current (struct mnl_nlmsg_batch * b)</h3>
<p>mnl_nlmsg_batch_current - returns current position in the batch</p>
<p><b>Parameters</b></p>
<p><i>b</i> pointer to batch</p>
<p>This function returns a pointer to the current position in the buffer that is used to store the batch.</p>
<p>Definition at line <b>539</b> of file <b>nlmsg.c</b>.</p> <h3>void * mnl_nlmsg_batch_head (struct mnl_nlmsg_batch * b)</h3>
<p>mnl_nlmsg_batch_head - get head of this batch</p>
<p><b>Parameters</b></p>
<p><i>b</i> pointer to batch</p>
<p>This function returns a pointer to the head of the batch, which is the beginning of the buffer that is used.</p>
<p>Definition at line <b>527</b> of file <b>nlmsg.c</b>.</p> <h3>bool mnl_nlmsg_batch_is_empty (struct mnl_nlmsg_batch * b)</h3>
<p>mnl_nlmsg_batch_is_empty - check if there is any message in the batch</p>
<p><b>Parameters</b></p>
<p><i>b</i> pointer to batch</p>
<p>This function returns true if the batch is empty.</p>
<p>Definition at line <b>550</b> of file <b>nlmsg.c</b>.</p> <h3>bool mnl_nlmsg_batch_next (struct mnl_nlmsg_batch * b)</h3>
<p>mnl_nlmsg_batch_next - get room for the next message in the batch</p>
<p><b>Parameters</b></p>
<p><i>b</i> pointer to batch</p>
<p>This function returns false if the last message did not fit into the batch. Otherwise, it prepares the batch to provide room for the new Netlink message in the batch and returns true.</p>

<p>You have to put at least one message in the batch before calling this function, otherwise your application is likely to crash.</p>
<p>Definition at line <b>474</b> of file <b>nlmsg.c</b>.</p> <h3>void mnl_nlmsg_batch_reset (struct mnl_nlmsg_batch * b)</h3>
<p>mnl_nlmsg_batch_reset - reset the batch</p>
<p><b>Parameters</b></p>
<p><i>b</i> pointer to batch</p>
<p>This function allows you to reset a batch, so you can reuse it to create a new one. This function moves the last message which does not fit the batch to the head of the buffer, if any.</p>
<p>Definition at line <b>495</b> of file <b>nlmsg.c</b>.</p> <h3>size_t mnl_nlmsg_batch_size (struct mnl_nlmsg_batch * b)</h3>
<p>mnl_nlmsg_batch_size - get current size of the batch</p>
<p><b>Parameters</b></p>
<p><i>b</i> pointer to batch</p>
<p>This function returns the current size of the batch.</p>
<p>Definition at line <b>515</b> of file <b>nlmsg.c</b>.</p> <h3>struct mnl_nlmsg_batch * mnl_nlmsg_batch_start (void * buf, size_t limit)</h3>
<p>mnl_nlmsg_batch_start - initialize a batch</p>
<p><b>Parameters</b></p>
<p><i>buf</i> pointer to the buffer that will store this batch
<br/>
<i>limit</i> maximum size of the batch (should be MNL_SOCKET_BUFFER_SIZE).</p>
<p>The buffer that you pass must be double of MNL_SOCKET_BUFFER_SIZE. The limit must be half of the buffer size, otherwise expect funny memory corruptions 8-).</p>

<p>You can allocate the buffer that you use to store the batch in the stack or the heap, no restrictions in this regard. This function returns NULL on error.</p>
<p>Definition at line <b>434</b> of file <b>nlmsg.c</b>.</p> <h3>void mnl_nlmsg_batch_stop (struct mnl_nlmsg_batch * b)</h3>
<p>mnl_nlmsg_batch_stop - release a batch</p>
<p><b>Parameters</b></p>
<p><i>b</i> pointer to batch</p>
<p>This function releases the batch allocated by <b>mnl_nlmsg_batch_start()</b>.</p>
<p>Definition at line <b>458</b> of file <b>nlmsg.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libmnl from the source code.</p>
