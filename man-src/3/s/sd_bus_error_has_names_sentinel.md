---
title: "sd_bus_error_has_names_sentinel(3)"
name: "sd_bus_error_has_names_sentinel"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_error_has_names_sentinel/"
description: "sd_bus_error, SD_BUS_ERROR_MAKE_CONST, SD_BUS_ERROR_NULL, sd_bus_error_free, sd_bus_error_set, sd_bus_error_setf, sd_bus_error_setfv, sd_bus_error_set_const, sd_bus_error_set_errno, sd_bus_error_set_errnof, sd_bus_error_set_errnofv, sd_bus_error_get_errno, sd_bus_error_copy, sd_bus_error_move, sd_bus_error_is_set, sd_bus_error_has_name, sd_bus_error_has_names_sentinel, sd_bus_error_has_names – sd-bus error handling"
---

<p>sd_bus_error, SD_BUS_ERROR_MAKE_CONST, SD_BUS_ERROR_NULL, sd_bus_error_free, sd_bus_error_set, sd_bus_error_setf, sd_bus_error_setfv, sd_bus_error_set_const, sd_bus_error_set_errno, sd_bus_error_set_errnof, sd_bus_error_set_errnofv, sd_bus_error_get_errno, sd_bus_error_copy, sd_bus_error_move, sd_bus_error_is_set, sd_bus_error_has_name, sd_bus_error_has_names_sentinel, sd_bus_error_has_names - sd-bus error handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
typedef struct {
        const char *name;
        const char *message;
        ...
} sd_bus_error;
SD_BUS_ERROR_MAKE_CONST(name, message)</code></pre><p>SD_BUS_ERROR_NULL</p><pre><code>void sd_bus_error_free(sd_bus_error *e);
int sd_bus_error_set(sd_bus_error *e, const char *name, const char *message);
int sd_bus_error_setf(sd_bus_error *e, const char *name, const char *format, ...);
int sd_bus_error_setfv(sd_bus_error *e, const char *name, const char *format, va_list ap);
int sd_bus_error_set_const(sd_bus_error *e, const char *name, const char *message);
int sd_bus_error_set_errno(sd_bus_error *e, int error);
int sd_bus_error_set_errnof(sd_bus_error *e, int error, const char *format, ...);
int sd_bus_error_set_errnofv(sd_bus_error *e, int error, const char *format, va_list ap);
int sd_bus_error_get_errno(const sd_bus_error *e);
int sd_bus_error_copy(sd_bus_error *dst, const sd_bus_error *e);
int sd_bus_error_move(sd_bus_error *dst, sd_bus_error *e);
int sd_bus_error_is_set(const sd_bus_error *e);
int sd_bus_error_has_name(const sd_bus_error *e, const char *name);
int sd_bus_error_has_names_sentinel(const sd_bus_error *e, ...);
#define sd_bus_error_has_names(e, ...) sd_bus_error_has_names_sentinel(e, ..., NULL)</code></pre><h2>DESCRIPTION</h2>
<p>The sd_bus_error structure carries information about a D-Bus error condition, or lack thereof. The functions described below may be used to set and query fields in this structure.</p>

<p>•The <i>name</i> field contains a short identifier of an error. It should follow the rules for error names described in the D-Bus specification, subsection <b>Valid D-Bus Names</b>[1]. A number of common, standardized error names are described in <b>sd-bus-errors</b>(3), but additional domain-specific errors may be defined by applications.</p>

<p>•The <i>message</i> field usually contains a human-readable string describing the details, but might be <b>NULL</b>.</p>
<p>An unset sd_bus_error structure should have both fields initialized to <b>NULL</b>, and signifies lack of an error, i.e. success. Assign <b>SD_BUS_ERROR_NULL</b> to the structure in order to initialize both fields to <b>NULL</b>. When no longer necessary, resources held by the sd_bus_error structure should be destroyed with <b>sd_bus_error_free()</b>.</p>
<p><b>sd_bus_error_set()</b> sets an error structure to the specified name and message strings. The strings will be copied into internal, newly allocated memory. It is essential to free the contents again when they are not required anymore (see above). Do not use this call on error structures that have already been set. If you intend to reuse an error structure, free the old data stored in it with <b>sd_bus_error_free()</b> first.</p>
<p><b>sd_bus_error_set()</b> will return an <i>errno</i>-like value (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)) determined from the specified error name <i>name</i>. If <i>name</i> is <b>NULL</b>, it is assumed that no error occurred, and <b>0</b> is returned. If <i>name</i> is nonnull, a negative value is always returned. If <i>e</i> is <b>NULL</b>, no error structure is initialized, but <i>name</i> is still converted into an <i>errno</i>-style value.</p>
<p>Various well-known D-Bus errors are converted to well-known <i>errno</i> counterparts, and the other ones to <b>-EIO</b>. See <b>sd-bus-errors</b>(3) for a list of well-known error names. Additional error mappings may be defined with <b>sd_bus_error_add_map</b>(3).</p>
<p><b>sd_bus_error_set()</b> is designed to be conveniently used in a <b>return</b> statement. If <i>message</i> is <b>NULL</b>, no message is set. This call can fail if no memory may be allocated for the name and message strings, in which case an <b>SD_BUS_ERROR_NO_MEMORY</b> error will be set instead and <b>-ENOMEM</b> returned.</p>
<p><b>sd_bus_error_setf()</b> and <b>sd_bus_error_setfv()</b> are similar to <b>sd_bus_error_set()</b>, but take a <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) format string and corresponding arguments to generate the <i>message</i> field. <b>sd_bus_error_setf()</b> uses variadic arguments, and <b>sd_bus_error_setfv()</b> accepts the arguments as a <b><a href="/docs/linux/man/3-va_arg/">va_arg</a></b>(3) parameter list.</p>
<p><b>sd_bus_error_set_const()</b> is similar to <b>sd_bus_error_set()</b>, but the string parameters are not copied internally, and must hence remain constant and valid for the lifetime of <i>e</i>. Use this call to avoid memory allocations when setting error structures. Since this call does not allocate memory, it will not fail with an out-of-memory condition as <b>sd_bus_error_set()</b> may, as described above. Alternatively, the <b>SD_BUS_ERROR_MAKE_CONST()</b> macro may be used to generate a literal, constant bus error structure on-the-fly.</p>
<p><b>sd_bus_error_set_errno()</b> will immediately return <b>0</b> if the specified error parameter <i>error</i> is <b>0</b>. Otherwise, it will set <i>name</i> from an <i>errno</i>-like value that is converted to a D-Bus error. <b><a href="/docs/linux/man/3-strerror_r/">strerror_r</a></b>(3) will be used to set <i>message</i>. Well-known D-Bus error names will be used for <i>name</i> if applicable, otherwise a name in the &quot;System.Error.&quot; namespace will be generated. The sign of the specified error number is ignored and the absolute value is used implicitly. If the specified error <i>error</i> is non-zero, the call always returns a negative value, for convenient usage in <b>return</b> statements. This call might fail due to lack of memory, in which case an <b>SD_BUS_ERROR_NO_MEMORY</b> error is set instead, and <b>-ENOMEM</b> is returned.</p>
<p><b>sd_bus_error_set_errnof()</b> and <b>sd_bus_error_set_errnof()</b> are similar to <b>sd_bus_error_set_errno()</b>, but in addition to <i>error</i>, take a <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) format string and corresponding arguments. The <i>message</i> field will be generated from <i>format</i> and the arguments. <b>sd_bus_error_set_errnof()</b> uses variadic arguments, and <b>sd_bus_error_set_errnofv()</b> accepts the arguments as a <b><a href="/docs/linux/man/3-va_arg/">va_arg</a></b>(3) parameter list.</p>
<p><b>sd_bus_error_get_errno()</b> converts the <i>name</i> field of an error structure to an <i>errno</i>-like (positive) value using the same rules as <b>sd_bus_error_set()</b>. If <i>e</i> is <b>NULL</b>, <b>0</b> will be returned.</p>
<p><b>sd_bus_error_copy()</b> will initialize <i>dst</i> using the values in <i>e</i>, if <i>e</i> has been set with an error value before. Otherwise, it will return immediately. If the strings in <i>e</i> were set using <b>sd_bus_error_set_const()</b>, they will be shared. Otherwise, they will be copied. Before this call, <i>dst</i> must be unset, i.e. either freshly initialized with <b>NULL</b> or reset using <b>sd_bus_error_free()</b>.</p>
<p><b>sd_bus_error_copy()</b> generally returns <b>0</b> or a negative <i>errno</i>-like value based on the input parameter <i>e</i>: <b>0</b> if it was unset and a negative integer if it was set to some error, similarly to <b>sd_bus_error_set()</b>. It may however also return an error generated internally, for example <b>-ENOMEM</b> if a memory allocation fails.</p>
<p><b>sd_bus_error_move()</b> is similar to <b>sd_bus_error_copy()</b>, but will move any error information from <i>e</i> into <i>dst</i>, resetting the former. This function cannot fail, as no new memory is allocated. Note that if <i>e</i> is not set, <i>dst</i> is initialized to <b>SD_BUS_ERROR_NULL</b>. Moreover, if <i>dst</i> is <b>NULL</b> no operation is executed on it and resources held by <i>e</i> are freed and reset. Returns a converted <i>errno</i>-like, non-positive error value.</p>
<p><b>sd_bus_error_is_set()</b> will return a non-zero value if <i>e</i> is non-<b>NULL</b> and an error has been set, <b>false</b> otherwise.</p>
<p><b>sd_bus_error_has_name()</b> will return a non-zero value if <i>e</i> is non-<b>NULL</b> and an error with the same <i>name</i> has been set, <b>false</b> otherwise.</p>
<p><b>sd_bus_error_has_names_sentinel()</b> is similar to <b>sd_bus_error_has_name()</b>, but takes multiple names to check against. The list must be terminated with <b>NULL</b>. <b>sd_bus_error_has_names()</b> is a macro wrapper around <b>sd_bus_error_has_names_sentinel()</b> that adds the <b>NULL</b> sentinel automatically.</p>
<p><b>sd_bus_error_free()</b> will destroy resources held by <i>e</i>. The parameter itself will not be deallocated, and must be <b><a href="/docs/linux/man/3-free/">free</a></b>(3)d by the caller if necessary. The function may also be called safely on unset errors (error structures with both fields set to <b>NULL</b>), in which case it performs no operation. This call will reset the error structure after freeing the data, so that all fields are set to <b>NULL</b>. The structure may be reused afterwards.</p> <h2>REFERENCE OWNERSHIP</h2>
<p>sd_bus_error is not reference-counted. Users should destroy resources held by it by calling <b>sd_bus_error_free()</b>. Usually, error structures are allocated on the stack or passed in as function parameters, but they may also be allocated dynamically, in which case it is the duty of the caller to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) the memory held by the structure itself after freeing its contents with <b>sd_bus_error_free()</b>.</p> <h2>RETURN VALUE</h2>
<p>The functions <b>sd_bus_error_set()</b>, <b>sd_bus_error_setf()</b>, and <b>sd_bus_error_set_const()</b> always return <b>0</b> when the specified error value is <b>NULL</b>, and a negative errno-like value corresponding to the <i>name</i> parameter otherwise. The functions <b>sd_bus_error_set_errno()</b>, <b>sd_bus_error_set_errnof()</b> and <b>sd_bus_error_set_errnofv()</b>, return <b>0</b> when the specified error value is <b>0</b>, and a negative errno-like value corresponding to the <i>error</i> parameter otherwise. If an error occurs internally, one of the negative error values listed below will be returned. This allows those functions to be conveniently used in a <b>return</b> statement, see the example below.</p>
<p><b>sd_bus_error_get_errno()</b> returns <b>false</b> when <i>e</i> is <b>NULL</b>, and a positive errno value mapped from <i>e-&gt;name</i> otherwise.</p>
<p><b>sd_bus_error_copy()</b> and <b>sd_bus_error_move()</b> return a negative error value converted from the source error, and zero if the error has not been set. This allows those functions to be conveniently used in a <b>return</b> statement, see the example below.</p>
<p><b>sd_bus_error_is_set()</b> returns a non-zero value when <i>e</i> and the <i>name</i> field are non-<b>NULL</b>, zero otherwise.</p>
<p><b>sd_bus_error_has_name()</b>, <b>sd_bus_error_has_names()</b>, and <b>sd_bus_error_has_names_sentinel()</b> return a non-zero value when <i>e</i> is non-<b>NULL</b> and the <i>name</i> field is equal to one of the given names, zero otherwise.</p> <h3>Errors</h3>
<p>Return value may indicate the following problems in the invocation of the function itself:</p>
<p><b>-EINVAL</b></p>
<p>Error was already set in the sd_bus_error structure when one the error-setting functions was called.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p>
<p>On success, <b>sd_bus_error_set()</b>, <b>sd_bus_error_setf()</b>, <b>sd_bus_error_set_const()</b>, <b>sd_bus_error_set_errno()</b>, <b>sd_bus_error_set_errnof()</b>, <b>sd_bus_error_set_errnofv()</b>, <b>sd_bus_error_copy()</b>, and <b>sd_bus_error_move()</b> will return a negative converted <i>errno</i>-style value, or <b>0</b> if the error parameter is <b>NULL</b> or unset. D-Bus errors are converted to the integral <i>errno</i>-style value, and the mapping mechanism is extensible, see the discussion above. This effectively means that almost any negative <i>errno</i>-style value can be returned.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Using the negative return value to propagate an error</b></p>
 <pre>/* SPDX-License-Identifier: MIT-0 */
#include &lt;errno.h&gt;
#include &lt;string.h&gt;
#include &lt;unistd.h&gt;
#include &lt;systemd/sd-bus.h&gt;
int writer_with_negative_errno_return(int fd, sd_bus_error *error) {
  const char *message = &quot;Hello, World!\n&quot;;
  ssize_t n = write(fd, message, strlen(message));
  if (n &gt;= 0)
    return n; /* On success, return the number of bytes written, possibly 0. */
  /* On error, initialize the error structure, and also propagate the errno
   * value that write(2) set for us. */
  return sd_bus_error_set_errnof(error, errno, &quot;Failed to write to fd %i: %s&quot;, fd, strerror(errno));
}</pre> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_error_free()</b>, <b>sd_bus_error_set()</b>, <b>sd_bus_error_setf()</b>, <b>sd_bus_error_set_const()</b>, <b>sd_bus_error_set_errno()</b>, <b>sd_bus_error_set_errnof()</b>, <b>sd_bus_error_set_errnofv()</b>, <b>sd_bus_error_get_errno()</b>, <b>sd_bus_error_copy()</b>, <b>sd_bus_error_is_set()</b>, and <b>sd_bus_error_has_name()</b> were added in version 221.</p>
<p><b>sd_bus_error_move()</b> was added in version 240.</p>
<p><b>sd_bus_error_has_names_sentinel()</b> was added in version 247.</p>
<p><b>sd_bus_error_setfv()</b> was added in version 252.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd-bus-errors</b>(3), <b>sd_bus_error_add_map</b>(3), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3), <b><a href="/docs/linux/man/3-strerror_r/">strerror_r</a></b>(3)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Valid D-Bus Names</dd>
</dl>
<p>https://dbus.freedesktop.org/doc/dbus-specification.html#message-protocol-names</p>
