---
title: "wayland_display_t(3)"
name: "wayland_display_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_display_t/"
description: "wayland::display_t – Represents a connection to the compositor and acts as a proxy to the display singleton object."
---

<p>wayland::display_t – Represents a connection to the compositor and acts as a proxy to the display singleton object.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>display_t (int fd) Connect to Wayland display on an already open fd. display_t (const std::string &amp;name={}) Connect to a Wayland display. display_t (wl_display *display) Use an existing connection to a Wayland display to construct a waylandpp display_t. ~display_t () noexcept=default Close a connection to a Wayland display. event_queue_t create_queue () const Create a new event queue for this display. int get_fd () const Get a display context's file descriptor. int roundtrip () const Block until all pending request are processed by the server. int roundtrip_queue (const event_queue_t &amp;queue) const Block until all pending request are processed by the server. read_intent obtain_read_intent () const Announce calling thread's intention to read events from the Wayland display file descriptor. read_intent obtain_queue_read_intent (const event_queue_t &amp;queue) const Announce calling thread's intention to read events from the Wayland display file descriptor. int dispatch_queue (const event_queue_t &amp;queue) const Dispatch events in an event queue. int dispatch_queue_pending (const event_queue_t &amp;queue) const Dispatch pending events in an event queue. int dispatch () const Process incoming events. int dispatch_pending () const Dispatch main queue events without reading from the display fd. int get_error () const Retrieve the last error that occurred on a display. std::tuple&lt; int, bool &gt; flush () const Send all buffered requests on the display to the server. callback_t sync () asynchronous roundtrip registry_t get_registry () get global registry object display_t proxy_create_wrapper () create proxy wrapper for this display uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h2>Detailed Description</h2>
<p>Represents a connection to the compositor and acts as a proxy to the display singleton object.</p>
<p>A <b>display_t</b> object represents a client connection to a Wayland compositor. It is created with display_t::display_t(). A connection is terminated using <b>display_t::~display_t()</b>.</p>

<p>A <b>display_t</b> is also used as the proxy for the display singleton object on the compositor side. A <b>display_t</b> object handles all the data sent from and to the compositor. When a <b>proxy_t</b> marshals a request, it will write its wire representation to the display's write buffer. The data is sent to the compositor when the client calls <b>display_t::flush()</b>.</p>

<p>Incoming data is handled in two steps: queueing and dispatching. In the queue step, the data coming from the display fd is interpreted and added to a queue. On the dispatch step, the handler for the incoming event set by the client on the corresponding <b>proxy_t</b> is called.</p>

<p>A display has at least one event queue, called the main queue. Clients can create additional event queues with <b>display_t::create_queue()</b> and assign <b>proxy_t</b>'s to it. Events occurring in a particular proxy are always queued in its assigned queue. A client can ensure that a certain assumption, such as holding a lock or running from a given thread, is true when a proxy event handler is called by assigning that proxy to an event queue and making sure that this queue is only dispatched when the assumption holds.</p>

<p>The main queue is dispatched by calling <b>display_t::dispatch()</b>. This will dispatch any events queued on the main queue and attempt to read from the display fd if its empty. Events read are then queued on the appropriate queues according to the proxy assignment. Calling that function makes the calling thread the main thread.</p>

<p>A user created queue is dispatched with <b>display_t::dispatch_queue()</b>. If there are no events to dispatch this function will block. If this is called by the main thread, this will attempt to read data from the display fd and queue any events on the appropriate queues. If calling from any other thread, the function will block until the main thread queues an event on the queue being dispatched.</p>

<p>A real world example of event queue usage is Mesa's implementation of eglSwapBuffers() for the Wayland platform. This function might need to block until a frame callback is received, but dispatching the main queue could cause an event handler on the client to start drawing again. This problem is solved using another event queue, so that only the events handled by the EGL code are dispatched during the block.</p>

<p>This creates a problem where the main thread dispatches a non-main queue, reading all the data from the display fd. If the application would call <a href="/docs/linux/man/2-poll/">poll</a>(2) after that it would block, even though there might be events queued on the main queue. Those events should be dispatched with <b>display_t::dispatch_pending()</b> before flushing and blocking.</p>
<p><b>Examples</b> <br/> <b>dump.cpp</b>, <b>egl.cpp</b>, <b>foreign_display.cpp</b>, and <b>proxy_wrapper.cpp</b>.</p>
<p>Definition at line <b>479</b> of file <b>wayland-client.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
<p>Underlying wl_proxy type and properties of a <b>proxy_t</b> that affect construction, destruction, and event handling</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>standard </i></b></dt> 
<dd>C pointer is a standard type compatible with wl_proxy*. Events are dispatched and it is destructed when the <b>proxy_t</b> is destructed. User data is set.</dd> 
<dt><b><i>display </i></b></dt> 
<dd>C pointer is a wl_display*. No events are dispatched, wl_display_disconnect is called when the <b>proxy_t</b> is destructed. User data is set.</dd> 
<dt><b><i>foreign </i></b></dt> 
<dd>C pointer is a standard type compatible with wl_proxy*, but another library owns it and it should not be touched in a way that could affect the operation of the other library. No events are dispatched, wl_proxy_destroy is not called when the <b>proxy_t</b> is destructed, user data is not touched. Consequently, there is no reference counting for the <b>proxy_t</b>. Lifetime of such wrappers should preferably be short to minimize the chance that the owning library decides to destroy the wl_proxy.</dd> 
<dt><b><i>proxy_wrapper </i></b></dt> 
<dd>C pointer is a wl_proxy* that was constructed with wl_proxy_create_wrapper. No events are dispatched, wl_proxy_wrapper_destroy is called when the <b>proxy_t</b> is destroyed. Reference counting is active. A reference to the <b>proxy_t</b> creating this proxy wrapper is held to extend its lifetime until after the proxy wrapper is destroyed.</dd>
</dl>
<p>Definition at line <b>117</b> of file <b>wayland-client.hpp</b>.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>wayland::display_t::display_t (int fd)</h3>
<p>Connect to Wayland display on an already open fd.</p>
<p><b>Parameters</b></p>
<p><i>fd</i> The fd to use for the connection</p>
<p>The <b>display_t</b> takes ownership of the fd and will close it when the display is destroyed. The fd will also be closed in case of failure.</p> <h3>wayland::display_t::display_t (const std::string &amp; name = {})</h3>
<p>Connect to a Wayland display.</p>
<p><b>Parameters</b></p>
<p><i>name</i> Optional name of the Wayland display to connect to</p>
<p>Connect to the Wayland display named name. If name is empty, its value will be replaced with the WAYLAND_DISPLAY environment variable if it is set, otherwise display &quot;wayland-0&quot; will be used.</p> <h3>wayland::display_t::display_t (wl_display * display) [explicit]</h3>
<p>Use an existing connection to a Wayland display to construct a waylandpp <b>display_t</b>.</p>
<p><b>Parameters</b></p>
<p><i>display</i> C wl_display pointer to use; must not be nullptr</p>
<p>A wl_display* that was already established using the C wayland-client API is wrapped in an waylandpp <b>display_t</b> instance so it can be used easily from C++. Ownership of the display is not taken, so this may be used for wrapping a wl_display connection established by another library.</p>

<p>On destruction of the <b>display_t</b>, wl_display_disconnect is not called and no resources are freed. It is the responsibility of the caller to make sure that the wl_display and the <b>display_t</b> are not used simultaneously in incompatible ways. It is especially problematic if the wl_display is destroyed while the <b>display_t</b> wrapper is still being used.</p>

<p>Whether the wl_display or the <b>display_t</b> is destructed first ultimately does not matter, but any waylandpp <b>proxy_t</b> instances must be destructed or have their owned objects released before the wl_display is destroyed. Otherwise, the <b>proxy_t</b> destructor will try to free the underlying wl_proxy that was already destroyed together with the wl_display.</p> <h3>wayland::display_t::~display_t () [default], [noexcept]</h3>
<p>Close a connection to a Wayland display. Close the connection to display and free all resources associated with it. This does not apply to <b>display_t</b> instances that are wrappers for a pre-established C wl_display.</p> <h2>Member Function Documentation</h2> <h3>wl_proxy * wayland::proxy_t::c_ptr () const [inherited]</h3>
<p>Get a pointer to the underlying C struct.</p>
<p><b>Returns</b></p>
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3><b>event_queue_t</b> wayland::display_t::create_queue () const</h3>
<p>Create a new event queue for this display.</p>
<p><b>Returns</b></p>
<p>A new event queue associated with this display or NULL on failure.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h3>int wayland::display_t::dispatch () const</h3>
<p>Process incoming events.</p>
<p><b>Returns</b></p>
<p>The number of dispatched events</p>
<p><b>Exceptions</b></p>
<p><i>std::system_error</i> on failure</p>
<p>Dispatch the display's main event queue.</p>

<p>If the main event queue is empty, this function blocks until there are events to be read from the display fd. Events are read and queued on the appropriate event queues. Finally, events on the main event queue are dispatched.</p>

<p>Note: It is not possible to check if there are events on the main queue or not. For dispatching main queue events without blocking, see <b>display_t::dispatch_pending()</b>. Calling this will release the display file descriptor if this thread acquired it using display_t::acquire_fd().</p>

<p>See also: <b>display_t::dispatch_pending()</b>, <b>display_t::dispatch_queue()</b></p> <h3>int wayland::display_t::dispatch_pending () const</h3>
<p>Dispatch main queue events without reading from the display fd.</p>
<p><b>Returns</b></p>
<p>The number of dispatched events</p>
<p><b>Exceptions</b></p>
<p><i>std::system_error</i> on failure</p>
<p>This function dispatches events on the main event queue. It does not attempt to read the display fd and simply returns zero if the main queue is empty, i.e., it doesn't block.</p>

<p>This is necessary when a client's main loop wakes up on some fd other than the display fd (network socket, timer fd, etc) and calls wl_display_dispatch_queue() from that callback. This may queue up events in the main queue while reading all data from the display fd. When the main thread returns to the main loop to block, the display fd no longer has data, causing a call to <a href="/docs/linux/man/2-poll/">poll</a>(2) (or similar functions) to block indefinitely, even though there are events ready to dispatch.</p>

<p>To proper integrate the wayland display fd into a main loop, the client should always call <b>display_t::dispatch_pending()</b> and then <b>display_t::flush()</b> prior to going back to sleep. At that point, the fd typically doesn't have data so attempting I/O could block, but events queued up on the main queue should be dispatched.</p>

<p>A real-world example is a main loop that wakes up on a timerfd (or a sound card fd becoming writable, for example in a video player), which then triggers GL rendering and eventually eglSwapBuffers(). eglSwapBuffers() may call <b>display_t::dispatch_queue()</b> if it didn't receive the frame event for the previous frame, and as such queue events in the main queue. Note: Calling this makes the current thread the main one.</p>

<p>See also: <b>display_t::dispatch()</b>, <b>display_t::dispatch_queue()</b>, <b>display_t::flush()</b></p> <h3>int wayland::display_t::dispatch_queue (const <b>event_queue_t</b> &amp; queue) const</h3>
<p>Dispatch events in an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue to dispatch</p>
<p><b>Returns</b></p>
<p>The number of dispatched events</p>
<p><b>Exceptions</b></p>
<p><i>std::system_error</i> on failure</p>
<p>Dispatch all incoming events for objects assigned to the given event queue. On failure -1 is returned and errno set appropriately.</p>

<p>This function blocks if there are no events to dispatch. If calling from the main thread, it will block reading data from the display fd. For other threads this will block until the main thread queues events on the queue passed as argument.</p> <h3>int wayland::display_t::dispatch_queue_pending (const <b>event_queue_t</b> &amp; queue) const</h3>
<p>Dispatch pending events in an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue to dispatch</p>
<p><b>Returns</b></p>
<p>The number of dispatched events</p>
<p><b>Exceptions</b></p>
<p><i>std::system_error</i> on failure</p>
<p>Dispatch all incoming events for objects assigned to the given event queue. On failure -1 is returned and errno set appropriately. If there are no events queued, this function returns immediately.</p> <h3>std::tuple&lt; int, bool &gt; wayland::display_t::flush () const</h3>
<p>Send all buffered requests on the display to the server.</p>
<p><b>Returns</b></p>
<p>Tuple of the number of bytes sent and whether all data was sent.</p>
<p><b>Exceptions</b></p>
<p><i>std::system_error</i> on failure</p>
<p>Send all buffered data on the client side to the server. Clients should call this function before blocking. On success, the number of bytes sent to the server is returned.</p>

<p><b>display_t::flush()</b> never blocks. It will write as much data as possible, but if all data could not be written, the second element in the returned tuple will be set to false. In that case, use poll on the display file descriptor to wait for it to become writable again.</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
<p>Get the interface name (class) of a proxy object.</p>
<p><b>Returns</b></p>
<p>The interface name of the object associated with the proxy</p> <h3>int wayland::display_t::get_error () const</h3>
<p>Retrieve the last error that occurred on a display.</p>
<p><b>Returns</b></p>
<p>The last error that occurred on display or 0 if no error occurred</p>
<p>Return the last error that occurred on the display. This may be an error sent by the server or caused by the local client.</p>

<p>Note: Errors are fatal. If this function returns non-zero the display can no longer be used.</p> <h3>int wayland::display_t::get_fd () const</h3>
<p>Get a display context's file descriptor.</p>
<p><b>Returns</b></p>
<p>Display object file descriptor</p>
<p>Return the file descriptor associated with a display so it can be integrated into the client's main loop.</p> <h3>uint32_t wayland::proxy_t::get_id () const [inherited]</h3>
<p>Get the id of a proxy object.</p>
<p><b>Returns</b></p>
<p>The id the object associated with the proxy</p> <h3>registry_t wayland::display_t::get_registry ()</h3>
<p>get global registry object This request creates a registry object that allows the client to list and bind the global objects available from the compositor.</p>
<p><b>Examples</b> <br/> <b>dump.cpp</b>, and <b>proxy_wrapper.cpp</b>.</p> <h3>uint32_t wayland::proxy_t::get_version () const [inherited]</h3>
<p>Get the protocol object version of a proxy object. Gets the protocol object version of a proxy object, or 0 if the proxy was created with unversioned API.</p>

<p>A returned value of 0 means that no version information is available, so the caller must make safe assumptions about the object's real version.</p>

<p><b>display_t</b> will always return version 0.</p>

<p><b>Returns</b></p>
<p>The protocol object version of the proxy or 0</p> <h3><b>wrapper_type</b> wayland::proxy_t::get_wrapper_type () const [inline], [inherited]</h3>
<p>Get the type of a proxy object.</p>
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3><b>read_intent</b> wayland::display_t::obtain_queue_read_intent (const <b>event_queue_t</b> &amp; queue) const</h3>
<p>Announce calling thread's intention to read events from the Wayland display file descriptor.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> event queue for which the read event will be valid</p>
<p><b>Returns</b></p>
<p>New <b>read_intent</b> for this display and the specified event queue</p>
<p><b>Exceptions</b></p>
<p><i>std::system_error</i> on failure</p>
<p>See <b>obtain_read_intent</b> for details.</p> <h3><b>read_intent</b> wayland::display_t::obtain_read_intent () const</h3>
<p>Announce calling thread's intention to read events from the Wayland display file descriptor. This ensures that until the thread is ready to read and calls <b>read_intent::read</b>, no other thread will read from the file descriptor. During preparation, all undispatched events in the event queue are dispatched until the queue is empty.</p>

<p>Use this function before polling on the display fd or to integrate the fd into a toolkit event loop in a race-free way.</p>

<p>Typical usage is:</p>

<pre>auto read_intent = display.obtain_read_intent();
display.flush();
poll(fds, nfds, -1); // Custom poll() handling is possible here
if(fd.revents &amp; POLLIN)
  read_intent.read();
display.dispatch_pending();</pre>
<p>The <b>read_intent</b> ensures that if the above code e.g. throws an exception before actually reading from the file descriptor or times out in poll(), the read intent is always cancelled so other threads can proceed.</p>

<p>In one thread, do not hold more than one read intent for the same display at the same time, irrespective of the event queue.</p>

<p><b>Returns</b></p>
<p>New <b>read_intent</b> for this display and the default event queue</p>
<p><b>Exceptions</b></p>
<p><i>std::system_error</i> on failure</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>display_t wayland::display_t::proxy_create_wrapper ()</h3>
<p>create proxy wrapper for this display</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void wayland::proxy_t::proxy_release () [inherited]</h3>
<p>Release the wrapped object (if any), making this an empty wrapper. Note that <b>display_t</b> instances cannot be released this way. Attempts to do so are ignored.</p>
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>int wayland::display_t::roundtrip () const</h3>
<p>Block until all pending request are processed by the server.</p>
<p><b>Returns</b></p>
<p>The number of dispatched events</p>
<p><b>Exceptions</b></p>
<p><i>std::system_error</i> on failure</p>
<p>Blocks until the server process all currently issued requests and sends out pending events on all event queues.</p> <h3>int wayland::display_t::roundtrip_queue (const <b>event_queue_t</b> &amp; queue) const</h3>
<p>Block until all pending request are processed by the server.</p>
<p><b>Returns</b></p>
<p>The number of dispatched events</p>
<p><b>Exceptions</b></p>
<p><i>std::system_error</i> on failure</p>
<p>Blocks until the server processes all currently issued requests and sends out pending events on the event queue.</p>

<p>Note: This function uses <b>dispatch_queue()</b> internally. If you are using read_events() from more threads, don't use this function (or make sure that calling <b>roundtrip_queue()</b> doesn't interfere with calling prepare_read() and read_events())</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h3><b>callback_t</b> wayland::display_t::sync ()</h3>
<p>asynchronous roundtrip The sync request asks the server to emit the 'done' event on the returned <b>callback_t</b> object. Since requests are handled in-order and events are delivered in-order, this can be used as a barrier to ensure all previous requests and the resulting events have been handled.</p>

<p>The object returned by this request will be destroyed by the compositor after the callback is fired and as such the client must not attempt to use it after that point.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
