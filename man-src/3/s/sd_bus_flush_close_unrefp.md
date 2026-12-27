---
title: "sd_bus_flush_close_unrefp(3)"
name: "sd_bus_flush_close_unrefp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_flush_close_unrefp/"
description: "sd_bus_new, sd_bus_ref, sd_bus_unref, sd_bus_unrefp, sd_bus_close_unref, sd_bus_close_unrefp, sd_bus_flush_close_unref, sd_bus_flush_close_unrefp – Create a new bus object and create or destroy references to it"
---

<p>sd_bus_new, sd_bus_ref, sd_bus_unref, sd_bus_unrefp, sd_bus_close_unref, sd_bus_close_unrefp, sd_bus_flush_close_unref, sd_bus_flush_close_unrefp – Create a new bus object and create or destroy references to it</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_new(sd_bus **bus);
sd_bus *sd_bus_ref(sd_bus *bus);
sd_bus *sd_bus_unref(sd_bus *bus);
sd_bus *sd_bus_close_unref(sd_bus *bus);
sd_bus *sd_bus_flush_close_unref(sd_bus *bus);
void sd_bus_unrefp(sd_bus **busp);
void sd_bus_close_unrefp(sd_bus **busp);
void sd_bus_flush_close_unrefp(sd_bus **busp);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_new()</b> creates a new bus object. This object is reference-counted, and will be destroyed when all references are gone. Initially, the caller of this function owns the sole reference and the bus object will not be connected to any bus. To connect it to a bus, make sure to set an address with <b>sd_bus_set_address</b>(3) or a related call, and then start the connection with <b>sd_bus_start</b>(3).</p>
<p>In most cases, it is better to use <b>sd_bus_default_user</b>(3), <b>sd_bus_default_system</b>(3) or related calls instead of the more low-level <b>sd_bus_new()</b> and <b>sd_bus_start()</b>. The higher-level functions not only allocate a bus object but also start the connection to a well-known bus in a single function call.</p>
<p><b>sd_bus_ref()</b> increases the reference counter of <i>bus</i> by one.</p>
<p><b>sd_bus_unref()</b> decreases the reference counter of <i>bus</i> by one. Once the reference count has dropped to zero, <i>bus</i> is destroyed and cannot be used anymore, so further calls to <b>sd_bus_ref()</b> or <b>sd_bus_unref()</b> are illegal.</p>
<p><b>sd_bus_unrefp()</b> is similar to <b>sd_bus_unref()</b> but takes a pointer to a pointer to an <b>sd_bus</b> object. This call is useful in conjunction with GCC's and LLVM's <b>Clean-up Variable Attribute</b>[1]. Note that this function is defined as an inline function. Use a declaration like the following, in order to allocate a bus object that is freed automatically as the code block is left:</p>
 <pre>{
  __attribute__((cleanup(sd_bus_unrefp))) sd_bus *bus = NULL;
  int r;
  ...
  r = sd_bus_default(&amp;bus);
  if (r &lt; 0) {
    errno = -r;
    fprintf(stderr, &quot;Failed to allocate bus: %m\n&quot;);
  }
  ...
}</pre> <p><b>sd_bus_ref()</b> and <b>sd_bus_unref()</b> execute no operation if the argument is <b>NULL</b>. <b>sd_bus_unrefp()</b> will first dereference its argument, which must not be <b>NULL</b>, and will execute no operation if <i>that</i> is <b>NULL</b>.</p>
<p><b>sd_bus_close_unref()</b> is similar to <b>sd_bus_unref()</b>, but first executes <b>sd_bus_close</b>(3), ensuring that the connection is terminated before the reference to the connection is dropped and possibly the object freed.</p>
<p><b>sd_bus_flush_close_unref()</b> is similar to <b>sd_bus_unref()</b>, but first executes <b>sd_bus_flush</b>(3) as well as <b>sd_bus_close</b>(3), ensuring that any pending messages are synchronously flushed out before the reference to the connection is dropped and possibly the object freed. This call is particularly useful immediately before exiting from a program as it ensures that any pending outgoing messages are written out, and unprocessed but queued incoming messages released before the connection is terminated and released.</p>
<p><b>sd_bus_close_unrefp()</b> is similar to <b>sd_bus_close_unref()</b>, but may be used in GCC's and LLVM's Clean-up Variable Attribute, see above. Similarly, <b>sd_bus_flush_close_unrefp()</b> is similar to <b>sd_bus_flush_close_unref()</b>.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_bus_new()</b> returns 0 or a positive integer. On failure, it returns a negative errno-style error code.</p>
<p><b>sd_bus_ref()</b> always returns the argument.</p>
<p><b>sd_bus_unref()</b> and <b>sd_bus_flush_close_unref()</b> always return <b>NULL</b>.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_new()</b>, <b>sd_bus_ref()</b>, and <b>sd_bus_unref()</b> were added in version 209.</p>
<p><b>sd_bus_unrefp()</b> was added in version 229.</p>
<p><b>sd_bus_flush_close_unref()</b> and <b>sd_bus_flush_close_unrefp()</b> were added in version 240.</p>
<p><b>sd_bus_close_unref()</b> and <b>sd_bus_close_unrefp()</b> were added in version 241.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_default_user</b>(3), <b>sd_bus_default_system</b>(3), <b>sd_bus_open_user</b>(3), <b>sd_bus_open_system</b>(3), <b>sd_bus_close</b>(3)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Clean-up Variable Attribute</dd>
</dl>
<p>https://gcc.gnu.org/onlinedocs/gcc/Common-Variable-Attributes.html</p>
