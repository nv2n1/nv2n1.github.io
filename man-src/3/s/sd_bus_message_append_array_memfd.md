---
title: "sd_bus_message_append_array_memfd(3)"
name: "sd_bus_message_append_array_memfd"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_append_array_memfd/"
description: "sd_bus_message_append_array, sd_bus_message_append_array_memfd, sd_bus_message_append_array_iovec, sd_bus_message_append_array_space – Append an array of fields to a D-Bus message"
---

<p>sd_bus_message_append_array, sd_bus_message_append_array_memfd, sd_bus_message_append_array_iovec, sd_bus_message_append_array_space – Append an array of fields to a D-Bus message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_append_array(sd_bus_message *m, char type, const void *ptr, size_t size);
int sd_bus_message_append_array_memfd(sd_bus_message *m, char type, int memfd, uint64_t offset, uint64_t size);
int sd_bus_message_append_array_iovec(sd_bus_message *m, char type, const struct iovec *iov, unsigned n);
int sd_bus_message_append_array_space(sd_bus_message *m, char type, size_t size, void **ptr);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sd_bus_message_append_array()</b> function appends an array to a D-Bus message <i>m</i>. A container will be opened, the array contents appended, and the container closed. The parameter <i>type</i> determines how the pointer <i>p</i> is interpreted. <i>type</i> must be one of the &quot;trivial&quot; types &quot;y&quot;, &quot;n&quot;, &quot;q&quot;, &quot;i&quot;, &quot;u&quot;, &quot;x&quot;, &quot;t&quot;, &quot;d&quot; (but not &quot;b&quot;), as defined by the <b>Basic D-Bus Types</b>[1] section of the D-Bus specification, and listed in <b>sd_bus_message_append_basic</b>(3). Pointer <i>p</i> must point to an array of size <i>size</i> bytes containing items of the respective type. Size <i>size</i> must be a multiple of the size of the type <i>type</i>. As a special case, <i>p</i> may be <b>NULL</b>, if <i>size</i> is 0. The memory pointed to by <i>p</i> is copied into the memory area containing the message and stays in possession of the caller. The caller may hence freely change the data after this call without affecting the message the array was appended to.</p>
<p>The <b>sd_bus_message_append_array_memfd()</b> function appends an array of a trivial type to message <i>m</i>, similar to <b>sd_bus_message_append_array()</b>. The contents of the memory file descriptor <i>memfd</i> starting at the specified offset and of the specified size is used as the contents of the array. The offset and size must be a multiple of the size of the type <i>type</i>. However, as a special exception, if the offset is specified as zero and the size specified as UINT64_MAX the full memory file descriptor contents is used. The memory file descriptor is sealed by this call if it has not been sealed yet, and cannot be modified after this call. See <b><a href="/docs/linux/man/2-memfd_create/">memfd_create</a></b>(2) for details about memory file descriptors. Appending arrays with memory file descriptors enables efficient zero-copy data transfer, as the memory file descriptor may be passed as-is to the destination, without copying the memory in it to the destination process. Not all protocol transports support passing memory file descriptors between participants, in which case this call will automatically fall back to copying. Also, as memory file descriptor passing is inefficient for smaller amounts of data, copying might still be enforced even where memory file descriptor passing is supported.</p>
<p>The <b>sd_bus_message_append_array_iovec()</b> function appends an array of a trivial type to the message <i>m</i>, similar to <b>sd_bus_message_append_array()</b>. Contents of the I/O vector array <i>iov</i> are used as the contents of the array. The total size of <i>iov</i> payload (the sum of <i>iov_len</i> fields) must be a multiple of the size of the type <i>type</i>. The <i>iov</i> argument must point to <i>n</i> I/O vector structures. Each structure may have the iov_base field set, in which case the memory pointed to will be copied into the message, or unset (set to zero), in which case a block of zeros of length iov_len bytes will be inserted. The memory pointed at by <i>iov</i> may be changed after this call.</p>
<p>The <b>sd_bus_message_append_array_space()</b> function appends space for an array of a trivial type to message <i>m</i>. It behaves the same as <b>sd_bus_message_append_array()</b>, but instead of copying items to the message, it returns a pointer to the destination area to the caller in pointer <i>p</i>. The caller should subsequently write the array contents to this memory. Modifications to the memory pointed to should only occur until the next operation on the bus message is invoked. Most importantly, the memory should not be altered anymore when another field has been added to the message or the message has been sealed.</p> <h2>RETURN VALUE</h2>
<p>On success, these calls return 0 or a positive integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>Specified parameter is invalid.</p>
<p><b>-EPERM</b></p>
<p>Message has been sealed.</p>
<p><b>-ESTALE</b></p>
<p>Message is in invalid state.</p>
<p><b>-ENXIO</b></p>
<p>Message cannot be appended to.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_message_append</b>(3), <b>sd_bus_message_append_basic</b>(3), <b><a href="/docs/linux/man/2-memfd_create/">memfd_create</a></b>(2), <b>The D-Bus specification</b>[2]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Basic D-Bus Types</dd>
</dl>
<p>https://dbus.freedesktop.org/doc/dbus-specification.html#basic-types</p>
<dl> 
<dt> 2.</dt> 
<dd>The D-Bus specification</dd>
</dl>
<p>https://dbus.freedesktop.org/doc/dbus-specification.html</p>
