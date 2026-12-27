---
title: "sd_bus_message_peek_type(3)"
name: "sd_bus_message_peek_type"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_peek_type/"
description: "sd_bus_message_read, sd_bus_message_readv, sd_bus_message_peek_type – Read a sequence of values from a message"
---

<p>sd_bus_message_read, sd_bus_message_readv, sd_bus_message_peek_type – Read a sequence of values from a message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_read(sd_bus_message *m, const char *types, ...);
int sd_bus_message_readv(sd_bus_message *m, const char *types, va_list ap);
int sd_bus_message_peek_type(sd_bus_message *m, char *type, const char **contents);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_message_read()</b> reads a sequence of fields from the D-Bus message object <i>m</i> and advances the read position in the message. The type string <i>types</i> describes the types of items expected in the message and the field arguments that follow. The type string may be <b>NULL</b> or empty, in which case nothing is read.</p>
<p>The type string is composed of the elements described in <b>sd_bus_message_append</b>(3), i.e. basic and container types. It must contain zero or more single &quot;complete types&quot;. The type string is <b>NUL</b>-terminated.</p>
<p>For each type specified in the type string, one or more arguments need to be specified after the <i>types</i> parameter, in the same order. The arguments must be pointers to appropriate types (a pointer to <b>int8_t</b> for a &quot;y&quot; in the type string, a pointer to <b>int32_t</b> for an &quot;i&quot;, a pointer to <b>const char*</b> for an &quot;s&quot;, ...) which are set based on the values in the message. As an exception, in case of array and variant types, the first argument is an &quot;input&quot; argument that further specifies how the message should be read. See the table below for a complete list of allowed arguments and their types. Note that, if the basic type is a pointer (e.g., <b>const char *</b> in the case of a string), the argument is a pointer to a pointer, and also the pointer value that is written is only borrowed and the contents must be copied if they are to be used after the end of the message's lifetime. If the type is &quot;h&quot; (UNIX file descriptor), the descriptor is not duplicated by this call and the returned descriptor remains in possession of the message object, and needs to be duplicated by the caller in order to keep an open reference to it after the message object is freed.</p>
<p>Each argument may also be <b>NULL</b>, in which case the value is read and ignored.</p>
<p><b>Table 1. Item type specifiers</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Specifier</b></td> <td><b>Constant</b></td> <td><b>Description</b></td> <td><b>Type of the first argument</b></td> <td><b>Types of the subsequent arguments, if any</b></td> </tr> <tr> <td>&quot;y&quot;</td> <td><b>SD_BUS_TYPE_BYTE</b></td> <td>8-bit unsigned integer</td> <td><b>uint8_t *</b></td> <td> </td> </tr> <tr> <td>&quot;b&quot;</td> <td><b>SD_BUS_TYPE_BOOLEAN</b></td> <td>boolean</td> <td><b>int *</b> (NB: not <b>bool *</b>)</td> <td> </td> </tr> <tr> <td>&quot;n&quot;</td> <td><b>SD_BUS_TYPE_INT16</b></td> <td>16-bit signed integer</td> <td><b>int16_t *</b></td> <td> </td> </tr> <tr> <td>&quot;q&quot;</td> <td><b>SD_BUS_TYPE_UINT16</b></td> <td>16-bit unsigned integer</td> <td><b>uint16_t *</b></td> <td> </td> </tr> <tr> <td>&quot;i&quot;</td> <td><b>SD_BUS_TYPE_INT32</b></td> <td>32-bit signed integer</td> <td><b>int32_t *</b></td> <td> </td> </tr> <tr> <td>&quot;u&quot;</td> <td><b>SD_BUS_TYPE_UINT32</b></td> <td>32-bit unsigned integer</td> <td><b>uint32_t *</b></td> <td> </td> </tr> <tr> <td>&quot;x&quot;</td> <td><b>SD_BUS_TYPE_INT64</b></td> <td>64-bit signed integer</td> <td><b>int64_t *</b></td> <td> </td> </tr> <tr> <td>&quot;t&quot;</td> <td><b>SD_BUS_TYPE_UINT64</b></td> <td>64-bit unsigned integer</td> <td><b>uint64_t *</b></td> <td> </td> </tr> <tr> <td>&quot;d&quot;</td> <td><b>SD_BUS_TYPE_DOUBLE</b></td> <td>IEEE 754 double precision floating-point</td> <td><b>double *</b></td> <td> </td> </tr> <tr> <td>&quot;s&quot;</td> <td><b>SD_BUS_TYPE_STRING</b></td> <td>UTF-8 string</td> <td><b>const char **</b></td> <td> </td> </tr> <tr> <td>&quot;o&quot;</td> <td><b>SD_BUS_TYPE_OBJECT_PATH</b></td> <td>D-Bus object path string</td> <td><b>const char **</b></td> <td> </td> </tr> <tr> <td>&quot;g&quot;</td> <td><b>SD_BUS_TYPE_SIGNATURE</b></td> <td>D-Bus signature string</td> <td><b>const char **</b></td> <td> </td> </tr> <tr> <td>&quot;h&quot;</td> <td><b>SD_BUS_TYPE_UNIX_FD</b></td> <td>UNIX file descriptor</td> <td><b>int *</b></td> <td> </td> </tr> <tr> <td>&quot;a&quot;</td> <td><b>SD_BUS_TYPE_ARRAY</b></td> <td>array</td> <td><b>int</b>, which specifies the expected length <i>n</i> of the array</td> <td><i>n</i> sets of arguments appropriate for the array element type</td> </tr> <tr> <td>&quot;v&quot;</td> <td><b>SD_BUS_TYPE_VARIANT</b></td> <td>variant</td> <td>signature string</td> <td>arguments appropriate for the types specified by the signature</td> </tr> <tr> <td>&quot;(&quot;</td> <td><b>SD_BUS_TYPE_STRUCT_BEGIN</b></td> <td>array start</td> <td colspan="2" rowspan="2">arguments appropriate for the structure elements</td> </tr> <tr> <td>&quot;)&quot;</td> <td><b>SD_BUS_TYPE_STRUCT_END</b></td> <td>array end</td> </tr> <tr> <td>&quot;{&quot;</td> <td><b>SD_BUS_TYPE_DICT_ENTRY_BEGIN</b></td> <td>dictionary entry start</td> <td rowspan="2">arguments appropriate for the first type in the pair</td> <td>arguments appropriate for the second type in the pair</td> </tr> <tr> <td>&quot;}&quot;</td> <td><b>SD_BUS_TYPE_DICT_ENTRY_END</b></td> <td>dictionary entry end</td> </tr>
</table>

<p>If objects of the specified types are not present at the current position in the message, an error is returned. <br/>
</p>
<p>The <b>sd_bus_message_readv()</b> is equivalent to the <b>sd_bus_message_read()</b>, except that it is called with a &quot;va_list&quot; instead of a variable number of arguments. This function does not call the <b>va_end()</b> macro. Because it invokes the <b>va_arg()</b> macro, the value of <i>ap</i> is undefined after the call.</p>
<p><b>sd_bus_message_peek_type()</b> determines the type of the next element in <i>m</i> to be read by <b>sd_bus_message_read()</b> or similar functions. On success, the type is stored in <i>type</i>, if it is not <b>NULL</b>. If the type is a container type, the type of its elements is stored in <i>contents</i>, if it is not <b>NULL</b>. If this function successfully determines the type of the next element in <i>m</i>, it returns a positive integer. If there are no more elements to be read, it returns zero.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a non-negative integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>Specified type string is invalid or the message parameter is <b>NULL</b>.</p>
<p><b>-ENXIO</b></p>
<p>The message does not contain the specified type at current position.</p>
<p><b>-EBADMSG</b></p>
<p>The message cannot be parsed.</p>
<p><b>-EBUSY</b></p>
<p>When reading from a container, this error will be returned if unread elements are left in the container.</p><p>Added in version 251.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>EXAMPLES</h2>
<p>Read a single basic type (a 64-bit integer):</p>
 <pre>sd_bus_message *m;
int64_t x;
sd_bus_message_read(m, &quot;x&quot;, &amp;x);</pre> <p>Read a boolean value:</p>
 <pre>sd_bus_message *m;
int x; /* Do not use C99 &quot;bool&quot; type here, it is typically smaller
          in memory and would cause memory corruption */
sd_bus_message_read(m, &quot;b&quot;, &amp;x);</pre> <p>Read all types of integers:</p>
 <pre>uint8_t y;
int16_t n;
uint16_t q;
int32_t i;
uint32_t u;
int64_t x;
uint64_t t;
double d;
sd_bus_message_read(m, &quot;ynqiuxtd&quot;, &amp;y, &amp;n, &amp;q, &amp;i, &amp;u, &amp;x, &amp;t, &amp;d);</pre> <p>Read a structure composed of a string and a D-Bus path:</p>
 <pre>const char *s, *p;
sd_bus_message_read(m, &quot;(so)&quot;, &amp;s, &amp;p);</pre> <p>Read a variant, with the real type &quot;gt&quot; (signature, unsigned integer):</p>
 <pre>const char *s;
uint64_t *v;
sd_bus_message_read(m, &quot;v&quot;, &quot;gt&quot;, &amp;s, &amp;v);</pre> <p>Read a dictionary containing three pairs of type {integer=&gt;string}:</p>
 <pre>int i, j, k;
const char *s, *t, *u;
sd_bus_message_read(m, &quot;a{is}&quot;, 3, &amp;i, &amp;s, &amp;j, &amp;t, &amp;k, &amp;u);</pre> <p>Read a single file descriptor, and duplicate it in order to keep it open after the message is freed.</p>
 <pre>sd_bus_message *m;
int fd, fd_copy;
sd_bus_message_read(m, &quot;h&quot;, &amp;fd);
fd_copy = fcntl(fd, FD_DUPFD_CLOEXEC, 3);</pre> <h2>HISTORY</h2>
<p><b>sd_bus_message_read()</b> and <b>sd_bus_message_readv()</b> were added in version 240.</p>
<p><b>sd_bus_message_peek_type()</b> was added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_message_read_basic</b>(3), <b>sd_bus_message_skip</b>(3), <b>sd_bus_message_append</b>(3), <b>sd_bus_message_enter_container</b>(3)</p>
