---
title: "sd_bus_message_new_method_errnof(3)"
name: "sd_bus_message_new_method_errnof"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_new_method_errnof/"
description: "sd_bus_message_new_method_error, sd_bus_message_new_method_errorf, sd_bus_message_new_method_errno, sd_bus_message_new_method_errnof – Create an error reply for a method call"
---

<p>sd_bus_message_new_method_error, sd_bus_message_new_method_errorf, sd_bus_message_new_method_errno, sd_bus_message_new_method_errnof – Create an error reply for a method call</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_new_method_error(sd_bus_message *call, sd_bus_message **m, const sd_bus_error *e);
int sd_bus_message_new_method_errorf(sd_bus_message *call, sd_bus_message **m, const char *name, const char *format, ...);
int sd_bus_message_new_method_errno(sd_bus_message *call, sd_bus_message **m, int error, const sd_bus_error *p);
int sd_bus_message_new_method_errnof(sd_bus_message *call, sd_bus_message **m, int error, const char *format, ...);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sd_bus_message_new_method_error()</b> function creates a new bus message object that is an error reply to the <i>call</i> message, and returns it in the <i>m</i> output parameter. The error information from error <i>e</i> is appended: the <i>name</i> field of <i>e</i> is used as the error identifier in the reply header (for example an error name such as &quot;org.freedesktop.DBus.Error.NotSupported&quot; or the equivalent symbolic <b>SD_BUS_ERROR_NOT_SUPPORTED</b>), and the <i>message</i> field is set as the human-readable error message string if present. The error <i>e</i> must have the <i>name</i> field set, see <b>sd_bus_error_is_set</b>(3).</p>
<p>The <b>sd_bus_message_new_method_errorf()</b> function creates an error reply similarly to <b>sd_bus_message_new_method_error()</b>, but instead of a ready error structure, it takes an error identifier string <i>name</i>, plus a <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) format string <i>format</i> and corresponding arguments. An error reply is sent with the error identifier <i>name</i> and the formatted string as the message. <i>name</i> and <i>format</i> must not be <b>NULL</b>.</p>
<p>The <b>sd_bus_message_new_method_errno()</b> function creates an error reply similarly to <b>sd_bus_message_new_method_error()</b>, but in addition to the error structure <i>p</i>, it takes an <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3) error value in parameter <i>error</i>. If the error <i>p</i> is set (see <b>sd_bus_error_is_set</b>(3)), it is used in the reply. Otherwise, <i>error</i> is translated to an error identifier and used to create a new error structure using <b>sd_bus_error_set_errno</b>(3) and that is used in the reply. (If <i>error</i> is zero, no error is actually set, and an error reply with no information is created.)</p>
<p>The <b>sd_bus_message_new_method_errnof()</b> function creates an error reply similarly to <b>sd_bus_message_new_method_error()</b>. It takes an <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3) error value in parameter <i>error</i>, plus a <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) format string <i>format</i> and corresponding arguments. &quot;%m&quot; may be used in the format string to refer to the error string corresponding to the specified errno code. The error message is initialized using the error identifier generated from <b>error</b> and the formatted string. (If <i>error</i> is zero, no error is actually set, and an error reply with no information is created.)</p> <h2>RETURN VALUE</h2>
<p>These functions return 0 if the error reply was successfully created, and a negative errno-style error code otherwise.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The call message <i>call</i> or the output parameter <i>m</i> are <b>NULL</b>.</p><p>Message <i>call</i> is not a method call message.</p>
<p>The error <i>e</i> parameter to <b>sd_bus_message_new_method_error()</b> is not set, see <b>sd_bus_error_is_set</b>(3).</p> <p><b>-EPERM</b></p>
<p>Message <i>call</i> has been sealed.</p>
<p><b>-ENOTCONN</b></p>
<p>The bus to which message <i>call</i> is attached is not connected.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3)</p>
