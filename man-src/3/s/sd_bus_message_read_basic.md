---
title: "sd_bus_message_read_basic(3)"
name: "sd_bus_message_read_basic"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_read_basic/"
description: "sd_bus_message_read_basic – Read a basic type from a message"
---

<p>sd_bus_message_read_basic – Read a basic type from a message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_read_basic(sd_bus_message *m, char type, void *p);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_message_read_basic()</b> reads a basic type from a message and advances the read position in the message. The set of basic types and their ascii codes passed in <i>type</i> are described in the <b>D-Bus Specification</b>[1].</p>
<p>If <i>p</i> is not <b>NULL</b>, it should contain a pointer to an appropriate object. For example, if <i>type</i> is <b>'y'</b>, the object passed in <i>p</i> should have type <b>uint8_t *</b>. If <i>type</i> is <b>'s'</b>, the object passed in <i>p</i> should have type <b>const char **</b>. Note that, if the basic type is a pointer (e.g., <b>const char *</b> in the case of a string), the pointer is only borrowed and the contents must be copied if they are to be used after the end of the message's lifetime. Similarly, during the lifetime of such a pointer, the message must not be modified. If <i>type</i> is <b>'h'</b> (UNIX file descriptor), the descriptor is not duplicated by this call and the returned descriptor remains in possession of the message object, and needs to be duplicated by the caller in order to keep an open reference to it after the message object is freed (for example by calling &quot;fcntl(fd, FD_DUPFD_CLOEXEC, 3)&quot;). See the table below for a complete list of allowed types.</p>
<p><b>Table 1. Item type specifiers</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Specifier</b></td> <td><b>Constant</b></td> <td><b>Description</b></td> <td><b>Expected C Type</b></td> </tr> <tr> <td>&quot;y&quot;</td> <td><b>SD_BUS_TYPE_BYTE</b></td> <td>8-bit unsigned integer</td> <td><b>uint8_t *</b></td> </tr> <tr> <td>&quot;b&quot;</td> <td><b>SD_BUS_TYPE_BOOLEAN</b></td> <td>boolean</td> <td><b>int *</b> (NB: not <b>bool *</b>)</td> </tr> <tr> <td>&quot;n&quot;</td> <td><b>SD_BUS_TYPE_INT16</b></td> <td>16-bit signed integer</td> <td><b>int16_t *</b></td> </tr> <tr> <td>&quot;q&quot;</td> <td><b>SD_BUS_TYPE_UINT16</b></td> <td>16-bit unsigned integer</td> <td><b>uint16_t *</b></td> </tr> <tr> <td>&quot;i&quot;</td> <td><b>SD_BUS_TYPE_INT32</b></td> <td>32-bit signed integer</td> <td><b>int32_t *</b></td> </tr> <tr> <td>&quot;u&quot;</td> <td><b>SD_BUS_TYPE_UINT32</b></td> <td>32-bit unsigned integer</td> <td><b>uint32_t *</b></td> </tr> <tr> <td>&quot;x&quot;</td> <td><b>SD_BUS_TYPE_INT64</b></td> <td>64-bit signed integer</td> <td><b>int64_t *</b></td> </tr> <tr> <td>&quot;t&quot;</td> <td><b>SD_BUS_TYPE_UINT64</b></td> <td>64-bit unsigned integer</td> <td><b>uint64_t *</b></td> </tr> <tr> <td>&quot;d&quot;</td> <td><b>SD_BUS_TYPE_DOUBLE</b></td> <td>IEEE 754 double precision floating-point</td> <td><b>double *</b></td> </tr> <tr> <td>&quot;s&quot;</td> <td><b>SD_BUS_TYPE_STRING</b></td> <td>UTF-8 string</td> <td><b>const char **</b></td> </tr> <tr> <td>&quot;o&quot;</td> <td><b>SD_BUS_TYPE_OBJECT_PATH</b></td> <td>D-Bus object path string</td> <td><b>const char **</b></td> </tr> <tr> <td>&quot;g&quot;</td> <td><b>SD_BUS_TYPE_SIGNATURE</b></td> <td>D-Bus signature string</td> <td><b>const char **</b></td> </tr> <tr> <td>&quot;h&quot;</td> <td><b>SD_BUS_TYPE_UNIX_FD</b></td> <td>UNIX file descriptor</td> <td><b>int *</b></td> </tr>
</table>

<p>If there is no object of the specified type at the current position in the message, an error is returned. <br/>
</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_bus_message_read_basic()</b> returns a positive integer. If the end of the currently opened array has been reached, it returns 0. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>Specified type string is invalid or the message parameter is <b>NULL</b>.</p>
<p><b>-ENXIO</b></p>
<p>The message does not contain the specified type at current position.</p>
<p><b>-EBADMSG</b></p>
<p>The message cannot be parsed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_message_read_basic()</b> was added in version 221.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_message_append_basic</b>(3), <b>sd_bus_message_skip</b>(3), <b>sd_bus_message_read</b>(3)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>D-Bus Specification</dd>
</dl>
<p>https://dbus.freedesktop.org/doc/dbus-specification.html</p>
