---
title: "SD_BUS_MESSAGE_METHOD_RETURN(3)"
name: "sd_bus_message_method_return"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_method_return/"
description: "sd_bus_message_new, sd_bus_message_ref, sd_bus_message_unref, sd_bus_message_unrefp, SD_BUS_MESSAGE_METHOD_CALL, SD_BUS_MESSAGE_METHOD_RETURN, SD_BUS_MESSAGE_METHOD_ERROR, SD_BUS_MESSAGE_SIGNAL, sd_bus_message_get_bus – Create a new bus message object and create or destroy references to it"
---

<p>sd_bus_message_new, sd_bus_message_ref, sd_bus_message_unref, sd_bus_message_unrefp, SD_BUS_MESSAGE_METHOD_CALL, SD_BUS_MESSAGE_METHOD_RETURN, SD_BUS_MESSAGE_METHOD_ERROR, SD_BUS_MESSAGE_SIGNAL, sd_bus_message_get_bus - Create a new bus message object and create or destroy references to it</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
enum {
      SD_BUS_MESSAGE_METHOD_CALL,
      SD_BUS_MESSAGE_METHOD_RETURN,
      SD_BUS_MESSAGE_METHOD_ERROR,
      SD_BUS_MESSAGE_SIGNAL,
};
int sd_bus_message_new(sd_bus *bus, sd_bus_message **m, uint8_t type);
sd_bus_message *sd_bus_message_ref(sd_bus_message *m);
sd_bus_message *sd_bus_message_unref(sd_bus_message *m);
void sd_bus_message_unrefp(sd_bus_message **mp);
sd_bus *sd_bus_message_get_bus(sd_bus_message *m);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_message_new()</b> creates a new bus message object attached to the bus <i>bus</i> and returns it in the output parameter <i>m</i>. This object is reference-counted, and will be destroyed when all references are gone. Initially, the caller of this function owns the sole reference to the message object. Note that the message object holds a reference to the bus object, so the bus object will not be destroyed as long as the message exists.</p>
<p>Note: this is a low-level call. In most cases functions like <b>sd_bus_message_new_method_call</b>(3), <b>sd_bus_message_new_method_error</b>(3), <b>sd_bus_message_new_method_return</b>(3), and <b>sd_bus_message_new_signal</b>(3) that create a message of a certain type and initialize various fields are easier to use.</p>
<p>The <i>type</i> parameter specifies the type of the message. It must be one of <b>SD_BUS_MESSAGE_METHOD_CALL</b> — a method call, <b>SD_BUS_MESSAGE_METHOD_RETURN</b> — a method call reply, <b>SD_BUS_MESSAGE_METHOD_ERROR</b> — an error reply to a method call, <b>SD_BUS_MESSAGE_SIGNAL</b> — a broadcast message with no reply.</p>
<p>The flag to allow interactive authorization is initialized based on the current value set in the bus object, see <b>sd_bus_set_allow_interactive_authorization</b>(3). This may be changed using <b>sd_bus_message_set_allow_interactive_authorization</b>(3).</p>
<p><b>sd_bus_message_ref()</b> increases the internal reference counter of <i>m</i> by one.</p>
<p><b>sd_bus_message_unref()</b> decreases the internal reference counter of <i>m</i> by one. Once the reference count has dropped to zero, message object is destroyed and cannot be used anymore, so further calls to <b>sd_bus_message_ref()</b> or <b>sd_bus_message_unref()</b> are illegal.</p>
<p><b>sd_bus_message_unrefp()</b> is similar to <b>sd_bus_message_unref()</b> but takes a pointer to a pointer to an <b>sd_bus_message</b> object. This call is useful in conjunction with GCC's and LLVM's <b>Clean-up Variable Attribute</b>[1]. See <b>sd_bus_new</b>(3) for an example how to use the cleanup attribute.</p>
<p><b>sd_bus_message_ref()</b> and <b>sd_bus_message_unref()</b> execute no operation if the passed in bus message object address is <b>NULL</b>. <b>sd_bus_message_unrefp()</b> will first dereference its argument, which must not be <b>NULL</b>, and will execute no operation if <i>that</i> is <b>NULL</b>.</p>
<p><b>sd_bus_message_get_bus()</b> returns the bus object that message <i>m</i> is attached to.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_bus_message_new()</b> returns 0 or a positive integer. On failure, it returns a negative errno-style error code.</p>
<p><b>sd_bus_message_ref()</b> always returns the argument.</p>
<p><b>sd_bus_message_unref()</b> always returns <b>NULL</b>.</p>
<p><b>sd_bus_message_get_bus()</b> always returns the bus object.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>Specified <i>type</i> is invalid.</p>
<p><b>-ENOTCONN</b></p>
<p>The bus parameter <i>bus</i> is <b>NULL</b> or the bus is not connected.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_message_new()</b>, <b>sd_bus_message_ref()</b>, <b>sd_bus_message_unref()</b>, <b>sd_bus_message_unrefp()</b>, and <b>sd_bus_message_get_bus()</b> were added in version 240.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_new</b>(3), <b>sd_bus_message_new_method_call</b>(3), <b>sd_bus_message_new_method_error</b>(3), <b>sd_bus_message_new_method_return</b>(3), <b>sd_bus_message_new_signal</b>(3)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Clean-up Variable Attribute</dd>
</dl>
<p>https://gcc.gnu.org/onlinedocs/gcc/Common-Variable-Attributes.html</p>
