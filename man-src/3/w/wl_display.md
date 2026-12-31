---
title: "wl_display(3)"
name: "wl_display"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_display/"
description: "wl_display – Represents a connection to the compositor and acts as a proxy to the wl_display singleton object."
---

<p>wl_display – Represents a connection to the compositor and acts as a proxy to the <b>wl_display</b> singleton object.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-core.h&gt;</code></pre><h3>Public Member Functions</h3><pre><code>struct wl_client * wl_client_create (struct wl_display *display, int fd)
struct wl_display * wl_display_create (void)
void wl_display_destroy (struct wl_display *display)
void wl_display_set_global_filter (struct wl_display *display, wl_display_global_filter_func_t filter, void *data)
uint32_t wl_display_get_serial (const struct wl_display *display)
uint32_t wl_display_next_serial (struct wl_display *display)
void wl_display_destroy_clients (struct wl_display *display)
void wl_display_set_default_max_buffer_size (struct wl_display *display, size_t max_buffer_size)
const char * wl_display_add_socket_auto (struct wl_display *display)
int wl_display_add_socket_fd (struct wl_display *display, int sock_fd)
int wl_display_remove_socket_fd (struct wl_display *display, int sock_fd)
int wl_display_add_socket (struct wl_display *display, const char *name)
struct wl_protocol_logger * wl_display_add_protocol_logger (struct wl_display *display, wl_protocol_logger_func_t func, void *user_data)
uint32_t * wl_display_add_shm_format (struct wl_display *display, uint32_t format)
struct wl_list * wl_display_get_client_list (struct wl_display *display)
struct wl_event_queue * wl_display_create_queue (struct wl_display *display)
struct wl_event_queue * wl_display_create_queue_with_name (struct wl_display *display, const char *name)
struct wl_display * wl_display_connect_to_fd (int fd)
struct wl_display * wl_display_connect (const char *name)
void wl_display_disconnect (struct wl_display *display)
int wl_display_get_fd (struct wl_display *display)
int wl_display_roundtrip_queue (struct wl_display *display, struct wl_event_queue *queue)
int wl_display_roundtrip (struct wl_display *display)
int wl_display_read_events (struct wl_display *display)
int wl_display_prepare_read_queue (struct wl_display *display, struct wl_event_queue *queue)
int wl_display_prepare_read (struct wl_display *display)
void wl_display_cancel_read (struct wl_display *display)
int wl_display_dispatch_queue_timeout (struct wl_display *display, struct wl_event_queue *queue, const struct timespec *timeout)
int wl_display_dispatch_queue (struct wl_display *display, struct wl_event_queue *queue)
int wl_display_dispatch_queue_pending (struct wl_display *display, struct wl_event_queue *queue)
int wl_display_dispatch_queue_pending_single (struct wl_display *display, struct wl_event_queue *queue)
int wl_display_dispatch (struct wl_display *display)
int wl_display_dispatch_pending (struct wl_display *display)
int wl_display_dispatch_pending_single (struct wl_display *display)
int wl_display_get_error (struct wl_display *display)
uint32_t wl_display_get_protocol_error (struct wl_display *display, const struct wl_interface **interface, uint32_t *id)
int wl_display_flush (struct wl_display *display)
void wl_display_set_max_buffer_size (struct wl_display *display, size_t max_buffer_size)</code></pre><h3>Data Fields</h3><p>struct wl_event_loop * loop bool run uint32_t next_global_name uint32_t serial struct wl_list registry_resource_list struct wl_list global_list struct wl_list socket_list struct wl_list client_list struct wl_list protocol_loggers struct wl_priv_signal destroy_signal struct wl_priv_signal create_client_signal struct wl_array additional_shm_formats wl_display_global_filter_func_t global_filter void * global_filter_data int terminate_efd struct wl_event_source * term_source size_t max_buffer_size</p><h2>Detailed Description</h2>
<p>Represents a connection to the compositor and acts as a proxy to the <b>wl_display</b> singleton object.</p>
<p>A <b>wl_display</b> object represents a client connection to a Wayland compositor. It is created with either <b>wl_display_connect()</b> or <b>wl_display_connect_to_fd()</b>. A connection is terminated using <b>wl_display_disconnect()</b>.</p>

<p>A <b>wl_display</b> is also used as the <b>wl_proxy</b> for the <b>wl_display</b> singleton object on the compositor side.</p>

<p>A <b>wl_display</b> object handles all the data sent from and to the compositor. When a <b>wl_proxy</b> marshals a request, it will write its wire representation to the display's write buffer. The data is sent to the compositor when the client calls <b>wl_display_flush()</b>.</p>

<p>Incoming data is handled in two steps: queueing and dispatching. In the queue step, the data coming from the display fd is interpreted and added to a queue. On the dispatch step, the handler for the incoming event set by the client on the corresponding <b>wl_proxy</b> is called.</p>

<p>A <b>wl_display</b> has at least one event queue, called the <i>default queue</i>. Clients can create additional event queues with <b>wl_display_create_queue()</b> and assign <b>wl_proxy</b>'s to it. Events occurring in a particular proxy are always queued in its assigned queue. A client can ensure that a certain assumption, such as holding a lock or running from a given thread, is true when a proxy event handler is called by assigning that proxy to an event queue and making sure that this queue is only dispatched when the assumption holds.</p>

<p>The default queue is dispatched by calling <b>wl_display_dispatch()</b>. This will dispatch any events queued on the default queue and attempt to read from the display fd if it's empty. Events read are then queued on the appropriate queues according to the proxy assignment.</p>

<p>A user created queue is dispatched with <b>wl_display_dispatch_queue()</b>. This function behaves exactly the same as <b>wl_display_dispatch()</b> but it dispatches given queue instead of the default queue.</p>

<p>A real world example of event queue usage is Mesa's implementation of eglSwapBuffers() for the Wayland platform. This function might need to block until a frame callback is received, but dispatching the default queue could cause an event handler on the client to start drawing again. This problem is solved using another event queue, so that only the events handled by the EGL code are dispatched during the block.</p>

<p>This creates a problem where a thread dispatches a non-default queue, reading all the data from the display fd. If the application would call <i><a href="/docs/linux/man/2-poll/">poll</a>(2)</i> after that it would block, even though there might be events queued on the default queue. Those events should be dispatched with <b>wl_display_dispatch_pending()</b> or <b>wl_display_dispatch_queue_pending()</b> before flushing and blocking.</p> <h2>Member Function Documentation</h2> <h3>struct <b>wl_client</b> * wl_client_create (struct <b>wl_display</b> * display, int fd)</h3>
<p>Create a client for the given file descriptor</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display object
<br/>
<i>fd</i> The file descriptor for the socket to the client</p>
<p><b>Returns</b></p>
<p>The new client object or NULL on failure.</p>
<p>Given a file descriptor corresponding to one end of a socket, this function will create a <b>wl_client</b> struct and add the new client to the compositors client list. At that point, the client is initialized and ready to run, as if the client had connected to the servers listening socket. When the client eventually sends requests to the compositor, the <b>wl_client</b> argument to the request handler will be the <b>wl_client</b> returned from this function.</p>

<p>The other end of the socket can be passed to <b>wl_display_connect_to_fd()</b> on the client side or used with the WAYLAND_SOCKET environment variable on the client side.</p>

<p>Listeners added with <b>wl_display_add_client_created_listener()</b> will be notified by this function after the client is fully constructed.</p>

<p>On failure this function sets errno accordingly and returns NULL.</p>

<p>On success, the new client object takes the ownership of the file descriptor. On failure, the ownership of the socket endpoint file descriptor is unchanged, it is the responsibility of the caller to perform cleanup, e.g. call close().</p> <h3>struct <b>wl_protocol_logger</b> * wl_display_add_protocol_logger (struct <b>wl_display</b> * display, <b>wl_protocol_logger_func_t</b> func, void * user_data)</h3>
<p>Adds a new protocol logger.</p>

<p>When a new protocol message arrives or is sent from the server all the protocol logger functions will be called, carrying the <i>user_data</i> pointer, the type of the message (request or event) and the actual message. The lifetime of the messages passed to the logger function ends when they return so the messages cannot be stored and accessed later.</p>

<p><i>errno</i> is set on error.</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display object
<br/>
<i>func</i> The function to call to log a new protocol message
<br/>
<i>user_data</i> The user data pointer to pass to <i>func</i></p>
<p><b>Returns</b></p>
<p>The protocol logger object on success, NULL on failure.</p>
<p><b>See also</b></p>
<p><b>wl_protocol_logger_destroy</b></p> <h3>uint32_t * wl_display_add_shm_format (struct <b>wl_display</b> * display, uint32_t format)</h3>
<p>Add support for a wl_shm pixel format</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display object
<br/>
<i>format</i> The wl_shm pixel format to advertise</p>
<p><b>Returns</b></p>
<p>A pointer to the wl_shm format that was added to the list or NULL if adding it to the list failed.</p>
<p>Add the specified wl_shm format to the list of formats the wl_shm object advertises when a client binds to it. Adding a format to the list means that clients will know that the compositor supports this format and may use it for creating wl_shm buffers. The compositor must be able to handle the pixel format when a client requests it.</p>

<p>The compositor by default supports WL_SHM_FORMAT_ARGB8888 and WL_SHM_FORMAT_XRGB8888.</p> <h3>int wl_display_add_socket (struct <b>wl_display</b> * display, const char * name)</h3>
<p>Add a socket to Wayland display for the clients to connect.</p>

<p><b>Parameters</b></p>
<p><i>display</i> Wayland display to which the socket should be added.
<br/>
<i>name</i> Name of the Unix socket.</p>
<p><b>Returns</b></p>
<p>0 if success. -1 if failed.</p>
<p>This adds a Unix socket to Wayland display which can be used by clients to connect to Wayland display.</p>

<p>If NULL is passed as name, then it would look for WAYLAND_DISPLAY env variable for the socket name. If WAYLAND_DISPLAY is not set, then default wayland-0 is used.</p>

<p>If the socket name is a relative path, the Unix socket will be created in the directory pointed to by environment variable XDG_RUNTIME_DIR. If XDG_RUNTIME_DIR is invalid or not set, then this function fails and returns -1.</p>

<p>If the socket name is an absolute path, then it is used as-is for the the Unix socket.</p>

<p>The length of the computed socket path must not exceed the maximum length of a Unix socket path. The function also fails if the user does not have write permission in the directory or if the path is already in use.</p> <h3>const char * wl_display_add_socket_auto (struct <b>wl_display</b> * display)</h3>
<p>Automatically pick a Wayland display socket for the clients to connect to.</p>

<p><b>Parameters</b></p>
<p><i>display</i> Wayland display to which the socket should be added.</p>
<p><b>Returns</b></p>
<p>The socket name if success. NULL if failed.</p>
<p>This adds a Unix socket to Wayland display which can be used by clients to connect to Wayland display. The name of the socket is chosen automatically as the first available name in the sequence &quot;wayland-0&quot;, &quot;wayland-1&quot;, &quot;wayland-2&quot;, ..., &quot;wayland-32&quot;.</p>

<p>The string returned by this function is owned by the library and should not be freed.</p>

<p><b>See also</b></p>
<p><b>wl_display_add_socket</b></p> <h3>int wl_display_add_socket_fd (struct <b>wl_display</b> * display, int sock_fd)</h3>
<p>Add a socket with an existing fd to Wayland display for the clients to connect.</p>

<p><b>Parameters</b></p>
<p><i>display</i> Wayland display to which the socket should be added.
<br/>
<i>sock_fd</i> The existing socket file descriptor to be used</p>
<p><b>Returns</b></p>
<p>0 if success. -1 if failed.</p>
<p>The existing socket fd must already be created, opened, and locked. The fd must be properly set to CLOEXEC and bound to a socket file with both bind() and listen() already called.</p>

<p>On success, the socket fd ownership is transferred to libwayland: libwayland will close the socket when the display is destroyed or when <b>wl_display_remove_socket_fd()</b> is called.</p> <h3>void wl_display_cancel_read (struct <b>wl_display</b> * display)</h3>
<p>Cancel read intention on display's fd</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display context object</p>
<p>After a thread successfully called <b>wl_display_prepare_read()</b> it must either call <b>wl_display_read_events()</b> or <b>wl_display_cancel_read()</b>. If the threads do not follow this rule it will lead to deadlock.</p>

<p><b>See also</b></p>
<p><b>wl_display_prepare_read()</b>, <b>wl_display_read_events()</b></p> <h3>struct <b>wl_display</b> * wl_display_connect (const char * name)</h3>
<p>Connect to a Wayland display</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of the Wayland display to connect to</p>
<p><b>Returns</b></p>
<p>A <b>wl_display</b> object or NULL on failure</p>
<p>Connect to the Wayland display named name. If name is NULL, its value will be replaced with the WAYLAND_DISPLAY environment variable if it is set, otherwise display &quot;wayland-0&quot; will be used.</p>

<p>If WAYLAND_SOCKET is set, it's interpreted as a file descriptor number referring to an already opened socket. In this case, the socket is used as-is and name is ignored.</p>

<p>If name is a relative path, then the socket is opened relative to the XDG_RUNTIME_DIR directory.</p>

<p>If name is an absolute path, then that path is used as-is for the location of the socket at which the Wayland server is listening; no qualification inside XDG_RUNTIME_DIR is attempted.</p>

<p>If name is NULL and the WAYLAND_DISPLAY environment variable is set to an absolute pathname, then that pathname is used as-is for the socket in the same manner as if name held an absolute path. Support for absolute paths in name and WAYLAND_DISPLAY is present since Wayland version 1.15.</p> <h3>struct <b>wl_display</b> * wl_display_connect_to_fd (int fd)</h3>
<p>Connect to Wayland display on an already open fd</p>

<p><b>Parameters</b></p>
<p><i>fd</i> The fd to use for the connection</p>
<p><b>Returns</b></p>
<p>A <b>wl_display</b> object or NULL on failure</p>
<p>The <b>wl_display</b> takes ownership of the fd and will close it when the display is destroyed. The fd will also be closed in case of failure.</p> <h3>struct <b>wl_display</b> * wl_display_create (void )</h3>
<p>Create Wayland display object.</p>

<p><b>Returns</b></p>
<p>The Wayland display object. Null if failed to create</p>
<p>This creates the <b>wl_display</b> object.</p> <h3>struct <b>wl_event_queue</b> * wl_display_create_queue (struct <b>wl_display</b> * display)</h3>
<p>Create a new event queue for this display</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display context object</p>
<p><b>Returns</b></p>
<p>A new event queue associated with this display or NULL on failure.</p> <h3>struct <b>wl_event_queue</b> * wl_display_create_queue_with_name (struct <b>wl_display</b> * display, const char * name)</h3>
<p>Create a new event queue for this display and give it a name</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display context object
<br/>
<i>name</i> A human readable queue name</p>
<p><b>Returns</b></p>
<p>A new event queue associated with this display or NULL on failure.</p> <h3>void wl_display_destroy (struct <b>wl_display</b> * display)</h3>
<p>Destroy Wayland display object.</p>

<p><b>Parameters</b></p>
<p><i>display</i> The Wayland display object which should be destroyed.</p>
<p>This function emits the <b>wl_display</b> destroy signal, releases all the sockets added to this display, free's all the globals associated with this display, free's memory of additional shared memory formats and destroy the display object.</p>

<p><b>See also</b></p>
<p><b>wl_display_add_destroy_listener</b></p> <h3>void wl_display_destroy_clients (struct <b>wl_display</b> * display)</h3>
<p>Destroy all clients connected to the display</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display object</p>
<p>This function should be called right before <b>wl_display_destroy()</b> to ensure all client resources are closed properly. Destroying a client from within <b>wl_display_destroy_clients()</b> is safe, but creating one will leak resources and raise a warning.</p> <h3>void wl_display_disconnect (struct <b>wl_display</b> * display)</h3>
<p>Close a connection to a Wayland display</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display context object</p>
<p>Close the connection to display. The <b>wl_proxy</b> and <b>wl_event_queue</b> objects need to be manually destroyed by the caller before disconnecting.</p> <h3>int wl_display_dispatch (struct <b>wl_display</b> * display)</h3>
<p>Process incoming events</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display context object</p>
<p><b>Returns</b></p>
<p>The number of dispatched events on success or -1 on failure</p>
<p>Dispatch events on the default event queue.</p>

<p>If the default event queue is empty, this function blocks until there are events to be read from the display fd. Events are read and queued on the appropriate event queues. Finally, events on the default event queue are dispatched. On failure -1 is returned and errno set appropriately.</p>

<p>In a multi threaded environment, do not manually wait using poll() (or equivalent) before calling this function, as doing so might cause a dead lock. If external reliance on poll() (or equivalent) is required, see <b>wl_display_prepare_read_queue()</b> of how to do so.</p>

<p>This function is thread safe as long as it dispatches the right queue on the right thread. It is also compatible with the multi thread event reading preparation API (see <b>wl_display_prepare_read_queue()</b>), and uses the equivalent functionality internally. It is not allowed to call this function while the thread is being prepared for reading events, and doing so will cause a dead lock.</p>

<p><b>Note</b></p>
<p>It is not possible to check if there are events on the queue or not. For dispatching default queue events without blocking, see <b>wl_display_dispatch_pending()</b>.</p>
<p><b>See also</b></p>
<p><b>wl_display_dispatch_pending()</b>, <b>wl_display_dispatch_queue()</b>, <b>wl_display_read_events()</b></p> <h3>int wl_display_dispatch_pending (struct <b>wl_display</b> * display)</h3>
<p>Dispatch default queue events without reading from the display fd</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display context object</p>
<p><b>Returns</b></p>
<p>The number of dispatched events or -1 on failure</p>
<p>This function dispatches events on the main event queue. It does not attempt to read the display fd and simply returns zero if the main queue is empty, i.e., it doesn't block.</p>

<p><b>See also</b></p>
<p><b>wl_display_dispatch()</b>, <b>wl_display_dispatch_queue()</b>, <b>wl_display_flush()</b></p> <h3>int wl_display_dispatch_pending_single (struct <b>wl_display</b> * display)</h3>
<p>Dispatch at most one pending event in the default event queue.</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display context object</p>
<p><b>Returns</b></p>
<p>The number of dispatched events (0 or 1) on success or -1 on failure</p>
<p>Dispatch at most one pending event for objects assigned to the default event queue. On failure -1 is returned and errno set appropriately. If there are no events queued, this function returns immediately.</p>

<p><b>Since</b></p>
<p>1.25.0</p> <h3>int wl_display_dispatch_queue (struct <b>wl_display</b> * display, struct <b>wl_event_queue</b> * queue)</h3>
<p>Dispatch events in an event queue</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display context object
<br/>
<i>queue</i> The event queue to dispatch</p>
<p><b>Returns</b></p>
<p>The number of dispatched events on success or -1 on failure</p>
<p>Dispatch events on the given event queue.</p>

<p>If the given event queue is empty, this function blocks until there are events to be read from the display fd. Events are read and queued on the appropriate event queues. Finally, events on given event queue are dispatched. On failure -1 is returned and errno set appropriately.</p>

<p>In a multi threaded environment, do not manually wait using poll() (or equivalent) before calling this function, as doing so might cause a dead lock. If external reliance on poll() (or equivalent) is required, see <b>wl_display_prepare_read_queue()</b> of how to do so.</p>

<p>This function is thread safe as long as it dispatches the right queue on the right thread. It is also compatible with the multi thread event reading preparation API (see <b>wl_display_prepare_read_queue()</b>), and uses the equivalent functionality internally. It is not allowed to call this function while the thread is being prepared for reading events, and doing so will cause a dead lock.</p>

<p>It can be used as a helper function to ease the procedure of reading and dispatching events.</p>

<p><b>Note</b></p>
<p>Since Wayland 1.5 the display has an extra queue for its own events (i. e. delete_id). This queue is dispatched always, no matter what queue we passed as an argument to this function. That means that this function can return even when it has not dispatched any event for the given queue.</p>
<p><b>See also</b></p>
<p><b>wl_display_dispatch()</b>, <b>wl_display_dispatch_pending()</b>, <b>wl_display_dispatch_queue_pending()</b>, <b>wl_display_prepare_read_queue()</b></p> <h3>int wl_display_dispatch_queue_pending (struct <b>wl_display</b> * display, struct <b>wl_event_queue</b> * queue)</h3>
<p>Dispatch pending events in an event queue</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display context object
<br/>
<i>queue</i> The event queue to dispatch</p>
<p><b>Returns</b></p>
<p>The number of dispatched events on success or -1 on failure</p>
<p>Dispatch all incoming events for objects assigned to the given event queue. On failure -1 is returned and errno set appropriately. If there are no events queued, this function returns immediately.</p>

<p><b>Since</b></p>
<p>1.0.2</p> <h3>int wl_display_dispatch_queue_pending_single (struct <b>wl_display</b> * display, struct <b>wl_event_queue</b> * queue)</h3>
<p>Dispatch at most one pending event in an event queue</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display context object
<br/>
<i>queue</i> The event queue to dispatch</p>
<p><b>Returns</b></p>
<p>The number of dispatched events (0 or 1) on success or -1 on failure</p>
<p>Dispatch at most one pending event for objects assigned to the given event queue. On failure -1 is returned and errno set appropriately. If there are no events queued, this function returns immediately.</p>

<p><b>Since</b></p>
<p>1.25.0</p> <h3>int wl_display_dispatch_queue_timeout (struct <b>wl_display</b> * display, struct <b>wl_event_queue</b> * queue, const struct timespec * timeout)</h3>
<p>Dispatch events in an event queue with a timeout</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display context object
<br/>
<i>queue</i> The event queue to dispatch
<br/>
<i>timeout</i> A timeout describing how long the call should block trying to dispatch events</p>
<p><b>Returns</b></p>
<p>The number of dispatched events on success, -1 on failure</p>
<p>This function behaves identical to <b>wl_display_dispatch_queue()</b> except that it also takes a timeout and returns 0 if the timeout elapsed.</p>

<p>Passing NULL as a timeout means an infinite timeout. An empty timespec causes <b>wl_display_dispatch_queue_timeout()</b> to return immediately even if no events have been dispatched.</p>

<p>If a timeout is passed to <b>wl_display_dispatch_queue_timeout()</b> it is updated to the remaining time.</p>

<p><b>See also</b></p>
<p><b>wl_display_dispatch_queue()</b></p> <h3>int wl_display_flush (struct <b>wl_display</b> * display)</h3>
<p>Send all buffered requests on the display to the server</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display context object</p>
<p><b>Returns</b></p>
<p>The number of bytes sent on success or -1 on failure</p>
<p>Send all buffered data on the client side to the server. Clients should always call this function before blocking on input from the display fd. On success, the number of bytes sent to the server is returned. On failure, this function returns -1 and errno is set appropriately.</p>

<p><b>wl_display_flush()</b> never blocks. It will write as much data as possible, but if all data could not be written, errno will be set to EAGAIN and -1 returned. In that case, use poll on the display file descriptor to wait for it to become writable again.</p> <h3>struct <b>wl_list</b> * wl_display_get_client_list (struct <b>wl_display</b> * display)</h3>
<p>Get the list of currently connected clients</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display object</p>
<p>This function returns a pointer to the list of clients currently connected to the display. You can iterate on the list by using the <i>wl_client_for_each</i> macro. The returned value is valid for the lifetime of the <i>display</i>. You must not modify the returned list, but only access it.</p>

<p><b>See also</b></p>
<p><b>wl_client_for_each()</b></p>
<p><b>wl_client_get_link()</b></p>

<p><b>wl_client_from_link()</b></p> <h3>int wl_display_get_error (struct <b>wl_display</b> * display)</h3>
<p>Retrieve the last error that occurred on a display</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display context object</p>
<p><b>Returns</b></p>
<p>The last error that occurred on display or 0 if no error occurred</p>
<p>Return the last error that occurred on the display. This may be an error sent by the server or caused by the local client.</p>

<p><b>Note</b></p>
<p>Errors are <b>fatal</b>. If this function returns non-zero the display can no longer be used.</p> <h3>int wl_display_get_fd (struct <b>wl_display</b> * display)</h3>
<p>Get a display context's file descriptor</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display context object</p>
<p><b>Returns</b></p>
<p>Display object file descriptor</p>
<p>Return the file descriptor associated with a display so it can be integrated into the client's main loop.</p> <h3>uint32_t wl_display_get_protocol_error (struct <b>wl_display</b> * display, const struct <b>wl_interface</b> ** interface, uint32_t * id)</h3>
<p>Retrieves the information about a protocol error:</p>

<p><b>Parameters</b></p>
<p><i>display</i> The Wayland display
<br/>
<i>interface</i> if not NULL, stores the interface where the error occurred, or NULL, if unknown.
<br/>
<i>id</i> if not NULL, stores the object id that generated the error, or 0, if the object id is unknown. There's no guarantee the object is still valid; the client must know if it deleted the object.</p>
<p><b>Returns</b></p>
<p>The error code as defined in the interface specification.</p>

<pre>int err = wl_display_get_error(display);
if (err == EPROTO) {
       code = wl_display_get_protocol_error(display, &amp;interface, &amp;id);
       handle_error(code, interface, id);
}
...</pre> <h3>uint32_t wl_display_get_serial (const struct <b>wl_display</b> * display)</h3>
<p>Get the current serial number</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display object</p>
<p>This function returns the most recent serial number, but does not increment it.</p> <h3>uint32_t wl_display_next_serial (struct <b>wl_display</b> * display)</h3>
<p>Get the next serial number</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display object</p>
<p>This function increments the display serial number and returns the new value.</p> <h3>int wl_display_prepare_read (struct <b>wl_display</b> * display)</h3>
<p>Prepare to read events from the display's file descriptor</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display context object</p>
<p><b>Returns</b></p>
<p>0 on success or -1 if event queue was not empty</p>
<p>This function does the same thing as <b>wl_display_prepare_read_queue()</b> with the default queue passed as the queue.</p>

<p><b>See also</b></p>
<p><b>wl_display_prepare_read_queue</b></p> <h3>int wl_display_prepare_read_queue (struct <b>wl_display</b> * display, struct <b>wl_event_queue</b> * queue)</h3>
<p>Prepare to read events from the display's file descriptor to a queue</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display context object
<br/>
<i>queue</i> The event queue to use</p>
<p><b>Returns</b></p>
<p>0 on success or -1 if event queue was not empty</p>
<p>This function (or <b>wl_display_prepare_read()</b>) must be called before reading from the file descriptor using <b>wl_display_read_events()</b>. Calling <b>wl_display_prepare_read_queue()</b> announces the calling thread's intention to read and ensures that until the thread is ready to read and calls <b>wl_display_read_events()</b>, no other thread will read from the file descriptor. This only succeeds if the event queue is empty, and if not -1 is returned and errno set to EAGAIN.</p>

<p>If a thread successfully calls <b>wl_display_prepare_read_queue()</b>, it must either call <b>wl_display_read_events()</b> when it's ready or cancel the read intention by calling <b>wl_display_cancel_read()</b>.</p>

<p>Use this function before polling on the display fd or integrate the fd into a toolkit event loop in a race-free way. A correct usage would be (with most error checking left out):</p>

<pre>while (wl_display_prepare_read_queue(display, queue) != 0)
        wl_display_dispatch_queue_pending(display, queue);
wl_display_flush(display);
ret = poll(fds, nfds, -1);
if (has_error(ret))
        wl_display_cancel_read(display);
else
        wl_display_read_events(display);
wl_display_dispatch_queue_pending(display, queue);</pre>
<p>Here we call <b>wl_display_prepare_read_queue()</b>, which ensures that between returning from that call and eventually calling <b>wl_display_read_events()</b>, no other thread will read from the fd and queue events in our queue. If the call to <b>wl_display_prepare_read_queue()</b> fails, we dispatch the pending events and try again until we're successful.</p>

<p>The <b>wl_display_prepare_read_queue()</b> function doesn't acquire exclusive access to the display's fd. It only registers that the thread calling this function has intention to read from fd. When all registered readers call <b>wl_display_read_events()</b>, only one (at random) eventually reads and queues the events and the others are sleeping meanwhile. This way we avoid races and still can read from more threads.</p>

<p><b>See also</b></p>
<p><b>wl_display_cancel_read()</b>, <b>wl_display_read_events()</b>, <b>wl_display_prepare_read()</b></p> <h3>int wl_display_read_events (struct <b>wl_display</b> * display)</h3>
<p>Read events from display file descriptor</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display context object</p>
<p><b>Returns</b></p>
<p>0 on success or -1 on error. In case of error errno will be set accordingly</p>
<p>Calling this function will result in data available on the display file descriptor being read and read events will be queued on their corresponding event queues.</p>

<p>Before calling this function, depending on what thread it is to be called from, <b>wl_display_prepare_read_queue()</b> or <b>wl_display_prepare_read()</b> needs to be called. See <b>wl_display_prepare_read_queue()</b> for more details.</p>

<p>When being called at a point where other threads have been prepared to read (using <b>wl_display_prepare_read_queue()</b> or <b>wl_display_prepare_read()</b>) this function will sleep until all other prepared threads have either been cancelled (using <b>wl_display_cancel_read()</b>) or them self entered this function. The last thread that calls this function will then read and queue events on their corresponding event queues, and finally wake up all other <b>wl_display_read_events()</b> calls causing them to return.</p>

<p>If a thread cancels a read preparation when all other threads that have prepared to read has either called <b>wl_display_cancel_read()</b> or <b>wl_display_read_events()</b>, all reader threads will return without having read any data.</p>

<p>To dispatch events that may have been queued, call <b>wl_display_dispatch_pending()</b> or <b>wl_display_dispatch_queue_pending()</b>.</p>

<p><b>See also</b></p>
<p><b>wl_display_prepare_read()</b>, <b>wl_display_cancel_read()</b>, <b>wl_display_dispatch_pending()</b>, <b>wl_display_dispatch()</b></p> <h3>int wl_display_remove_socket_fd (struct <b>wl_display</b> * display, int sock_fd)</h3>
<p>Remove a socket fd from the Wayland display.</p>

<p><b>Parameters</b></p>
<p><i>display</i> Wayland display from which the socket should be removed.
<br/>
<i>sock_fd</i> The socket file descriptor to be removed.</p>
<p><b>Returns</b></p>
<p>0 if success. -1 if failed.</p>
<p>Remove a socket fd previously added via <b>wl_display_add_socket_fd()</b>.</p>

<p><b>Since</b></p>
<p>1.25.90</p> <h3>int wl_display_roundtrip (struct <b>wl_display</b> * display)</h3>
<p>Block until all pending request are processed by the server</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display context object</p>
<p><b>Returns</b></p>
<p>The number of dispatched events on success or -1 on failure</p>
<p>This function blocks until the server has processed all currently issued requests by sending a request to the display server and waiting for a reply before returning.</p>

<p>This function uses <b>wl_display_dispatch_queue()</b> internally. It is not allowed to call this function while the thread is being prepared for reading events, and doing so will cause a dead lock.</p>

<p><b>Note</b></p>
<p>This function may dispatch other events being received on the default queue.</p> <h3>int wl_display_roundtrip_queue (struct <b>wl_display</b> * display, struct <b>wl_event_queue</b> * queue)</h3>
<p>Block until all pending request are processed by the server</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display context object
<br/>
<i>queue</i> The queue on which to run the roundtrip</p>
<p><b>Returns</b></p>
<p>The number of dispatched events on success or -1 on failure</p>
<p>This function blocks until the server has processed all currently issued requests by sending a request to the display server and waiting for a reply before returning.</p>

<p>This function uses <b>wl_display_dispatch_queue()</b> internally. It is not allowed to call this function while the thread is being prepared for reading events, and doing so will cause a dead lock.</p>

<p><b>Note</b></p>
<p>This function may dispatch other events being received on the given queue.</p>
<p><b>See also</b></p>
<p><b>wl_display_roundtrip()</b></p> <h3>void wl_display_set_default_max_buffer_size (struct <b>wl_display</b> * display, size_t max_buffer_size)</h3>
<p>Sets the default maximum size for connection buffers of new clients</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display object
<br/>
<i>max_buffer_size</i> The default maximum size of the connection buffers</p>
<p>This function sets the default size of the internal connection buffers for new clients. It doesn't change the buffer size for existing <b>wl_client</b>.</p>

<p>The connection buffer size of an existing <b>wl_client</b> can be adjusted using <b>wl_client_set_max_buffer_size()</b>.</p>

<p>The actual size of the connection buffers is a power of two, the requested <i>max_buffer_size</i> is therefore rounded up to the nearest power of two value.</p>

<p>The minimum buffer size is 4096.</p>

<p><b>See also</b></p>
<p><b>wl_client_set_max_buffer_size</b></p>
<p><b>Since</b></p>
<p>1.22.90</p> <h3>void wl_display_set_global_filter (struct <b>wl_display</b> * display, <b>wl_display_global_filter_func_t</b> filter, void * data)</h3>
<p>Set a filter function for global objects</p>

<p><b>Parameters</b></p>
<p><i>display</i> The Wayland display object.
<br/>
<i>filter</i> The global filter function.
<br/>
<i>data</i> User data to be associated with the global filter.</p>
<p>Set a filter for the <b>wl_display</b> to advertise or hide global objects to clients. The set filter will be used during <b>wl_global</b> advertisement to determine whether a global object should be advertised to a given client, and during <b>wl_global</b> binding to determine whether a given client should be allowed to bind to a global.</p>

<p>Clients that try to bind to a global that was filtered out will have an error raised.</p>

<p>Setting the filter NULL will result in all globals being advertised to all clients. The default is no filter.</p>

<p>The filter should be installed before any client connects and should always take the same decision given a client and a global. Not doing so will result in inconsistent filtering and broken <b>wl_registry</b> event sequences.</p> <h3>void wl_display_set_max_buffer_size (struct <b>wl_display</b> * display, size_t max_buffer_size)</h3>
<p>Adjust the maximum size of the client connection buffers</p>

<p><b>Parameters</b></p>
<p><i>display</i> The display context object
<br/>
<i>max_buffer_size</i> The maximum size of the connection buffers</p>
<p>Client buffers are unbounded by default. This function sets a limit to the size of the connection buffers.</p>

<p>A value of 0 for <i>max_buffer_size</i> requests the buffers to be unbounded.</p>

<p>The actual size of the connection buffers is a power of two, the requested <i>max_buffer_size</i> is therefore rounded up to the nearest power of two value.</p>

<p>Lowering the maximum size may not take effect immediately if the current content of the buffer does not fit within the new size limit.</p>

<p><b>Since</b></p>
<p>1.22.90</p> <h2>Field Documentation</h2> <h3>struct <b>wl_array</b> wl_display::additional_shm_formats</h3> <h3>struct <b>wl_list</b> wl_display::client_list</h3> <h3>struct wl_priv_signal wl_display::create_client_signal</h3> <h3>struct wl_priv_signal wl_display::destroy_signal</h3> <h3><b>wl_display_global_filter_func_t</b> wl_display::global_filter</h3> <h3>void* wl_display::global_filter_data</h3> <h3>struct <b>wl_list</b> wl_display::global_list</h3> <h3>struct <b>wl_event_loop</b>* wl_display::loop</h3> <h3>size_t wl_display::max_buffer_size</h3> <h3>uint32_t wl_display::next_global_name</h3> <h3>struct <b>wl_list</b> wl_display::protocol_loggers</h3> <h3>struct <b>wl_list</b> wl_display::registry_resource_list</h3> <h3>bool wl_display::run</h3> <h3>uint32_t wl_display::serial</h3> <h3>struct <b>wl_list</b> wl_display::socket_list</h3> <h3>struct <b>wl_event_source</b>* wl_display::term_source</h3> <h3>int wl_display::terminate_efd</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland from the source code.</p>
