---
title: "sd_bus_message_append_basic(3)"
name: "sd_bus_message_append_basic"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_append_basic/"
description: "sd_bus_message_append_basic – Attach a single field to a message"
---

<p>sd_bus_message_append_basic – Attach a single field to a message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_append_basic(sd_bus_message *m, char type, const void *p);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_message_append_basic()</b> appends a single field to the message <i>m</i>. The parameter <i>type</i> determines how the pointer <i>p</i> is interpreted. <i>type</i> must be one of the basic types as defined by the <b>Basic Types</b>[1] section of the D-Bus specification, and listed in the table below.</p>
<p><b>Table 1. Item type specifiers</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Specifier</b></td> <td><b>Constant</b></td> <td><b>Description</b></td> <td><b>Size</b></td> <td><b>Expected C Type</b></td> </tr> <tr> <td>&quot;y&quot;</td> <td><b>SD_BUS_TYPE_BYTE</b></td> <td>unsigned integer</td> <td>1 byte</td> <td>uint8_t</td> </tr> <tr> <td>&quot;b&quot;</td> <td><b>SD_BUS_TYPE_BOOLEAN</b></td> <td>boolean</td> <td>4 bytes</td> <td>int</td> </tr> <tr> <td>&quot;n&quot;</td> <td><b>SD_BUS_TYPE_INT16</b></td> <td>signed integer</td> <td>2 bytes</td> <td>int16_t</td> </tr> <tr> <td>&quot;q&quot;</td> <td><b>SD_BUS_TYPE_UINT16</b></td> <td>unsigned integer</td> <td>2 bytes</td> <td>uint16_t</td> </tr> <tr> <td>&quot;i&quot;</td> <td><b>SD_BUS_TYPE_INT32</b></td> <td>signed integer</td> <td>4 bytes</td> <td>int32_t</td> </tr> <tr> <td>&quot;u&quot;</td> <td><b>SD_BUS_TYPE_UINT32</b></td> <td>unsigned integer</td> <td>4 bytes</td> <td>uint32_t</td> </tr> <tr> <td>&quot;x&quot;</td> <td><b>SD_BUS_TYPE_INT64</b></td> <td>signed integer</td> <td>8 bytes</td> <td>int64_t</td> </tr> <tr> <td>&quot;t&quot;</td> <td><b>SD_BUS_TYPE_UINT64</b></td> <td>unsigned integer</td> <td>8 bytes</td> <td>uint64_t</td> </tr> <tr> <td>&quot;d&quot;</td> <td><b>SD_BUS_TYPE_DOUBLE</b></td> <td>floating-point</td> <td>8 bytes</td> <td>double</td> </tr> <tr> <td>&quot;s&quot;</td> <td><b>SD_BUS_TYPE_STRING</b></td> <td>Unicode string</td> <td>variable</td> <td>char[]</td> </tr> <tr> <td>&quot;o&quot;</td> <td><b>SD_BUS_TYPE_OBJECT_PATH</b></td> <td>object path</td> <td>variable</td> <td>char[]</td> </tr> <tr> <td>&quot;g&quot;</td> <td><b>SD_BUS_TYPE_SIGNATURE</b></td> <td>signature</td> <td>variable</td> <td>char[]</td> </tr> <tr> <td>&quot;h&quot;</td> <td><b>SD_BUS_TYPE_UNIX_FD</b></td> <td>UNIX file descriptor</td> <td>4 bytes</td> <td>int</td> </tr>
</table>

<p>The value of the parameter is copied into a memory area held by the message object, stays in the possession of the caller and may hence be freely changed after this call without affecting the bus message it has been added to. If <br/> <i>type</i> is &quot;h&quot; (UNIX file descriptor), the descriptor is duplicated by this call and the passed descriptor stays in possession of the caller.</p>
<p>For types &quot;s&quot;, &quot;o&quot;, and &quot;g&quot;, the parameter <i>p</i> is interpreted as a pointer to a <b>NUL</b>-terminated character sequence. As a special case, a <b>NULL</b> pointer is interpreted as an empty string. The string should be valid Unicode string encoded as UTF-8. In case of the two latter types, the additional requirements for a D-Bus object path or type signature should be satisfied. Those requirements should be verified by the recipient of the message.</p> <h2>RETURN VALUE</h2>
<p>On success, this call returns 0 or a positive integer. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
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
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_message_read_basic</b>(3), <b>sd_bus_message_append</b>(3), <b>The D-Bus specification</b>[2]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Basic Types</dd>
</dl>
<p>https://dbus.freedesktop.org/doc/dbus-specification.html#basic-types</p>
<dl> 
<dt> 2.</dt> 
<dd>The D-Bus specification</dd>
</dl>
<p>https://dbus.freedesktop.org/doc/dbus-specification.html</p>
