---
title: "sd_bus_message_appendv(3)"
name: "sd_bus_message_appendv"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_appendv/"
description: "sd_bus_message_append, sd_bus_message_appendv – Attach fields to a D-Bus message based on a type string"
---

<p>sd_bus_message_append, sd_bus_message_appendv – Attach fields to a D-Bus message based on a type string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_append(sd_bus_message *m, const char *types, ...);
int sd_bus_message_appendv(sd_bus_message *m, const char *types, va_list ap);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sd_bus_message_append()</b> function appends a sequence of fields to the D-Bus message object <i>m</i>. The type string <i>types</i> describes the types of the field arguments that follow. For each type specified in the type string, one or more arguments need to be specified, in the same order as declared in the type string.</p>
<p>The type string is composed of the elements shown in the table below. It contains zero or more single &quot;complete types&quot;. Each complete type may be one of the basic types or a fully described container type. A container type may be a structure with the contained types, a variant, an array with its element type, or a dictionary entry with the contained types. The type string is <b>NUL</b>-terminated.</p>
<p>In case of a basic type, one argument of the corresponding type is expected.</p>
<p>A structure is denoted by a sequence of complete types between &quot;(&quot; and &quot;)&quot;. This sequence cannot be empty — it must contain at least one type. Arguments corresponding to this nested sequence follow the same rules as if they were not nested.</p>
<p>A variant is denoted by &quot;v&quot;. Corresponding arguments must begin with a type string denoting a complete type, and following that, arguments corresponding to the specified type.</p>
<p>An array is denoted by &quot;a&quot; followed by a complete type. Corresponding arguments must begin with the number of entries in the array, followed by the entries themselves, matching the element type of the array.</p>
<p>A dictionary is an array of dictionary entries, denoted by &quot;a&quot; followed by a pair of complete types between &quot;{&quot; and &quot;}&quot;. The first of those types must be a basic type. Corresponding arguments must begin with the number of dictionary entries, followed by a pair of values for each entry matching the element type of the dictionary entries.</p>
<p><b>sd_bus_message_appendv()</b> is equivalent to <b>sd_bus_message_append()</b>, except that it is called with a &quot;va_list&quot; instead of a variable number of arguments. This function does not call the <b>va_end()</b> macro. Because it invokes the <b>va_arg()</b> macro, the value of <i>ap</i> is undefined after the call.</p>
<p>For further details on the D-Bus type system, please consult the <b>D-Bus Specification</b>[1].</p>
<p><b>Table 1. Item type specifiers</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Specifier</b></td> <td><b>Constant</b></td> <td><b>Description</b></td> <td><b>Size</b></td> <td><b>Expected C Type</b></td> </tr> <tr> <td>&quot;y&quot;</td> <td><b>SD_BUS_TYPE_BYTE</b></td> <td>unsigned integer</td> <td>1 byte</td> <td>uint8_t</td> </tr> <tr> <td>&quot;b&quot;</td> <td><b>SD_BUS_TYPE_BOOLEAN</b></td> <td>boolean</td> <td>4 bytes</td> <td>int</td> </tr> <tr> <td>&quot;n&quot;</td> <td><b>SD_BUS_TYPE_INT16</b></td> <td>signed integer</td> <td>2 bytes</td> <td>int16_t</td> </tr> <tr> <td>&quot;q&quot;</td> <td><b>SD_BUS_TYPE_UINT16</b></td> <td>unsigned integer</td> <td>2 bytes</td> <td>uint16_t</td> </tr> <tr> <td>&quot;i&quot;</td> <td><b>SD_BUS_TYPE_INT32</b></td> <td>signed integer</td> <td>4 bytes</td> <td>int32_t</td> </tr> <tr> <td>&quot;u&quot;</td> <td><b>SD_BUS_TYPE_UINT32</b></td> <td>unsigned integer</td> <td>4 bytes</td> <td>uint32_t</td> </tr> <tr> <td>&quot;x&quot;</td> <td><b>SD_BUS_TYPE_INT64</b></td> <td>signed integer</td> <td>8 bytes</td> <td>int64_t</td> </tr> <tr> <td>&quot;t&quot;</td> <td><b>SD_BUS_TYPE_UINT64</b></td> <td>unsigned integer</td> <td>8 bytes</td> <td>uint64_t</td> </tr> <tr> <td>&quot;d&quot;</td> <td><b>SD_BUS_TYPE_DOUBLE</b></td> <td>floating-point</td> <td>8 bytes</td> <td>double</td> </tr> <tr> <td>&quot;s&quot;</td> <td><b>SD_BUS_TYPE_STRING</b></td> <td>Unicode string</td> <td>variable</td> <td>char[]</td> </tr> <tr> <td>&quot;o&quot;</td> <td><b>SD_BUS_TYPE_OBJECT_PATH</b></td> <td>object path</td> <td>variable</td> <td>char[]</td> </tr> <tr> <td>&quot;g&quot;</td> <td><b>SD_BUS_TYPE_SIGNATURE</b></td> <td>signature</td> <td>variable</td> <td>char[]</td> </tr> <tr> <td>&quot;h&quot;</td> <td><b>SD_BUS_TYPE_UNIX_FD</b></td> <td>UNIX file descriptor</td> <td>4 bytes</td> <td>int</td> </tr> <tr> <td>&quot;a&quot;</td> <td><b>SD_BUS_TYPE_ARRAY</b></td> <td>array</td> <td>determined by array type and size</td> <td>int, followed by array contents</td> </tr> <tr> <td>&quot;v&quot;</td> <td><b>SD_BUS_TYPE_VARIANT</b></td> <td>variant</td> <td>determined by the type argument</td> <td>signature string, followed by variant contents</td> </tr> <tr> <td>&quot;(&quot;</td> <td><b>SD_BUS_TYPE_STRUCT_BEGIN</b></td> <td>array start</td> <td rowspan="2">determined by the nested types</td> <td>structure contents</td> </tr> <tr> <td>&quot;)&quot;</td> <td><b>SD_BUS_TYPE_STRUCT_END</b></td> <td>array end</td> </tr> <tr> <td>&quot;{&quot;</td> <td><b>SD_BUS_TYPE_DICT_ENTRY_BEGIN</b></td> <td>dictionary entry start</td> <td rowspan="2">determined by the nested types</td> <td>dictionary contents</td> </tr> <tr> <td>&quot;}&quot;</td> <td><b>SD_BUS_TYPE_DICT_ENTRY_END</b></td> <td>dictionary entry end</td> </tr>
</table>

<p>For types <br/> &quot;s&quot; and &quot;g&quot; (unicode string or signature), the pointer may be <b>NULL</b>, which is equivalent to an empty string. For &quot;h&quot; (UNIX file descriptor), the descriptor is duplicated by this call and the passed descriptor stays in possession of the caller. See <b>sd_bus_message_append_basic</b>(3) for the precise interpretation of those and other types.</p> <h2>TYPES STRING GRAMMAR</h2> <pre>types ::= complete_type*
complete_type ::= basic_type | variant | structure | array | dictionary
basic_type ::= &quot;y&quot; | &quot;n&quot; | &quot;q&quot; | &quot;u&quot; | &quot;i&quot; | &quot;x&quot; | &quot;t&quot; | &quot;d&quot; |
               &quot;b&quot; | &quot;h&quot; |
               &quot;s&quot; | &quot;o&quot; | &quot;g&quot;
variant ::= &quot;v&quot;
structure ::= &quot;(&quot; complete_type+ &quot;)&quot;
array ::= &quot;a&quot; complete_type
dictionary ::= &quot;a&quot; &quot;{&quot; basic_type complete_type &quot;}&quot;</pre> <h2>EXAMPLES</h2>
<p>Append a single basic type (the string &quot;a string&quot;):</p>
 <pre>sd_bus_message *m;
...
sd_bus_message_append(m, &quot;s&quot;, &quot;a string&quot;);</pre> <p>Append all types of integers:</p>
 <pre>uint8_t y = 1;
int16_t n = 2;
uint16_t q = 3;
int32_t i = 4;
uint32_t u = 5;
int32_t x = 6;
uint32_t t = 7;
double d = 8.0;
sd_bus_message_append(m, &quot;ynqiuxtd&quot;, y, n, q, i, u, x, t, d);</pre> <p>Append a structure composed of a string and a D-Bus path:</p>
 <pre>sd_bus_message_append(m, &quot;(so)&quot;, &quot;a string&quot;, &quot;/a/path&quot;);</pre> <p>Append an array of UNIX file descriptors:</p>
 <pre>sd_bus_message_append(m, &quot;ah&quot;, 3, STDIN_FILENO, STDOUT_FILENO, STDERR_FILENO);</pre> <p>Append a variant, with the real type &quot;g&quot; (signature), and value &quot;sdbusisgood&quot;:</p>
 <pre>sd_bus_message_append(m, &quot;v&quot;, &quot;g&quot;, &quot;sdbusisgood&quot;);</pre> <p>Append a dictionary containing the mapping {1=&gt;&quot;a&quot;, 2=&gt;&quot;b&quot;, 3=&gt;&quot;&quot;}:</p>
 <pre>sd_bus_message_append(m, &quot;a{is}&quot;, 3, 1, &quot;a&quot;, 2, &quot;b&quot;, 3, NULL);</pre> <h2>RETURN VALUE</h2>
<p>On success, these functions return a non-negative integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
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
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_message_append_basic</b>(3), <b>sd_bus_message_append_array</b>(3), <b>sd_bus_message_open_container</b>(3)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>D-Bus Specification</dd>
</dl>
<p>https://dbus.freedesktop.org/doc/dbus-specification.html#type-system</p>
