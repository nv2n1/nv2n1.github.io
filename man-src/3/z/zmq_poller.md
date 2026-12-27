---
title: "zmq_poller(3)"
name: "zmq_poller"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_poller/"
description: "zmq_poller – input/output multiplexing"
---

<p>zmq_poller – input/output multiplexing</p> <h2>SYNOPSIS</h2>
<pre><code>void *zmq_poller_new (void);
int zmq_poller_destroy (void **poller_p);
int zmq_poller_size (void *poller);
int zmq_poller_add (void *poller, void *socket, void *user_data, short events);
int zmq_poller_modify (void *poller, void *socket, short events);
int zmq_poller_remove (void *poller, void *socket);
int zmq_poller_add_fd (void *poller, int fd, void *user_data, short events);
int zmq_poller_modify_fd (void *poller, int fd, short events);
int zmq_poller_remove_fd (void *poller, int fd);
int zmq_poller_wait (void *poller, zmq_poller_event_t *event, long timeout);
int zmq_poller_wait_all (void *poller, zmq_poller_event_t *events, int n_events, long timeout);
int zmq_poller_fd (void *poller, zmq_fd_t *fd);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_poller</i>*_ functions provide a mechanism for applications to multiplex input/output events in a level-triggered fashion over a set of sockets.</p>
<p><i>zmq_poller_new</i> and <i>zmq_poller_destroy</i> manage the lifetime of a poller instance. <i>zmq_poller_new</i> creates and returns a new poller instance, while <i>zmq_poller_destroy</i> destroys it. A pointer to a valid poller must be passed as the <i>poller_p</i> argument of <i>zmq_poller_destroy</i>. In particular, <i>zmq_poller_destroy</i> may not be called multiple times for the same poller instance. <i>zmq_poller_destroy</i> sets the passed pointer to NULL in case of a successful execution. <i>zmq_poller_destroy</i> implicitly unregisters all registered sockets and file descriptors.</p>
<p><i>zmq_poller_size</i> queries the number of sockets or file descriptors registered with a poller. The initial size of a poller is 0, a successful add operation increases the size by 1 and a successful remove operation decreases the size by 1. The size is unaffected by the events specified.</p>
<p><i>zmq_poller_add</i>, <i>zmq_poller_modify</i> and <i>zmq_poller_remove</i> manage the 0MQ sockets registered with a poller.</p>
<p><i>zmq_poller_add</i> registers a new <i>socket</i> with a given <i>poller</i>. Both <i>poller</i> and <i>socket</i> must point to valid 0MQ objects. The <i>events</i> parameter specifies which event types the client wants to subscribe to. It is legal to specify no events (i.e. 0), and activate them later with <i>zmq_poller_modify</i>. In addition, <i>user_data</i> may be specified, which is not used by the poller, but passed back to the caller when an event was signalled in a call to <i>zmq_poller_wait</i> or <i>zmq_poller_wait_all</i>. <i>user_data</i> may be NULL. If it is not NULL, it must be a valid pointer. Otherwise, behaviour is undefined. You must only add a socket to a single poller instance once (unless <i>zmq_poller_remove</i> has been called for that socket before). You may add a socket to multiple poller instances, if the socket itself is explicitly thread-safe (Server, Client, ...). If the socket is not, you may invoke undefined behavior.</p>
<p><i>zmq_poller_modify</i> modifies the subscribed events for a socket. It is legal to specify no events (i.e. 0) to disable events temporarily, and reactivate them later with another call to <i>zmq_poller_modify</i>.</p>
<p><i>zmq_poller_remove</i> removes a socket registration completely. <i>zmq_poller_remove</i> must be called before a socket is closed with <i>zmq_close</i>.</p>
<p>Note that it is not necessary to call <i>zmq_poller_remove</i> for any socket before calling <i>zmq_poller_destroy</i>.</p>
<p>Also note that calling <i>zmq_poller_remove</i> is not equivalent to calling <i>zmq_poller_modify</i> with no events. <i>zmq_poller_modify</i> does not free resources associated with the socket registration, and requires that the <i>socket</i> remains valid.</p>
<p><i>zmq_poller_add_fd</i>, <i>zmq_poller_modify_fd</i> and <i>zmq_poller_remove_fd</i> are analogous to the previous functions but manage regular file descriptors registered with a poller. On Windows, these functions can only be used with WinSock sockets.</p>
<p>In the following, 0MQ sockets added with <i>zmq_poller_add</i> and file descriptors added with <i>zmq_poller_add_fd</i> are referred to as <i>registered objects</i>.</p>
<p>The <b>zmq_poller_event_t</b> structure is defined as follows:</p>
 <pre>typedef struct
{
    void *socket;
    zmq_fd_t fd;
    void *user_data;
    short events;
} zmq_poller_event_t;</pre> <p>For each registered object, <i>zmq_poller_wait_all()</i> shall examine the registered objects for the event(s) currently registered.</p>
<p>If none of the registered events have occurred, <i>zmq_poller_wait_all</i> shall wait <i>timeout</i> milliseconds for an event to occur on any of the registered objects. If the value of <i>timeout</i> is 0, <i>zmq_poller_wait_all</i> shall return immediately. If the value of <i>timeout</i> is -1, <i>zmq_poller_wait_all</i> shall block indefinitely until one event has occurred on any of the registered objects.</p>
<p>The <i>events</i> argument <i>zmq_poller_wait_all</i> must be a pointer to an array of at least <i>n_events</i> elements. Behaviour is undefined if <i>events</i> does not point to an array of at least <i>n_events</i> elements.</p>
<p><i>zmq_poller_wait_all</i> returns at most <i>n_events</i> events. If more than <i>n_events</i> events were signalled, only an unspecified subset of the signalled events is returned through <i>events</i>.</p>
<p>A caller is advised to ensure that <i>n_events</i> is equal to the number of registered objects. Otherwise, a livelock situation may result: If more than <i>n_events</i> registered objects have an active event on each call to <i>zmq_poller_wait_all</i>, it might happen that the same subset of registered objects is always returned, and the caller never notices the events on the others. The number of objects registered can be queried with <i>zmq_poller_size</i>.</p>
<p><i>zmq_poller_wait_all</i> returns the number of valid elements. The valid elements are placed in positions <i>0</i> to <i>n_events - 1</i> in the <i>events</i> array. All members of a valid element are set to valid values by <i>zmq_poller_wait_all</i>. For socket events <i>socket</i> is non-null and <i>fd</i> is an operating system specific value for an invalid socket (-1 or INVALID_SOCKET). For fd events <i>socket</i> is NULL and <i>fd</i> is a valid file descriptor. The client does therefore not need to initialize the contents of the events array before a call to <i>zmq_poller_wait_all</i>. It is unspecified whether the the remaining elements of <i>events</i> are written to by <i>zmq_poller_wait_all</i>.</p>
<p><i>zmq_poller_fd</i> queries the file descriptor associated with the zmq_poller, and stores it in the address pointer to by <i>fd</i>. The zmq_poller is only guaranteed to have a file descriptor if at least one thread-safe socket is currently registered.</p>
<p>Note that closing a socket that is registered in a poller leads to undefined behavior. The socket must be unregistered first.</p> <h2>EVENT TYPES</h2>
<p>The <i>events</i> parameter of <i>zmq_poller_add</i> and <i>zmq_poller_modify</i>, and the <i>events</i> member of the zmq_poller_event_t structure are bit masks constructed by OR’ing a combination of the following event flags:</p>
<p><b>ZMQ_POLLIN</b></p>
<p>For 0MQ sockets, at least one message may be received from the <i>socket</i> without blocking. For standard sockets this is equivalent to the <i>POLLIN</i> flag of the <i>poll()</i> system call and generally means that at least one byte of data may be read from <i>fd</i> without blocking.</p>
<p><b>ZMQ_POLLOUT</b></p>
<p>For 0MQ sockets, at least one message may be sent to the <i>socket</i> without blocking. For standard sockets this is equivalent to the <i>POLLOUT</i> flag of the <i>poll()</i> system call and generally means that at least one byte of data may be written to <i>fd</i> without blocking.</p>
<p><b>ZMQ_POLLERR</b></p>
<p>For 0MQ sockets this flag has no effect on the <i>zmq_poller_add</i> and <i>zmq_poller_modify</i> functions, and is never set in the <i>events</i> member of the zmq_poller_event_t structure. For standard sockets, this flag is passed through <i>zmq_poller_wait_all</i> to the underlying <i>poll()</i> system call and generally means that some sort of error condition is present on the socket specified by <i>fd</i>.</p>
<p><b>ZMQ_POLLPRI</b></p>
<p>For 0MQ sockets this flag has no effect on the <i>zmq_poller_add</i> and <i>zmq_poller_modify</i> functions, and is never set in the <i>events</i> member of the zmq_poller_event_t structure. For standard sockets this means there is urgent data to read. Refer to the POLLPRI flag for more information. For a file descriptor, refer to your OS documentation: as an example, GPIO interrupts are signaled through a POLLPRI event. This flag has no effect on Windows.</p>

<p><br/>
<b>Note</b></p><p>The <i>zmq_poller</i>*_ functions may be implemented or emulated using operating system interfaces other than <i>poll()</i>, and as such may be subject to the limits of those interfaces in ways not defined in this documentation.</p>
 <h2>THREAD SAFETY</h2>
<p>Like most other 0MQ objects, a poller is not thread-safe. All operations must be called from the same thread. Otherwise, behaviour is undefined.</p>
<p>In addition to that, if you want to add a socket to multiple existing poller instances, the socket itself needs to be thread-safe (Server, Client, ...). Otherwise, behaviour is undefined.</p> <h2>RETURN VALUE</h2>
<p><i>zmq_poller_new</i> returns a valid pointer to a poller, or NULL in case of a failure.</p>
<p>All functions that return an int, return -1 in case of a failure. In that case, zmq_errno() can be used to query the type of the error as described below.</p>
<p><i>zmq_poller_wait_all</i> returns the number of events signalled and returned in the events array. It never returns 0.</p>
<p>All other functions return 0 in case of a successful execution.</p> <h2>ERRORS</h2>
<p>On <i>zmq_poller_new</i>:</p>
<p><b>ENOMEM</b></p>
<p>A new poller could not be allocated successfully.</p>
<p>On <i>zmq_poller_destroy</i>:</p>
<p><b>EFAULT</b></p>
<p><i>poller_p</i> did not point to a valid poller. Note that passing an invalid pointer (e.g. pointer to deallocated memory) may cause undefined behaviour (e.g. an access violation).</p>
<p>On <i>zmq_poller_size</i>:</p>
<p><b>EFAULT</b></p>
<p><i>poller</i> did not point to a valid poller. Note that passing an invalid pointer (e.g. pointer to deallocated memory) may cause undefined behaviour (e.g. an access violation).</p>
<p>On <i>zmq_poller_add</i>, <i>zmq_poller_modify</i> and <i>zmq_poller_remove</i>:</p>
<p><b>EFAULT</b></p>
<p><i>poller</i> did not point to a valid poller. Note that passing an invalid pointer (e.g. pointer to deallocated memory) may cause undefined behaviour (e.g. an access violation).</p>
<p><b>ENOTSOCK</b></p>
<p><i>socket</i> did not point to a valid socket. Note that passing an invalid pointer (e.g. pointer to deallocated memory) may cause undefined behaviour (e.g. an access violation).</p>
<p>On <i>zmq_poller_add</i>:</p>
<p><b>EMFILE</b></p>
<p>TODO</p>
<p>On <i>zmq_poller_add</i> or <i>zmq_poller_add_fd</i>:</p>
<p><b>ENOMEM</b></p>
<p>Necessary resources could not be allocated.</p>
<p><b>EINVAL</b></p>
<p><i>socket</i> resp. <i>fd</i> was already registered with the poller.</p>
<p>On <i>zmq_poller_modify</i>, <i>zmq_poller_modify_fd</i>, <i>zmq_poller_remove</i> or <i>zmq_poller_remove_fd</i>:</p>
<p><b>EINVAL</b></p>
<p><i>socket</i> resp. <i>fd</i> was not registered with the poller.</p>
<p>On <i>zmq_poller_add_fd</i>, <i>zmq_poller_modify_fd</i> and <i>zmq_poller_remove_fd</i>:</p>
<p><b>EBADF</b></p>
<p>The <i>fd</i> specified was the retired fd.</p>
<p>On <i>zmq_poller_wait</i> and <i>zmq_poller_wait_all</i>:</p>
<p><b>ENOMEM</b></p>
<p>Necessary resources could not be allocated.</p>
<p><b>ETERM</b></p>
<p>At least one of the registered objects is a <i>socket</i> whose associated 0MQ <i>context</i> was terminated.</p>
<p><b>EFAULT</b></p>
<p>The provided <i>events</i> was NULL, or <i>poller</i> did not point to a valid poller, or there are no registered objects or all event subscriptions are disabled and <i>timeout</i> was negative.</p>
<p><b>EINTR</b></p>
<p>The operation was interrupted by delivery of a signal before any events were available.</p>
<p><b>EAGAIN</b></p>
<p>No registered event was signalled before the timeout was reached.</p>
<p>On <i>zmq_poller_fd</i>:</p>
<p><b>EINVAL</b></p>
<p>The poller has no associated file descriptor.</p>
<p><b>EFAULT</b></p>
<p>The provided <i>poller</i> did not point to a valid poller.</p> <h2>EXAMPLE</h2>
<p><b>Polling indefinitely for input events on both a 0MQ socket and a standard socket.</b>.</p>
 <pre>void *poller = zmq_poller_new ();
/* First item refers to 0MQ socket 'socket' */
zmq_poller_add (poller, socket, NULL, ZMQ_POLLIN);
/* Second item refers to standard socket 'fd' */
zmq_poller_add_fd (poller, fd, NULL, ZMQ_POLLIN);
zmq_poller_event_t events [2];
/* Poll for events indefinitely */
int rc = zmq_poller_wait_all (poller, events, 2, -1);
assert (rc &gt;= 0);
/* Returned events will be stored in 'events' */
for (int i = 0; i &lt; 2; ++i) {
    if (events[i].socket == socket &amp;&amp; events[i].events &amp; ZMQ_POLLIN) {
        // ...
    } else if (events[i].fd == fd &amp;&amp; events[i].events &amp; ZMQ_POLLIN)) {
        // ...
    }
}
zmq_poller_destroy (&amp;poller);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3) <b><a href="/docs/linux/man/3-zmq_send/">zmq_send</a></b>(3) <b><a href="/docs/linux/man/3-zmq_recv/">zmq_recv</a></b>(3) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
