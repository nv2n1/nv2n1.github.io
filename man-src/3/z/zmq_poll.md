---
title: "zmq_poll(3)"
name: "zmq_poll"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_poll/"
description: "zmq_poll – input/output multiplexing"
---

<p>zmq_poll – input/output multiplexing</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_poll (zmq_pollitem_t *items, int
    nitems, long timeout);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_poll()</i> function provides a mechanism for applications to multiplex input/output events in a level-triggered fashion over a set of sockets. Each member of the array pointed to by the <i>items</i> argument is a <b>zmq_pollitem_t</b> structure. The <i>nitems</i> argument specifies the number of items in the <i>items</i> array. The <b>zmq_pollitem_t</b> structure is defined as follows:</p>
 <pre>typedef struct
{
    void <i>*socket</i>;
    zmq_fd_t <i>fd</i>;
    short <i>events</i>;
    short <i>revents</i>;
} zmq_pollitem_t;</pre> <p>For each <b>zmq_pollitem_t</b> item, <i>zmq_poll()</i> shall examine either the 0MQ socket referenced by <i>socket</i> <b>or</b> the standard socket specified by the file descriptor <i>fd</i>, for the event(s) specified in <i>events</i>. If both <i>socket</i> and <i>fd</i> are set in a single <b>zmq_pollitem_t</b>, the 0MQ socket referenced by <i>socket</i> shall take precedence and the value of <i>fd</i> shall be ignored.</p>
<p>For each <b>zmq_pollitem_t</b> item, <i>zmq_poll()</i> shall first clear the <i>revents</i> member, and then indicate any requested events that have occurred by setting the bit corresponding to the event condition in the <i>revents</i> member.</p>
<p>If none of the requested events have occurred on any <b>zmq_pollitem_t</b> item, <i>zmq_poll()</i> shall wait <i>timeout</i> milliseconds for an event to occur on any of the requested items. If the value of <i>timeout</i> is 0, <i>zmq_poll()</i> shall return immediately. If the value of <i>timeout</i> is -1, <i>zmq_poll()</i> shall block indefinitely until a requested event has occurred on at least one <b>zmq_pollitem_t</b>.</p>
<p>The <i>events</i> and <i>revents</i> members of <b>zmq_pollitem_t</b> are bit masks constructed by OR’ing a combination of the following event flags:</p>
<p><b>ZMQ_POLLIN</b></p>
<p>For 0MQ sockets, at least one message may be received from the <i>socket</i> without blocking. For standard sockets this is equivalent to the <i>POLLIN</i> flag of the <i>poll()</i> system call and generally means that at least one byte of data may be read from <i>fd</i> without blocking.</p>
<p><b>ZMQ_POLLOUT</b></p>
<p>For 0MQ sockets, at least one message may be sent to the <i>socket</i> without blocking. For standard sockets this is equivalent to the <i>POLLOUT</i> flag of the <i>poll()</i> system call and generally means that at least one byte of data may be written to <i>fd</i> without blocking.</p>
<p><b>ZMQ_POLLERR</b></p>
<p>For standard sockets, this flag is passed through <i>zmq_poll()</i> to the underlying <i>poll()</i> system call and generally means that some sort of error condition is present on the socket specified by <i>fd</i>. For 0MQ sockets this flag has no effect if set in <i>events</i>, and shall never be returned in <i>revents</i> by <i>zmq_poll()</i>.</p>
<p><b>ZMQ_POLLPRI</b></p>
<p>For 0MQ sockets this flags is of no use. For standard sockets this means there is urgent data to read. Refer to the POLLPRI flag for more information. For file descriptor, refer to your use case: as an example, GPIO interrupts are signaled through a POLLPRI event. This flag has no effect on Windows.</p>

<p><br/>
<b>Note</b></p><p>The <i>zmq_poll()</i> function may be implemented or emulated using operating system interfaces other than <i>poll()</i>, and as such may be subject to the limits of those interfaces in ways not defined in this documentation.</p>
 <h2>THREAD SAFETY</h2>
<p>The <b>zmq_pollitem_t</b> array must only be used by the thread which will/is calling <i>zmq_poll</i>.</p>
<p>If a socket is contained in multiple <b>zmq_pollitem_t</b> arrays, each owned by a different thread, the socket itself needs to be thread-safe (Server, Client, ...). Otherwise, behaviour is undefined.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, the <i>zmq_poll()</i> function shall return the number of <b>zmq_pollitem_t</b> structures with events signaled in <i>revents</i> or 0 if no events have been signaled. Upon failure, <i>zmq_poll()</i> shall return -1 and set <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>ETERM</b></p>
<p>At least one of the members of the <i>items</i> array refers to a <i>socket</i> whose associated 0MQ <i>context</i> was terminated.</p>
<p><b>EFAULT</b></p>
<p>The provided <i>items</i> was not valid (NULL).</p>
<p><b>EINTR</b></p>
<p>The operation was interrupted by delivery of a signal before any events were available.</p> <h2>EXAMPLE</h2>
<p><b>Polling indefinitely for input events on both a 0MQ socket and a standard socket.</b>.</p>
 <pre>zmq_pollitem_t items [2];
/* First item refers to 0MQ socket 'socket' */
items[0].socket = socket;
items[0].events = ZMQ_POLLIN;
/* Second item refers to standard socket 'fd' */
items[1].socket = NULL;
items[1].fd = fd;
items[1].events = ZMQ_POLLIN;
/* Poll for events indefinitely */
int rc = zmq_poll (items, 2, -1);
assert (rc &gt;= 0);
/* Returned events will be stored in items[].revents */</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3) <b><a href="/docs/linux/man/3-zmq_send/">zmq_send</a></b>(3) <b><a href="/docs/linux/man/3-zmq_recv/">zmq_recv</a></b>(3) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p>
<p>Your operating system documentation for the <i>poll()</i> system call.</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
