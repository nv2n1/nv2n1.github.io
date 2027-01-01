---
title: "lttng_ust_tracepoint_enabled(3)"
name: "lttng_ust_tracepoint_enabled"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lttng_ust_tracepoint_enabled/"
description: "lttng-ust – LTTng user space tracing"
---

<p>lttng-ust – LTTng user space tracing</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lttng/tracepoint.h&gt;
#define LTTNG_UST_TP_ARGS(args...)
#define LTTNG_UST_TP_ENUM_VALUES(values...)
#define LTTNG_UST_TP_FIELDS(fields...)
#define LTTNG_UST_TRACEPOINT_ENUM(prov_name, enum_name, mappings)
#define LTTNG_UST_TRACEPOINT_EVENT(prov_name, t_name, args, fields)
#define LTTNG_UST_TRACEPOINT_EVENT_CLASS(cls_prov_name, cls_name,
                                         args, fields)
#define LTTNG_UST_TRACEPOINT_EVENT_INSTANCE(cls_prov_name, cls_name,
                                            inst_prov_name, t_name, args)
#define LTTNG_UST_TRACEPOINT_LOGLEVEL(prov_name, t_name, level)
#define lttng_ust_do_tracepoint(prov_name, t_name, ...)
#define lttng_ust_field_array(int_type, field_name, expr, count)
#define lttng_ust_field_array_nowrite(int_type, field_name, expr, count)
#define lttng_ust_field_array_hex(int_type, field_name, expr, count)
#define lttng_ust_field_array_nowrite_hex(int_type, field_name, expr,
                                          count)
#define lttng_ust_field_array_network(int_type, field_name, expr, count)
#define lttng_ust_field_array_network_nowrite(int_type, field_name,
                                              expr, count)
#define lttng_ust_field_array_network_hex(int_type, field_name, expr,
                                          count)
#define lttng_ust_field_array_network_nowrite_hex(int_type, field_name,
                                                  expr, count)
#define lttng_ust_field_array_text(char, field_name, expr, count)
#define lttng_ust_field_array_text_nowrite(char, field_name, expr,
                                           count)
#define lttng_ust_field_enum(prov_name, enum_name, int_type, field_name,
                             expr)
#define lttng_ust_field_enum_nowrite(prov_name, enum_name, int_type,
                                     field_name, expr)
#define lttng_ust_field_enum_value(label, value)
#define lttng_ust_field_enum_range(label, start, end)
#define lttng_ust_field_float(float_type, field_name, expr)
#define lttng_ust_field_float_nowrite(float_type, field_name, expr)
#define lttng_ust_field_integer(int_type, field_name, expr)
#define lttng_ust_field_integer_hex(int_type, field_name, expr)
#define lttng_ust_field_integer_network(int_type, field_name, expr)
#define lttng_ust_field_integer_network_hex(int_type, field_name, expr)
#define lttng_ust_field_integer_nowrite(int_type, field_name, expr)
#define lttng_ust_field_sequence(int_type, field_name, expr,
                                 len_type, len_expr)
#define lttng_ust_field_sequence_nowrite(int_type, field_name, expr,
                                         len_type, len_expr)
#define lttng_ust_field_sequence_hex(int_type, field_name, expr,
                                     len_type, len_expr)
#define lttng_ust_field_sequence_nowrite_hex(int_type, field_name, expr,
                                             len_type, len_expr)
#define lttng_ust_field_sequence_network(int_type, field_name, expr,
                                         len_type, len_expr)
#define lttng_ust_field_sequence_network_nowrite(int_type, field_name,
                                                 expr, len_type,
                                                 len_expr)
#define lttng_ust_field_sequence_network_hex(int_type, field_name, expr,
                                             len_type, len_expr)
#define lttng_ust_field_sequence_network_nowrite_hex(int_type,
                                                     field_name,
                                                     expr, len_type,
                                                     len_expr)
#define lttng_ust_field_sequence_text(char, field_name, expr, len_type,
                                      len_expr)
#define lttng_ust_field_sequence_text_nowrite(char, field_name, expr,
                                              len_type, len_expr)
#define lttng_ust_field_string(field_name, expr)
#define lttng_ust_field_string_nowrite(field_name, expr)
#define lttng_ust_tracepoint(prov_name, t_name, ...)
#define lttng_ust_tracepoint_enabled(prov_name, t_name)</code></pre><p>Link with, following this manual page:</p><p>•-llttng-ust -ldl</p><p>•If you define _LGPL_SOURCE before including &lt;lttng/tracepoint.h&gt; (directly or indirectly): -llttng-ust-common</p><h2>DESCRIPTION</h2>
<p>The <i>Linux Trace Toolkit: next generation</i> &lt;http://lttng.org/&gt; is an open source software package used for correlated tracing of the Linux kernel, user applications, and user libraries.</p>
<p>LTTng-UST is the user space tracing component of the LTTng project. It is a port to user space of the low-overhead tracing capabilities of the LTTng Linux kernel tracer. The <b>liblttng-ust</b> library is used to trace user applications and libraries.</p>

<p><br/>
<b>Note</b></p><p>This man page is about the <b>liblttng-ust</b> library. The LTTng-UST project also provides Java and Python packages to trace applications written in those languages. How to instrument and trace Java and Python applications is documented in the online LTTng documentation &lt;http://lttng.org/docs/&gt;.</p>
 <p>There are three ways to use <b>liblttng-ust</b>:</p>

<p>•Using the <b>lttng_ust_tracef</b>(3) API, which is similar to <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3).</p>

<p>•Using the <b>lttng_ust_tracelog</b>(3) API, which is <b>lttng_ust_tracef</b>(3) with a log level parameter.</p>

<p>•Defining your own tracepoints. See the <i>Creating a tracepoint provider</i> section below.</p> <h3>Compatibility with previous APIs</h3>
<p>Since LTTng-UST 2.13, the <b>LTTNG_UST_COMPAT_API_VERSION</b> definition controls which LTTng-UST APIs are available (compiled):</p>
<p>Undefined</p>
<p>All APIs are available.</p>
<p><i>N</i> (0 or positive integer)</p>
<p>API version <i>N</i>, and all the following existing APIs, are available. Previous APIs are not available (not compiled).</p>
<p>The following table shows the mapping from LTTng-UST versions (up to LTTng-UST 2.15.1) to available API versions:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>LTTng-UST version</b></td> <td style="vertical-align: top;"><b>Available API versions</b></td> </tr> <tr> <td style="vertical-align: top;">2.0 to 2.12</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">2.13</td> <td style="vertical-align: top;">0 and 1</td> </tr>
</table>

<p>This manual page <b>only</b> documents version 1 of the API.</p>
<p>If you wish to have access to version 0 of the API (for example, the <b>tracepoint()</b>, <b>ctf_integer()</b>, and <b>TRACEPOINT_EVENT()</b> macros), then either don’t define <b>LTTNG_UST_COMPAT_API_VERSION</b>, or define it to <b>0</b> before including any LTTng-UST header.</p> <h3>Creating a tracepoint provider</h3>
<p>Creating a tracepoint provider is the first step of using <b>liblttng-ust</b>. The next steps are:</p>

<p>•<i>Instrumenting your application with </i><b>lttng_ust_tracepoint()</b> calls</p>

<p>•Building your application with LTTng-UST support, either <i>statically</i> or <i>dynamically</i>.</p>
<p>A <b>tracepoint provider</b> is a compiled object containing the event probes corresponding to your custom tracepoint definitions. A tracepoint provider contains the code to get the size of an event and to serialize it, amongst other things.</p>
<p>To create a tracepoint provider, start with the following <i>tracepoint provider header</i> template:</p>
 <pre>#undef LTTNG_UST_TRACEPOINT_PROVIDER
#define LTTNG_UST_TRACEPOINT_PROVIDER my_provider
#undef LTTNG_UST_TRACEPOINT_INCLUDE
#define LTTNG_UST_TRACEPOINT_INCLUDE &quot;./tp.h&quot;
#if !defined(_TP_H) || \
    defined(LTTNG_UST_TRACEPOINT_HEADER_MULTI_READ)
#define _TP_H
#include &lt;lttng/tracepoint.h&gt;
/*
 * LTTNG_UST_TRACEPOINT_EVENT(), LTTNG_UST_TRACEPOINT_EVENT_CLASS(),
 * LTTNG_UST_TRACEPOINT_EVENT_INSTANCE(),
 * LTTNG_UST_TRACEPOINT_LOGLEVEL(), and `LTTNG_UST_TRACEPOINT_ENUM()`
 * are used here.
 */
#endif /* _TP_H */
#include &lt;lttng/tracepoint-event.h&gt;</pre> <p>In this template, the tracepoint provider is named <b>my_provider</b> (<b>LTTNG_UST_TRACEPOINT_PROVIDER</b> definition). The file needs to bear the name of the <b>LTTNG_UST_TRACEPOINT_INCLUDE</b> definition (<b>tp.h</b> in this case). Between <b>#include &lt;lttng/tracepoint.h&gt;</b> and <b>#endif</b> go the invocations of the <i></i><b>LTTNG_UST_TRACEPOINT_EVENT()</b>, <i></i><b>LTTNG_UST_TRACEPOINT_EVENT_CLASS()</b>, <i></i><b>LTTNG_UST_TRACEPOINT_EVENT_INSTANCE()</b>, <i></i><b>LTTNG_UST_TRACEPOINT_LOGLEVEL()</b>, and <i></i><b>LTTNG_UST_TRACEPOINT_ENUM()</b> macros.</p>

<p><br/>
<b>Note</b></p><p>You can avoid writing the prologue and epilogue boilerplate in the template file above by using the <b><a href="/docs/linux/man/1-lttng-gen-tp/">lttng-gen-tp</a></b>(1) tool shipped with LTTng-UST.</p>
 <p>The tracepoint provider header file needs to be included in a source file which looks like this:</p>
 <pre>#define LTTNG_UST_TRACEPOINT_CREATE_PROBES
#include &quot;tp.h&quot;</pre> <p>Together, those two files (let’s call them <b>tp.h</b> and <b>tp.c</b>) form the tracepoint provider sources, ready to be compiled.</p>
<p>You can create multiple tracepoint providers to be used in a single application, but each one must have its own header file.</p>
<p>The <i></i><b>LTTNG_UST_TRACEPOINT_EVENT()</b> usage section below shows how to use the <b>LTTNG_UST_TRACEPOINT_EVENT()</b> macro to define the actual tracepoints in the tracepoint provider header file.</p>
<p>See the <i>EXAMPLE</i> section below for a complete example.</p> <h3><b>LTTNG_UST_TRACEPOINT_EVENT()</b> usage</h3>
<p>The <b>LTTNG_UST_TRACEPOINT_EVENT()</b> macro is used in a template provider header file (see the <i>Creating a tracepoint provider</i> section above) to define LTTng-UST tracepoints.</p>
<p>The <b>LTTNG_UST_TRACEPOINT_EVENT()</b> usage template is as follows:</p>
 <pre>LTTNG_UST_TRACEPOINT_EVENT(
    /* Tracepoint provider name */
    my_provider,
    /* Tracepoint/event name */
    my_tracepoint,
    /* List of tracepoint arguments (input) */
    LTTNG_UST_TP_ARGS(
        ...
    ),
    /* List of fields of eventual event (output) */
    LTTNG_UST_TP_FIELDS(
        ...
    )
)</pre> <p>The <b>LTTNG_UST_TP_ARGS()</b> macro contains the input arguments of the tracepoint. Those arguments can be used in the argument expressions of the output fields defined in <b>LTTNG_UST_TP_FIELDS()</b>.</p>
<p>The format of the <b>LTTNG_UST_TP_ARGS()</b> parameters is: C type, then argument name; repeat as needed, up to ten times. For example:</p>
 <pre>LTTNG_UST_TP_ARGS(
    int, my_int,
    const char *, my_string,
    FILE *, my_file,
    double, my_float,
    struct my_data *, my_data
)</pre> <p>The <b>LTTNG_UST_TP_FIELDS()</b> macro contains the output fields of the tracepoint, that is, the actual data that can be recorded in the payload of an event emitted by this tracepoint.</p>
<p>The <b>LTTNG_UST_TP_FIELDS()</b> macro contains a list of <b>lttng_ust_field_*()</b> macros NOT separated by commas. The available macros are documented in the <i>Available </i><b>lttng_ust_field_*()</b> field type macros section below.</p> <h3>Available field macros</h3>
<p>This section documents the available <b>lttng_ust_field_*()</b> macros that can be inserted in the <b>LTTNG_UST_TP_FIELDS()</b> macro of the <i></i><b>LTTNG_UST_TRACEPOINT_EVENT()</b> macro.</p>
<p>Standard integer, displayed in base 10:</p>
 <pre><b>lttng_ust_field_integer</b>(<i>int_type</i>, <i>field_name</i>, <i>expr</i>)
<b>lttng_ust_field_integer_nowrite</b>(<i>int_type</i>, <i>field_name</i>, <i>expr</i>)</pre> <p>Standard integer, displayed in base 16:</p>
 <pre><b>lttng_ust_field_integer_hex</b>(<i>int_type</i>, <i>field_name</i>, <i>expr</i>)</pre> <p>Integer in network byte order (big endian), displayed in base 10:</p>
 <pre><b>lttng_ust_field_integer_network</b>(<i>int_type</i>, <i>field_name</i>, <i>expr</i>)</pre> <p>Integer in network byte order, displayed in base 16:</p>
 <pre><b>lttng_ust_field_integer_network_hex</b>(<i>int_type</i>, <i>field_name</i>, <i>expr</i>)</pre> <p>Floating point number:</p>
 <pre><b>lttng_ust_field_float</b>(<i>float_type</i>, <i>field_name</i>, <i>expr</i>)
<b>lttng_ust_field_float_nowrite</b>(<i>float_type</i>, <i>field_name</i>, <i>expr</i>)</pre> <p>Null-terminated string:</p>
 <pre><b>lttng_ust_field_string</b>(<i>field_name</i>, <i>expr</i>)
<b>lttng_ust_field_string_nowrite</b>(<i>field_name</i>, <i>expr</i>)</pre> <p>Statically-sized array of integers (<b>_hex</b> versions displayed in hexadecimal, <b>_network</b> versions in network byte order):</p>
 <pre><b>lttng_ust_field_array</b>(<i>int_type</i>, <i>field_name</i>, <i>expr</i>, <i>count</i>)
<b>lttng_ust_field_array_nowrite</b>(<i>int_type</i>, <i>field_name</i>, <i>expr</i>, <i>count</i>)
<b>lttng_ust_field_array_hex</b>(<i>int_type</i>, <i>field_name</i>, <i>expr</i>, <i>count</i>)
<b>lttng_ust_field_array_nowrite_hex</b>(<i>int_type</i>, <i>field_name</i>, <i>expr</i>, <i>count</i>)
<b>lttng_ust_field_array_network</b>(<i>int_type</i>, <i>field_name</i>, <i>expr</i>, <i>count</i>)
<b>lttng_ust_field_array_network_nowrite</b>(<i>int_type</i>, <i>field_name</i>, <i>expr</i>,
                                      <i>count</i>)
<b>lttng_ust_field_array_network_hex</b>(<i>int_type</i>, <i>field_name</i>, <i>expr</i>, <i>count</i>)
<b>lttng_ust_field_array_network_nowrite_hex</b>(<i>int_type</i>, <i>field_name</i>,
                                          <i>expr</i>, <i>count</i>)</pre> <p>Statically-sized array, printed as text; no need to be null-terminated:</p>
 <pre><b>lttng_ust_field_array_text</b>(char, <i>field_name</i>, <i>expr</i>, <i>count</i>)
<b>lttng_ust_field_array_text_nowrite</b>(char, <i>field_name</i>, <i>expr</i>, <i>count</i>)</pre> <p>Dynamically-sized array of integers (<b>_hex</b> versions displayed in hexadecimal, <b>_network</b> versions in network byte order):</p>
 <pre><b>lttng_ust_field_sequence</b>(<i>int_type</i>, <i>field_name</i>, <i>expr</i>, <i>len_type</i>,
                         <i>len_expr</i>)
<b>lttng_ust_field_sequence_nowrite</b>(<i>int_type</i>, <i>field_name</i>, <i>expr</i>,
                                 <i>len_type</i>, <i>len_expr</i>)
<b>lttng_ust_field_sequence_hex</b>(<i>int_type</i>, <i>field_name</i>, <i>expr</i>, <i>len_type</i>,
                             <i>len_expr</i>)
<b>lttng_ust_field_sequence_nowrite_hex</b>(<i>int_type</i>, <i>field_name</i>, <i>expr</i>,
                                     <i>len_type</i>, <i>len_expr</i>)
<b>lttng_ust_field_sequence_network</b>(<i>int_type</i>, <i>field_name</i>, <i>expr</i>,
                                 <i>len_type</i>, <i>len_expr</i>)
<b>lttng_ust_field_sequence_network_nowrite</b>(<i>int_type</i>, <i>field_name</i>, <i>expr</i>,
                                         <i>len_type</i>, <i>len_expr</i>)
<b>lttng_ust_field_sequence_network_hex</b>(<i>int_type</i>, <i>field_name</i>, <i>expr</i>,
                                     <i>len_type</i>, <i>len_expr</i>)
<b>lttng_ust_field_sequence_network_nowrite_hex</b>(<i>int_type</i>, <i>field_name</i>,
                                             <i>expr</i>, <i>len_type</i>,
                                             <i>len_expr</i>)</pre> <p>Dynamically-sized array, displayed as text; no need to be null-terminated:</p>
 <pre><b>lttng_ust_field_sequence_text</b>(char, <i>field_name</i>, <i>expr</i>, <i>len_type</i>,
                              <i>len_expr</i>)
<b>lttng_ust_field_sequence_text_nowrite</b>(char, <i>field_name</i>, <i>expr</i>,
                                      <i>len_type</i>, <i>len_expr</i>)</pre> <p>Enumeration. The enumeration field must be defined before using this macro with the <b>LTTNG_UST_TRACEPOINT_ENUM()</b> macro. See the <i></i><b>LTTNG_UST_TRACEPOINT_ENUM()</b> usage section for more information.</p>
 <pre><b>lttng_ust_field_enum</b>(<i>prov_name</i>, <i>enum_name</i>, <i>int_type</i>, <i>field_name</i>,
                     <i>expr</i>)
<b>lttng_ust_field_enum_nowrite</b>(<i>prov_name</i>, <i>enum_name</i>, <i>int_type</i>,
                             <i>field_name</i>, <i>expr</i>)</pre> <p>The parameters are:</p>
<p><i>count</i></p>
<p>Number of elements in array/sequence. This must be known at compile time.</p>
<p><i>enum_name</i></p>
<p>Name of an enumeration field previously defined with the <b>LTTNG_UST_TRACEPOINT_ENUM()</b> macro. See the <i></i><b>LTTNG_UST_TRACEPOINT_ENUM()</b> usage section for more information.</p>
<p><i>expr</i></p>
<p>C expression resulting in the field value. This expression can use one or more arguments passed to the tracepoint. The arguments of a given tracepoint are defined in the <b>LTTNG_UST_TP_ARGS()</b> macro (see the <i>Creating a tracepoint provider</i> section above).</p>
<p><i>field_name</i></p>
<p>Event field name (C identifier syntax, NOT a literal string).</p>
<p><i>float_type</i></p>
<p>Float C type (<b>float</b> or <b>double</b>). The size of this type determines the size of the floating point number field.</p>
<p><i>int_type</i></p>
<p>Integer C type. The size of this type determines the size of the integer/enumeration field.</p>
<p><i>len_expr</i></p>
<p>C expression resulting in the sequence length. This expression can use one or more arguments passed to the tracepoint.</p>
<p><i>len_type</i></p>
<p>Unsigned integer C type of sequence length.</p>
<p><i>prov_name</i></p>
<p>Tracepoint provider name. This must be the same as the tracepoint provider name used in a previous field definition.</p>
<p>The <b>_nowrite</b> versions omit themselves from the recorded trace, but are otherwise identical. Their primary purpose is to make some of the event context available to the event filters without having to commit the data to sub-buffers. See <b><a href="/docs/linux/man/1-lttng-enable-event/">lttng-enable-event</a></b>(1) to learn more about dynamic event filtering.</p>
<p>See the <i>EXAMPLE</i> section below for a complete example.</p> <h3><b>LTTNG_UST_TRACEPOINT_ENUM()</b> usage</h3>
<p>An enumeration field is a list of mappings between an integers, or a range of integers, and strings (sometimes called <i>labels</i> or <i>enumerators</i>). Enumeration fields can be used to have a more compact trace when the possible values for a field are limited.</p>
<p>An enumeration field is defined with the <b>LTTNG_UST_TRACEPOINT_ENUM()</b> macro:</p>
 <pre>LTTNG_UST_TRACEPOINT_ENUM(
    /* Tracepoint provider name */
    my_provider,
    /* Enumeration name (unique in the whole tracepoint provider) */
    my_enum,
    /* Enumeration mappings */
    LTTNG_UST_TP_ENUM_VALUES(
        ...
    )
)</pre> <p><b>LTTNG_UST_TP_ENUM_VALUES()</b> contains a list of enumeration mappings, NOT separated by commas. Two macros can be used in the <b>LTTNG_UST_TP_ENUM_VALUES()</b>: <b>lttng_ust_field_enum_value()</b> and <b>lttng_ust_field_enum_range()</b>.</p>
<p><b>lttng_ust_field_enum_value()</b> is a single value mapping:</p>
 <pre><b>lttng_ust_field_enum_value</b>(<i>label</i>, <i>value</i>)</pre> <p>This macro maps the given <i>label</i> string to the value <i>value</i>.</p>
<p><b>lttng_ust_field_enum_range()</b> is a range mapping:</p>
 <pre><b>lttng_ust_field_enum_range</b>(<i>label</i>, <i>start</i>, <i>end</i>)</pre> <p>This macro maps the given <i>label</i> string to the range of integers from <i>start</i> to <i>end</i>, inclusively. Range mappings may overlap, but the behaviour is implementation-defined: each trace reader handles overlapping ranges as it wishes.</p>
<p>See the <i>EXAMPLE</i> section below for a complete example.</p> <h3><b>LTTNG_UST_TRACEPOINT_EVENT_CLASS()</b> usage</h3>
<p>A <b>tracepoint class</b> is a class of tracepoints sharing the same field types and names. A tracepoint instance is one instance of such a declared tracepoint class, with its own event name.</p>
<p>LTTng-UST creates one event serialization function per tracepoint class. Using <b>LTTNG_UST_TRACEPOINT_EVENT()</b> creates one tracepoint class per tracepoint definition, whereas using <b>LTTNG_UST_TRACEPOINT_EVENT_CLASS()</b> and <b>LTTNG_UST_TRACEPOINT_EVENT_INSTANCE()</b> creates one tracepoint class, and one or more tracepoint instances of this class. In other words, many tracepoints can reuse the same serialization code. Reusing the same code, when possible, can reduce cache pollution, thus improve performance.</p>
<p>The <b>LTTNG_UST_TRACEPOINT_EVENT_CLASS()</b> macro accepts the same parameters as the <b>LTTNG_UST_TRACEPOINT_EVENT()</b> macro, except that instead of an event name, its second parameter is the <i>tracepoint class name</i>:</p>
 <pre>#define LTTNG_UST_TRACEPOINT_PROVIDER my_provider
/* ... */
LTTNG_UST_TRACEPOINT_EVENT_CLASS(
    /* Tracepoint class provider name */
    my_provider,
    /* Tracepoint class name */
    my_tracepoint_class,
    /* List of tracepoint arguments (input) */
    LTTNG_UST_TP_ARGS(
        ...
    ),
    /* List of fields of eventual event (output) */
    LTTNG_UST_TP_FIELDS(
        ...
    )
)</pre> <p>Once the tracepoint class is defined, you can create as many tracepoint instances as needed:</p>
 <pre>#define LTTNG_UST_TRACEPOINT_PROVIDER natality
/* ... */
LTTNG_UST_TRACEPOINT_EVENT_INSTANCE(
    /* Name of the tracepoint class provider */
    my_provider,
    /* Tracepoint class name */
    my_tracepoint_class,
    /* Name of the local (instance) tracepoint provider */
    natality,
    /* Tracepoint/event name */
    my_tracepoint,
    /* List of tracepoint arguments (input) */
    LTTNG_UST_TP_ARGS(
        ...
    )
)</pre> <p>As you can see, the <b>LTTNG_UST_TRACEPOINT_EVENT_INSTANCE()</b> does not contain the <b>LTTNG_UST_TP_FIELDS()</b> macro, because they are defined at the <b>LTTNG_UST_TRACEPOINT_EVENT_CLASS()</b> level.</p>
<p>Note that the <b>LTTNG_UST_TRACEPOINT_EVENT_INSTANCE()</b> macro requires two provider names:</p>

<p>•The name of the tracepoint class provider (<b>my_provider</b> in the example above).</p><p>This is the same as the first argument of the <b>LTTNG_UST_TRACEPOINT_EVENT_CLASS()</b> expansion to refer to.</p> 
<p>•The name of the local, or instance, provider (<b>natality</b> in the example above).</p><p>This is the provider name which becomes the prefix part of the name of the events which such a tracepoint creates.</p> <p>The two provider names may be different if the tracepoint class and the tracepoint instance macros are in two different translation units.</p>
<p>See the <i>EXAMPLE</i> section below for a complete example.</p> <h3><b>LTTNG_UST_TRACEPOINT_LOGLEVEL()</b> usage</h3>
<p>Optionally, a <b>log level</b> can be assigned to a defined tracepoint. Assigning different levels of severity to tracepoints can be useful: when controlling tracing sessions, you can choose to only enable events falling into a specific log level range using the <b>--loglevel</b> and <b>--loglevel-only</b> options of the <b><a href="/docs/linux/man/1-lttng-enable-event/">lttng-enable-event</a></b>(1) command.</p>
<p>Log levels are assigned to tracepoints that are already defined using the <b>LTTNG_UST_TRACEPOINT_LOGLEVEL()</b> macro. The latter must be used after having used <b>LTTNG_UST_TRACEPOINT_EVENT()</b> or <b>LTTNG_UST_TRACEPOINT_EVENT_INSTANCE()</b> for a given tracepoint. The <b>LTTNG_UST_TRACEPOINT_LOGLEVEL()</b> macro is used as follows:</p>
 <pre>LTTNG_UST_TRACEPOINT_LOGLEVEL(
    /* Tracepoint provider name */
    my_provider,
    /* Tracepoint/event name */
    my_tracepoint,
    /* Log level */
    LTTNG_UST_TRACEPOINT_LOGLEVEL_INFO
)</pre> <p>The available log level definitions are:</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_EMERG</b></p>
<p>System is unusable.</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_ALERT</b></p>
<p>Action must be taken immediately.</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_CRIT</b></p>
<p>Critical conditions.</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_ERR</b></p>
<p>Error conditions.</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_WARNING</b></p>
<p>Warning conditions.</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_NOTICE</b></p>
<p>Normal, but significant, condition.</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_INFO</b></p>
<p>Informational message.</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_DEBUG_SYSTEM</b></p>
<p>Debug information with system-level scope (set of programs).</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_DEBUG_PROGRAM</b></p>
<p>Debug information with program-level scope (set of processes).</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_DEBUG_PROCESS</b></p>
<p>Debug information with process-level scope (set of modules).</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_DEBUG_MODULE</b></p>
<p>Debug information with module (executable/library) scope (set of units).</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_DEBUG_UNIT</b></p>
<p>Debug information with compilation unit scope (set of functions).</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_DEBUG_FUNCTION</b></p>
<p>Debug information with function-level scope.</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_DEBUG_LINE</b></p>
<p>Debug information with line-level scope (default log level).</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_DEBUG</b></p>
<p>Debug-level message.</p>
<p>See the <i>EXAMPLE</i> section below for a complete example.</p> <h3>Instrumenting your application</h3>
<p>Once the tracepoint provider is created (see the <i>Creating a tracepoint provider</i> section above), you can instrument your application with the defined tracepoints thanks to the <b>lttng_ust_tracepoint()</b> macro:</p>
 <pre>#define <b>lttng_ust_tracepoint</b>(<i>prov_name</i>, <i>t_name</i>, ...)</pre> <p>With:</p>
<p><i>prov_name</i></p>
<p>Tracepoint provider name.</p>
<p><i>t_name</i></p>
<p>Tracepoint/event name.</p>
<p><b>...</b></p>
<p>Tracepoint arguments, if any.</p>
<p>Make sure to include the tracepoint provider header file anywhere you use <b>lttng_ust_tracepoint()</b> for this provider.</p>

<p><br/>
<b>Note</b></p><p>Even though LTTng-UST supports <b>lttng_ust_tracepoint()</b> call site duplicates having the same provider and tracepoint names, it is recommended to use a provider/tracepoint name pair only once within the application source code to help map events back to their call sites when analyzing the trace.</p>
 <p>Sometimes, arguments to the tracepoint are expensive to compute (take call stack, for example). To avoid the computation when the tracepoint is disabled, you can use the <b>lttng_ust_tracepoint_enabled()</b> and <b>lttng_ust_do_tracepoint()</b> macros:</p>
 <pre>#define <b>lttng_ust_tracepoint_enabled</b>(<i>prov_name</i>, <i>t_name</i>)
#define <b>lttng_ust_do_tracepoint</b>(<i>prov_name</i>, <i>t_name</i>, ...)</pre> <p><b>lttng_ust_tracepoint_enabled()</b> returns a non-zero value if the tracepoint named <i>t_name</i> from the provider named <i>prov_name</i> is enabled at run time.</p>
<p><b>lttng_ust_do_tracepoint()</b> is like <b>lttng_ust_tracepoint()</b>, except that it doesn’t check if the tracepoint is enabled. Using <b>lttng_ust_tracepoint()</b> with <b>lttng_ust_tracepoint_enabled()</b> is dangerous since <b>lttng_ust_tracepoint()</b> also contains the <b>lttng_ust_tracepoint_enabled()</b> check, thus a race condition is possible in this situation:</p>
 <pre>if (lttng_ust_tracepoint_enabled(my_provider, my_tracepoint)) {
    stuff = prepare_stuff();
}
lttng_ust_tracepoint(my_provider, my_tracepoint, stuff);</pre> <p>If the tracepoint is enabled after the condition, then <b>stuff</b> is not prepared: the emitted event will either contain wrong data, or the whole application could crash (segmentation fault, for example).</p>

<p><br/>
<b>Note</b></p><p>Neither <b>lttng_ust_tracepoint_enabled()</b> nor <b>lttng_ust_do_tracepoint()</b> have a <b>STAP_PROBEV()</b> call, so if you need it, you should emit this call yourself.</p>
 <h3>Tracing C/C++ constructors and destructors</h3>
<p>If one of the following is true:</p>

<p>•You compile your C++ application with GCC ≤ 4.8.</p>

<p>•You compile your C/C++ application with a C++ compiler and define <b>LTTNG_UST_ALLOCATE_COMPOUND_LITERAL_ON_HEAP</b>.</p>
<p>Then LTTng won’t trace:</p>

<p>•C constructors and destructors in the application itself or in statically linked archives.</p>

<p>•Some C++ constructors and destructors in the application itself or in statically linked archives.</p><p>In this case, which exact C++ constructors and destructors won’t be traced depends on the initialization order within each translation unit and across the entire program when all translation units are linked together.</p> <h3>Statically linking the tracepoint provider</h3>
<p>With the static linking method, compiled tracepoint providers are copied into the target application.</p>
<p>Define <b>LTTNG_UST_TRACEPOINT_DEFINE</b> definition below the <b>LTTNG_UST_TRACEPOINT_CREATE_PROBES</b> definition in the tracepoint provider source:</p>
 <pre>#define LTTNG_UST_TRACEPOINT_CREATE_PROBES
#define LTTNG_UST_TRACEPOINT_DEFINE
#include &quot;tp.h&quot;</pre> <p>Create the tracepoint provider object file:</p>
 <pre>$ cc -c -I. tp.c</pre> 

<p><br/>
<b>Note</b></p><p>Although an application instrumented with LTTng-UST tracepoints can be compiled with a C++ compiler, tracepoint probes should be compiled with a C compiler.</p>
 <p>At this point, you <i>can</i> archive this tracepoint provider object file, possibly with other object files of your application or with other tracepoint provider object files, as a static library:</p>
 <pre>$ ar rc tp.a tp.o</pre> <p>Using a static library does have the advantage of centralising the tracepoint providers objects so they can be shared between multiple applications. This way, when the tracepoint provider is modified, the source code changes don’t have to be patched into the source code tree of each application. The applications need to be relinked after each change, but need not to be otherwise recompiled (unless the API of the tracepoint provider changes).</p>
<p>Then, link your application with this object file (or with the static library containing it) and with <b>liblttng-ust</b> and <b>libdl</b> (<b>libc</b> on a BSD system):</p>
 <pre>$ cc -o app tp.o app.o -llttng-ust -ldl</pre> <h3>Dynamically loading the tracepoint provider</h3>
<p>The second approach to package the tracepoint provider is to use the dynamic loader: the library and its member functions are explicitly sought, loaded at run time.</p>
<p>In this scenario, the tracepoint provider is compiled as a shared object.</p>
<p>The process to create the tracepoint provider shared object is pretty much the same as the <i>static linking method</i>, except that:</p>

<p>•Since the tracepoint provider is not part of the application, <b>LTTNG_UST_TRACEPOINT_DEFINE</b> must be defined, for each tracepoint provider, in exactly one source file of the <i>application</i></p>

<p>•<b>LTTNG_UST_TRACEPOINT_PROBE_DYNAMIC_LINKAGE</b> must be defined next to <b>LTTNG_UST_TRACEPOINT_DEFINE</b></p>
<p>Regarding <b>LTTNG_UST_TRACEPOINT_DEFINE</b> and <b>LTTNG_UST_TRACEPOINT_PROBE_DYNAMIC_LINKAGE</b>, the recommended practice is to use a separate C source file in your application to define them, then include the tracepoint provider header files afterwards. For example, as <b>tp-define.c</b>:</p>
 <pre>#define LTTNG_UST_TRACEPOINT_DEFINE
#define LTTNG_UST_TRACEPOINT_PROBE_DYNAMIC_LINKAGE
#include &quot;tp.h&quot;</pre> <p>The tracepoint provider object file used to create the shared library is built like it is using the static linking method, but with the <b>-fpic</b> option:</p>
 <pre>$ cc -c -fpic -I. tp.c</pre> <p>It is then linked as a shared library like this:</p>
 <pre>$ cc -shared -Wl,--no-as-needed -o tp.so tp.o -llttng-ust</pre> <p>This tracepoint provider shared object isn’t linked with the user application: it must be loaded manually. This is why the application is built with no mention of this tracepoint provider, but still needs libdl:</p>
 <pre>$ cc -o app app.o tp-define.o -ldl</pre> <p>There are two ways to dynamically load the tracepoint provider shared object:</p>

<p>•Load it manually from the application using <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3)</p>

<p>•Make the dynamic loader load it with the <b>LD_PRELOAD</b> environment variable (see <b><a href="/docs/linux/man/8-ld-so/">ld.so</a></b>(8))</p>
<p>If the application does not dynamically load the tracepoint provider shared object using one of the methods above, tracing is disabled for this application, and the events are not listed in the output of <b><a href="/docs/linux/man/1-lttng-list/">lttng-list</a></b>(1).</p>
<p>Note that it is not safe to use <b><a href="/docs/linux/man/3-dlclose/">dlclose</a></b>(3) on a tracepoint provider shared object that is being actively used for tracing, due to a lack of reference counting from LTTng-UST to the shared object.</p>
<p>For example, statically linking a tracepoint provider to a shared object which is to be dynamically loaded by an application (a plugin, for example) is not safe: the shared object, which contains the tracepoint provider, could be dynamically closed (<b><a href="/docs/linux/man/3-dlclose/">dlclose</a></b>(3)) at any time by the application.</p>
<p>To instrument a shared object, either:</p>

<p>•Statically link the tracepoint provider to the application, or</p>

<p>•Build the tracepoint provider as a shared object (following the procedure shown in this section), and preload it when tracing is needed using the <b>LD_PRELOAD</b> environment variable.</p> <h3>Using LTTng-UST with daemons</h3>
<p>Some extra care is needed when using <b>liblttng-ust</b> with daemon applications that call <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), or BSD’s <b><a href="/docs/linux/man/2-rfork/">rfork</a></b>(2) without a following <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3) family system call. The library <b>liblttng-ust-fork.so</b> needs to be preloaded before starting the application with the <b>LD_PRELOAD</b> environment variable (see <b><a href="/docs/linux/man/8-ld-so/">ld.so</a></b>(8)).</p>
<p>To use <b>liblttng-ust</b> with a daemon application which closes file descriptors that were not opened by it, preload the <b>liblttng-ust-fd.so</b> library before you start the application. Typical use cases include daemons closing all file descriptors after <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), and buggy applications doing “double-closes”.</p> <h3>Context information</h3>
<p>Context information can be prepended by the LTTng-UST tracer before each event, or before specific events.</p>
<p>Context fields can be added to specific channels using <b><a href="/docs/linux/man/1-lttng-add-context/">lttng-add-context</a></b>(1).</p>
<p>The following context fields are supported by LTTng-UST:</p>
<p>General context fields</p> <p><b>cpu_id</b></p>
<p>CPU ID.</p>
<p><br/>
<b>Note</b>
<br/>
With the default per-CPU buffer allocation policy (see <b><a href="/docs/linux/man/1-lttng-enable-channel/">lttng-enable-channel</a></b>(1)), this context field is always enabled, and it cannot be added with <b><a href="/docs/linux/man/1-lttng-add-context/">lttng-add-context</a></b>(1): its main purpose is to be used for dynamic event filtering. See <b><a href="/docs/linux/man/1-lttng-enable-event/">lttng-enable-event</a></b>(1) for more information about event filtering.</p> <p><b>ip</b></p>
<p>Instruction pointer: enables recording the exact address from which an event was emitted. This context field can be used to reverse-lookup the source location that caused the event to be emitted.</p>
<p><b>pthread_id</b></p>
<p>POSIX thread identifier.</p><p>Can be used on architectures where <b>pthread_t</b> maps nicely to an <b>unsigned long</b> type.</p> <p>Process context fields</p> <p><b>procname</b></p>
<p>Thread name, as set by <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3) or <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2). It is recommended that programs set their thread name with <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2) before hitting the first tracepoint for that thread.</p>
<p><b>vpid</b></p>
<p>Virtual process ID: process ID as seen from the point of view of the current process ID namespace (see <b><a href="/docs/linux/man/7-pid_namespaces/">pid_namespaces</a></b>(7)).</p>
<p><b>vtid</b></p>
<p>Virtual thread ID: thread ID as seen from the point of view of the current process ID namespace (see <b><a href="/docs/linux/man/7-pid_namespaces/">pid_namespaces</a></b>(7)).</p> <p>perf context fields</p> <p><b>perf:thread:COUNTER</b></p>
<p>perf counter named <i>COUNTER</i>. Use <b>lttng add-context --list</b> to list the available perf counters.</p><p>Only available on IA-32 and x86-64 architectures.</p> <p><b>perf:thread:raw:rN:NAME</b></p>
<p>perf counter with raw ID <i>N</i> and custom name <i>NAME</i>. See <b><a href="/docs/linux/man/1-lttng-add-context/">lttng-add-context</a></b>(1) for more details.</p> <p>Namespace context fields (see <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7))</p> <p><b>cgroup_ns</b></p>
<p>Inode number of the current control group namespace (see <b><a href="/docs/linux/man/7-cgroup_namespaces/">cgroup_namespaces</a></b>(7)) in the proc file system.</p>
<p><b>ipc_ns</b></p>
<p>Inode number of the current IPC namespace (see <b><a href="/docs/linux/man/7-ipc_namespaces/">ipc_namespaces</a></b>(7)) in the proc file system.</p>
<p><b>mnt_ns</b></p>
<p>Inode number of the current mount point namespace (see <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7)) in the proc file system.</p>
<p><b>net_ns</b></p>
<p>Inode number of the current network namespace (see <b><a href="/docs/linux/man/7-network_namespaces/">network_namespaces</a></b>(7)) in the proc file system.</p>
<p><b>pid_ns</b></p>
<p>Inode number of the current process ID namespace (see <b><a href="/docs/linux/man/7-pid_namespaces/">pid_namespaces</a></b>(7)) in the proc file system.</p>
<p><b>time_ns</b></p>
<p>Inode number of the current clock namespace (see <b><a href="/docs/linux/man/7-time_namespaces/">time_namespaces</a></b>(7)) in the proc file system.</p>
<p><b>user_ns</b></p>
<p>Inode number of the current user namespace (see <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7)) in the proc file system.</p>
<p><b>uts_ns</b></p>
<p>Inode number of the current UTS namespace (see <b><a href="/docs/linux/man/7-uts_namespaces/">uts_namespaces</a></b>(7)) in the proc file system.</p> <p>Credential context fields (see <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7))</p> <p><b>vuid</b></p>
<p>Virtual real user ID: real user ID as seen from the point of view of the current user namespace (see <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7)).</p>
<p><b>vgid</b></p>
<p>Virtual real group ID: real group ID as seen from the point of view of the current user namespace (see <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7)).</p>
<p><b>veuid</b></p>
<p>Virtual effective user ID: effective user ID as seen from the point of view of the current user namespace (see <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7)).</p>
<p><b>vegid</b></p>
<p>Virtual effective group ID: effective group ID as seen from the point of view of the current user namespace (see <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7)).</p>
<p><b>vsuid</b></p>
<p>Virtual saved set-user ID: saved set-user ID as seen from the point of view of the current user namespace (see <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7)).</p>
<p><b>vsgid</b></p>
<p>Virtual saved set-group ID: saved set-group ID as seen from the point of view of the current user namespace (see <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7)).</p> <h3>LTTng-UST state dump</h3>
<p>If an application that uses <b>liblttng-ust</b> becomes part of a tracing session, information about its currently loaded shared objects, their build IDs, and their debug link information are emitted as events by the tracer.</p>
<p>The following LTTng-UST state dump events exist and must be enabled to record application state dumps. Note that, during the state dump phase, LTTng-UST can also emit <i>shared library load/unload</i> events (see <i>Shared library load/unload tracking</i> below).</p>
<p><b>lttng_ust_statedump:start</b></p>
<p>Emitted when the state dump begins.</p><p>This event has no fields.</p> <p><b>lttng_ust_statedump:end</b></p>
<p>Emitted when the state dump ends. Once this event is emitted, it is guaranteed that, for a given process, the state dump is complete.</p><p>This event has no fields.</p> <p><b>lttng_ust_statedump:bin_info</b></p>
<p>Emitted when information about a currently loaded executable or shared object is found.</p><p>Fields:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Field name</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;"><b>baddr</b></td> <td style="vertical-align: top;">Base address of loaded executable.</td> </tr> <tr> <td style="vertical-align: top;"><b>memsz</b></td> <td style="vertical-align: top;">Size of loaded executable in memory.</td> </tr> <tr> <td style="vertical-align: top;"><b>path</b></td> <td style="vertical-align: top;">Path to loaded executable file.</td> </tr> <tr> <td style="vertical-align: top;"><b>is_pic</b></td> <td style="vertical-align: top;">Whether or not the executable is position-independent code.</td> </tr> <tr> <td style="vertical-align: top;"><b>has_build_id</b></td> <td style="vertical-align: top;">Whether or not the executable has a build ID. If this field is 1, you can expect that an <b>lttng_ust_statedump:build_id</b> event record follows this one (not necessarily immediately after).</td> </tr> <tr> <td style="vertical-align: top;"><b>has_debug_link</b></td> <td style="vertical-align: top;">Whether or not the executable has debug link information. If this field is 1, you can expect that an <b>lttng_ust_statedump:debug_link</b> event record follows this one (not necessarily immediately after).</td> </tr>
</table>
 <p><b>lttng_ust_statedump:build_id</b></p>
<p>Emitted when a build ID is found in a currently loaded shared library. See Debugging Information in Separate Files &lt;https://sourceware.org/gdb/onlinedocs/gdb/Separate-Debug-Files.html&gt; for more information about build IDs.</p><p>Fields:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Field name</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;"><b>baddr</b></td> <td style="vertical-align: top;">Base address of loaded library.</td> </tr> <tr> <td style="vertical-align: top;"><b>build_id</b></td> <td style="vertical-align: top;">Build ID.</td> </tr>
</table>
 <p><b>lttng_ust_statedump:debug_link</b></p>
<p>Emitted when debug link information is found in a currently loaded shared library. See Debugging Information in Separate Files &lt;https://sourceware.org/gdb/onlinedocs/gdb/Separate-Debug-Files.html&gt; for more information about debug links.</p><p>Fields:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Field name</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;"><b>baddr</b></td> <td style="vertical-align: top;">Base address of loaded library.</td> </tr> <tr> <td style="vertical-align: top;"><b>crc</b></td> <td style="vertical-align: top;">CRC of debug link file.</td> </tr> <tr> <td style="vertical-align: top;"><b>filename</b></td> <td style="vertical-align: top;">Debug link file name.</td> </tr>
</table>
 <p><b>lttng_ust_statedump:procname</b></p>
<p>The process procname at process start.</p><p>Fields:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Field name</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;"><b>procname</b></td> <td style="vertical-align: top;">The process name.</td> </tr>
</table>
 <h3>Shared library load/unload tracking</h3>
<p>The <i>LTTng-UST state dump</i> and the LTTng-UST helper library to instrument the dynamic linker (see <b>liblttng-ust-dl</b>(3)) can emit <b>shared library load/unload tracking</b> events.</p>
<p>The following shared library load/unload tracking events exist and must be enabled to track the loading and unloading of shared libraries:</p>
<p><b>lttng_ust_lib:load</b></p>
<p>Emitted when a shared library (shared object) is loaded.</p><p>Fields:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Field name</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;"><b>baddr</b></td> <td style="vertical-align: top;">Base address of loaded library.</td> </tr> <tr> <td style="vertical-align: top;"><b>memsz</b></td> <td style="vertical-align: top;">Size of loaded library in memory.</td> </tr> <tr> <td style="vertical-align: top;"><b>path</b></td> <td style="vertical-align: top;">Path to loaded library file.</td> </tr> <tr> <td style="vertical-align: top;"><b>has_build_id</b></td> <td style="vertical-align: top;">Whether or not the library has a build ID. If this field is 1, you can expect that an <b>lttng_ust_lib:build_id</b> event record follows this one (not necessarily immediately after).</td> </tr> <tr> <td style="vertical-align: top;"><b>has_debug_link</b></td> <td style="vertical-align: top;">Whether or not the library has debug link information. If this field is 1, you can expect that an <b>lttng_ust_lib:debug_link</b> event record follows this one (not necessarily immediately after).</td> </tr>
</table>
 <p><b>lttng_ust_lib:unload</b></p>
<p>Emitted when a shared library (shared object) is unloaded.</p><p>Fields:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Field name</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;"><b>baddr</b></td> <td style="vertical-align: top;">Base address of unloaded library.</td> </tr>
</table>
 <p><b>lttng_ust_lib:build_id</b></p>
<p>Emitted when a build ID is found in a loaded shared library (shared object). See Debugging Information in Separate Files &lt;https://sourceware.org/gdb/onlinedocs/gdb/Separate-Debug-Files.html&gt; for more information about build IDs.</p><p>Fields:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Field name</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;"><b>baddr</b></td> <td style="vertical-align: top;">Base address of loaded library.</td> </tr> <tr> <td style="vertical-align: top;"><b>build_id</b></td> <td style="vertical-align: top;">Build ID.</td> </tr>
</table>
 <p><b>lttng_ust_lib:debug_link</b></p>
<p>Emitted when debug link information is found in a loaded shared library (shared object). See Debugging Information in Separate Files &lt;https://sourceware.org/gdb/onlinedocs/gdb/Separate-Debug-Files.html&gt; for more information about debug links.</p><p>Fields:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Field name</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;"><b>baddr</b></td> <td style="vertical-align: top;">Base address of loaded library.</td> </tr> <tr> <td style="vertical-align: top;"><b>crc</b></td> <td style="vertical-align: top;">CRC of debug link file.</td> </tr> <tr> <td style="vertical-align: top;"><b>filename</b></td> <td style="vertical-align: top;">Debug link file name.</td> </tr>
</table>
 <h3>Detect if LTTng-UST is loaded</h3>
<p>To detect if <b>liblttng-ust</b> is loaded from an application:</p>

<p>1.Define the <b>lttng_ust_loaded</b> weak symbol globally:</p> <pre>int lttng_ust_loaded __attribute__((weak));</pre> <p>This weak symbol is set by the constructor of <b>liblttng-ust</b>.</p> 
<p>2.Test <b>lttng_ust_loaded</b> where needed:</p> <pre>/* ... */
if (lttng_ust_loaded) {
    /* LTTng-UST is loaded */
} else {
    /* LTTng-UST is NOT loaded */
}
/* ... */</pre> <h2>EXAMPLE</h2>
<p><br/>
<b>Note</b></p><p>A few examples are available in the <b>doc/examples</b> &lt;https://github.com/lttng/lttng-ust/tree/stable-2.15/doc/examples&gt; directory of LTTng-UST’s source tree.</p>
 <p>This example shows all the features documented in the previous sections. The <i>static linking</i> method is chosen here to link the application with the tracepoint provider.</p>
<p>You can compile the source files and link them together statically like this:</p>
 <pre>$ cc -c -I. tp.c
$ cc -c app.c
$ cc -o app tp.o app.o -llttng-ust -ldl</pre> <p>Using the <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) tool, create an LTTng tracing session, enable all the events of this tracepoint provider, and start tracing:</p>
 <pre>$ lttng create my-session
$ lttng enable-event --userspace 'my_provider:*'
$ lttng start</pre> <p>You may also enable specific events:</p>
 <pre>$ lttng enable-event --userspace my_provider:big_event
$ lttng enable-event --userspace my_provider:event_instance2</pre> <p>Run the application:</p>
 <pre>$ ./app some arguments</pre> <p>Stop the current tracing session and inspect the recorded events:</p>
 <pre>$ lttng stop
$ lttng view</pre> <h3>Tracepoint provider header file</h3>
<p><b>tp.h</b>:</p>
 <pre>#undef LTTNG_UST_TRACEPOINT_PROVIDER
#define LTTNG_UST_TRACEPOINT_PROVIDER my_provider
#undef LTTNG_USTTRACEPOINT_INCLUDE
#define LTTNG_USTTRACEPOINT_INCLUDE &quot;./tp.h&quot;
#if !defined(_TP_H) || \
    defined(LTTNG_UST_TRACEPOINT_HEADER_MULTI_READ)
#define _TP_H
#include &lt;lttng/tracepoint.h&gt;
#include &lt;stdio.h&gt;
#include &quot;app.h&quot;
LTTNG_UST_TRACEPOINT_EVENT(
    my_provider,
    simple_event,
    LTTNG_UST_TP_ARGS(
        int, my_integer_arg,
        const char *, my_string_arg
    ),
    LTTNG_UST_TP_FIELDS(
        lttng_ust_field_string(argc, my_string_arg)
        lttng_ust_field_integer(int, argv, my_integer_arg)
    )
)
LTTNG_UST_TRACEPOINT_ENUM(
    my_provider,
    my_enum,
    LTTNG_UST_TP_ENUM_VALUES(
        lttng_ust_field_enum_value(&quot;ZERO&quot;, 0)
        lttng_ust_field_enum_value(&quot;ONE&quot;, 1)
        lttng_ust_field_enum_value(&quot;TWO&quot;, 2)
        lttng_ust_field_enum_range(&quot;A RANGE&quot;, 52, 125)
        lttng_ust_field_enum_value(&quot;ONE THOUSAND&quot;, 1000)
    )
)
LTTNG_UST_TRACEPOINT_EVENT(
    my_provider,
    big_event,
    LTTNG_UST_TP_ARGS(
        int, my_integer_arg,
        const char *, my_string_arg,
        FILE *, stream,
        double, flt_arg,
        int *, array_arg
    ),
    LTTNG_UST_TP_FIELDS(
        lttng_ust_field_integer(int, int_field1, my_integer_arg * 2)
        lttng_ust_field_integer_hex(long int, stream_pos,
                                    ftell(stream))
        lttng_ust_field_float(double, float_field, flt_arg)
        lttng_ust_field_string(string_field, my_string_arg)
        lttng_ust_field_array(int, array_field, array_arg, 7)
        lttng_ust_field_array_text(char, array_text_field,
                                   array_arg, 5)
        lttng_ust_field_sequence(int, seq_field, array_arg, unsigned int,
                                 my_integer_arg / 10)
        lttng_ust_field_sequence_text(char, seq_text_field,
                                      array_arg, unsigned int,
                                      my_integer_arg / 5)
        lttng_ust_field_enum(my_provider, my_enum, int,
                             enum_field, array_arg[1])
    )
)
LTTNG_UST_TRACEPOINT_LOGLEVEL(my_provider, big_event,
                              LTTNG_UST_TRACEPOINT_LOGLEVEL_WARNING)
LTTNG_UST_TRACEPOINT_EVENT_CLASS(
    my_provider,
    my_tracepoint_class,
    LTTNG_UST_TP_ARGS(
        int, my_integer_arg,
        struct app_struct *, app_struct_arg
    ),
    LTTNG_UST_TP_FIELDS(
        lttng_ust_field_integer(int, a, my_integer_arg)
        lttng_ust_field_integer(unsigned long, b, app_struct_arg-&gt;b)
        lttng_ust_field_string(c, app_struct_arg-&gt;c)
    )
)
LTTNG_UST_TRACEPOINT_EVENT_INSTANCE(
    my_provider,
    my_tracepoint_class,
    my_provider,
    event_instance1,
    LTTNG_UST_TP_ARGS(
        int, my_integer_arg,
        struct app_struct *, app_struct_arg
    )
)
LTTNG_UST_TRACEPOINT_EVENT_INSTANCE(
    my_provider,
    my_tracepoint_class,
    my_provider,
    event_instance2,
    LTTNG_UST_TP_ARGS(
        int, my_integer_arg,
        struct app_struct *, app_struct_arg
    )
)
LTTNG_UST_TRACEPOINT_LOGLEVEL(my_provider, event_instance2,
                              LTTNG_UST_TRACEPOINT_LOGLEVEL_INFO)
LTTNG_UST_TRACEPOINT_EVENT_INSTANCE(
    my_provider,
    my_tracepoint_class,
    my_provider,
    event_instance3,
    LTTNG_UST_TP_ARGS(
        int, my_integer_arg,
        struct app_struct *, app_struct_arg
    )
)
#endif /* _TP_H */
#include &lt;lttng/tracepoint-event.h&gt;</pre> <h3>Tracepoint provider source file</h3>
<p><b>tp.c</b>:</p>
 <pre>#define LTTNG_UST_TRACEPOINT_CREATE_PROBES
#define LTTNG_UST_TRACEPOINT_DEFINE
#include &quot;tp.h&quot;</pre> <h3>Application header file</h3>
<p><b>app.h</b>:</p>
 <pre>#ifndef _APP_H
#define _APP_H
struct app_struct {
    unsigned long b;
    const char *c;
    double d;
};
#endif /* _APP_H */</pre> <h3>Application source file</h3>
<p><b>app.c</b>:</p>
 <pre>#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;
#include &quot;tp.h&quot;
#include &quot;app.h&quot;
static int array_of_ints[] = {
    100, -35, 1, 23, 14, -6, 28, 1001, -3000,
};
int main(int argc, char* argv[])
{
    FILE *stream;
    struct app_struct app_struct;
    lttng_ust_tracepoint(my_provider, simple_event, argc, argv[0]);
    stream = fopen(&quot;/tmp/app.txt&quot;, &quot;w&quot;);
    if (!stream) {
        fprintf(stderr,
                &quot;Error: Cannot open /tmp/app.txt for writing\n&quot;);
        return EXIT_FAILURE;
    }
    if (fprintf(stream, &quot;0123456789&quot;) != 10) {
        fclose(stream);
        fprintf(stderr, &quot;Error: Cannot write to /tmp/app.txt\n&quot;);
        return EXIT_FAILURE;
    }
    lttng_ust_tracepoint(my_provider, big_event, 35,
                         &quot;hello tracepoint&quot;, stream, -3.14,
                         array_of_ints);
    fclose(stream);
    app_struct.b = argc;
    app_struct.c = &quot;[the string]&quot;;
    lttng_ust_tracepoint(my_provider, event_instance1, 23,
                         &amp;app_struct);
    app_struct.b = argc * 5;
    app_struct.c = &quot;[other string]&quot;;
    lttng_ust_tracepoint(my_provider, event_instance2, 17,
                         &amp;app_struct);
    app_struct.b = 23;
    app_struct.c = &quot;nothing&quot;;
    lttng_ust_tracepoint(my_provider, event_instance3, -52,
                         &amp;app_struct);
    return EXIT_SUCCESS;
}</pre> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>LTTNG_HOME</b></p>
<p>Alternative user’s home directory. This variable is useful when the user running the instrumented application has a non-writable home directory. This path is where Unix sockets for communication with the per-user session daemon are located.</p>
<p><b>LTTNG_UST_ABORT_ON_CRITICAL</b></p>
<p>If set, abort the instrumented application on a critical error message.</p>
<p><b>LTTNG_UST_ALLOW_BLOCKING</b></p>
<p>If set, allow the application to retry event tracing when there’s no space left for the event record in the sub-buffer, therefore effectively blocking the application until space is made available or the configured timeout is reached.</p><p>To allow an application to block during tracing, you also need to specify a blocking timeout when you create a channel with the <b>--blocking-timeout</b> option of the <b><a href="/docs/linux/man/1-lttng-enable-channel/">lttng-enable-channel</a></b>(1) command.</p>
<p>This option can be useful in workloads generating very large trace data throughput, where blocking the application is an acceptable trade-off to prevent discarding event records.</p>

<p><br/>
<b>Warning</b>
<br/>
Setting this environment variable may significantly affect application timings.</p> <p><b>LTTNG_UST_APP_PATH</b></p>
<p>Path of the directory where to expect the LTTng session daemon to place the following files to receive instrumented application connection requests:</p>
<p>•The application registration Unix socket.</p>

<p>•The &quot;wait&quot; shared memory files to wake up instrumented applications that are waiting for a session daemon to start.</p>

<p>•The agent port file.</p><p>This file contains the TCP port the agents must connect to in order to enable LTTng tracing.</p> <p>This directory must exist when you start the application for LTTng tracing to be enabled.</p>
<p>When <b>LTTNG_UST_APP_PATH</b> is set, liblttng-ust:</p>

<p>•Only considers this path to connect to a session daemon.</p>

<p>•Won’t connect to root and/or user session daemons as usual.</p>
<p>See the corresponding <b>LTTNG_UST_CTL_PATH</b> environment variable of <b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8).</p> <p><b>LTTNG_UST_CLOCK_PLUGIN</b></p>
<p>Path to the shared object which acts as the clock override plugin. An example of such a plugin can be found in the LTTng-UST documentation under <b>examples/clock-override</b> &lt;https://github.com/lttng/lttng-ust/tree/stable-2.15/doc/examples/clock-override&gt;.</p>
<p><b>LTTNG_UST_DEBUG</b></p>
<p>If set, enable the debug and error output of <b>liblttng-ust</b>.</p>
<p><b>LTTNG_UST_GETCPU_PLUGIN</b></p>
<p>Path to the shared object which acts as the <b>getcpu()</b> override plugin. An example of such a plugin can be found in the LTTng-UST documentation under <b>examples/getcpu-override</b> &lt;https://github.com/lttng/lttng-ust/tree/stable-2.15/doc/examples/getcpu-override&gt;.</p>
<p><b>LTTNG_UST_MAP_POPULATE_POLICY</b></p>
<p>If set, override the policy used to populate shared memory pages within the application.</p><p>The possible values are:</p>
<p><b>none</b> (default)</p>
<p>Do not pre-populate any page: take minor faults on first access while tracing.</p>
<p><b>cpu_possible</b></p>
<p>Pre-populate pages for all possible CPUs in the system, as shown in <b>/sys/devices/system/cpu/possible</b>.</p> <p><b>LTTNG_UST_REGISTER_TIMEOUT</b></p>
<p>Waiting time for the <i>registration done</i> session daemon command before proceeding to execute the main program (milliseconds).</p><p>The value <b>0</b> means <i>do not wait</i>. The value <b>-1</b> means <i>wait forever</i>. Setting this environment variable to <b>0</b> is recommended for applications with time constraints on the process startup time.</p>
<p>Default: 3000.</p> <p><b>LTTNG_UST_WITHOUT_BADDR_STATEDUMP</b></p>
<p>If set, prevents <b>liblttng-ust</b> from performing a base address state dump (see the <i>LTTng-UST state dump</i> section above).</p>
<p><b>LTTNG_UST_WITHOUT_PROCNAME_STATEDUMP</b></p>
<p>If set, prevents <b>liblttng-ust</b> from performing a procname state dump (see the <i>LTTng-UST state dump</i> section above).</p> <h2>BUGS</h2>
<p>If you encounter any issue or usability problem, please report it on the LTTng bug tracker &lt;https://bugs.lttng.org/projects/lttng-ust&gt;.</p> <h2>RESOURCES</h2>
<p>•LTTng project website &lt;http://lttng.org&gt;</p>

<p>•LTTng documentation &lt;http://lttng.org/docs&gt;</p>

<p>•Git repositories &lt;http://git.lttng.org&gt;</p>

<p>•GitHub organization &lt;http://github.com/lttng&gt;</p>

<p>•Continuous integration &lt;http://ci.lttng.org/&gt;</p>

<p>•Mailing list &lt;http://lists.lttng.org&gt; for support and development: <b>lttng-dev@lists.lttng.org</b></p>

<p>•IRC channel &lt;irc://irc.oftc.net/lttng&gt;: <b>#lttng</b> on <b>irc.oftc.net</b></p> <h2>COPYRIGHTS</h2>
<p>This library is part of the LTTng-UST project.</p>
<p>This library is distributed under the GNU Lesser General Public License, version 2.1 &lt;http://www.gnu.org/licenses/old-licenses/lgpl-2.1.en.html&gt;. See the <b>COPYING</b> &lt;https://github.com/lttng/lttng-ust/blob/v2.15/COPYING&gt; file for more details.</p> <h2>THANKS</h2>
<p>Thanks to Ericsson for funding this work, providing real-life use cases, and testing.</p>
<p>Special thanks to Michel Dagenais and the DORSAL laboratory &lt;http://www.dorsal.polymtl.ca/&gt; at École Polytechnique de Montréal for the LTTng journey.</p> <h2>AUTHORS</h2>
<p>LTTng-UST was originally written by Mathieu Desnoyers, with additional contributions from various other people. It is currently maintained by Mathieu Desnoyers &lt;mailto:mathieu.desnoyers@efficios.com&gt;.</p> <h2>SEE ALSO</h2>
<p><b>lttng_ust_tracef</b>(3), <b>lttng_ust_tracelog</b>(3), <b><a href="/docs/linux/man/1-lttng-gen-tp/">lttng-gen-tp</a></b>(1), <b><a href="/docs/linux/man/3-lttng-ust-dl/">lttng-ust-dl</a></b>(3), <b><a href="/docs/linux/man/3-lttng-ust-cyg-profile/">lttng-ust-cyg-profile</a></b>(3), <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1), <b><a href="/docs/linux/man/1-lttng-enable-event/">lttng-enable-event</a></b>(1), <b><a href="/docs/linux/man/1-lttng-list/">lttng-list</a></b>(1), <b><a href="/docs/linux/man/1-lttng-add-context/">lttng-add-context</a></b>(1), <b><a href="/docs/linux/man/1-babeltrace/">babeltrace</a></b>(1), <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3), <b><a href="/docs/linux/man/8-ld-so/">ld.so</a></b>(8)</p>
