---
title: "sd_bus_message_read_array(3)"
name: "sd_bus_message_read_array"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_read_array/"
description: "sd_bus_message_read_array – Access an array of elements in a message"
---

<p>sd_bus_message_read_array – Access an array of elements in a message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_read_array(sd_bus_message *m, char type, const void **ptr, size_t *size);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_message_read_array()</b> provides access to an array elements in the bus message <i>m</i>. The &quot;read pointer&quot; in the message must be right before an array of type <i>type</i>. As a special case, <i>type</i> may be <b>NUL</b>, in which case any trivial type is acceptable. A pointer to the array data is returned in the parameter <i>ptr</i> and the size of array data (in bytes) is returned in the parameter <i>size</i>. If the returned <i>size</i> parameter is 0, a valid non-null pointer will be returned as <i>ptr</i>, but it may not be dereferenced. The data is aligned as appropriate for the data type. The data is part of the message — it may not be modified and is valid only as long as the message is referenced. After this function returns, the &quot;read pointer&quot; points at the next element after the array.</p>
<p>Note that this function only supports arrays of trivial types, i.e. arrays of booleans, the various integer types, as well as floating point numbers. In particular it may not be used for arrays of strings, structures or similar.</p> <h2>RETURN VALUE</h2>
<p>On success and when an array was read, <b>sd_bus_message_read_array()</b> returns an integer greater than zero. If invoked while inside a container element (such as an array, e.g. when operating on an array of arrays) and the final element of the outer container has been read already and the read pointer is thus behind the last element of the outer container this call returns 0 (and the returned pointer will be <b>NULL</b> and the size will be 0). On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>Specified type is invalid or not a trivial type (see above), or the message parameter or one of the output parameters are <b>NULL</b>.</p>
<p><b>-EOPNOTSUPP</b></p>
<p>The byte order in the message is different than native byte order.</p>
<p><b>-EPERM</b></p>
<p>The message is not sealed.</p>
<p><b>-EBADMSG</b></p>
<p>The message cannot be parsed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_message_read_array()</b> was added in version 240.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_message_read</b>(3), <b>sd_bus_message_read_strv</b>(3)</p>
