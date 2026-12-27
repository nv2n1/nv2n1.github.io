---
title: "sd_bus_error_add_map(3)"
name: "sd_bus_error_add_map"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_error_add_map/"
description: "sd_bus_error_add_map, sd_bus_error_map, SD_BUS_ERROR_MAP, SD_BUS_ERROR_END – Additional sd-dbus error mappings"
---

<p>sd_bus_error_add_map, sd_bus_error_map, SD_BUS_ERROR_MAP, SD_BUS_ERROR_END – Additional sd-dbus error mappings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
typedef struct {
        const char *name;
        int code;
        ...
} sd_bus_error_map;
SD_BUS_ERROR_MAP(name, code)
SD_BUS_ERROR_MAP_END
int sd_bus_error_add_map(const sd_bus_error_map *map);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sd_bus_error_add_map()</b> call may be used to register additional mappings for converting D-Bus errors to Linux <i>errno</i>-style errors. The mappings defined with this call are consulted by calls such as <b>sd_bus_error_set</b>(3) or <b>sd_bus_error_get_errno</b>(3). By default, a number of generic, standardized mappings are known, as documented in <b>sd-bus-errors</b>(3). Use this call to add further, application-specific mappings.</p>
<p>The function takes a pointer to an array of sd_bus_error_map structures. A reference to the specified array is added to the lookup tables for error mappings. Note that the structure is not copied, and that it is hence essential that the array stays available and constant during the entire remaining runtime of the process.</p>
<p>The mapping array should be put together with a series of <b>SD_BUS_ERROR_MAP()</b> macro invocations that take a literal name string and a (positive) <i>errno</i>-style error number. The last entry of the array should be an invocation of the <b>SD_BUS_ERROR_MAP_END</b> macro. The array should not be put together without use of these two macros.</p>
<p>Note that the call is idempotent: it is safe to invoke it multiple times with the parameter, which will only add the passed mapping array once.</p>
<p>Note that the memory allocated by this call is not intended to be freed during the lifetime of the process. It should not be freed explicitly.</p> <h2>RETURN VALUE</h2>
<p><b>sd_bus_error_add_map()</b> returns a positive value when the new array was added to the lookup tables. It returns zero when the same array was already added before. On error, a negative <i>errno</i>-style error code is returned. See below for known error codes.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The specified mapping array is invalid.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_error_add_map()</b> was added in version 221.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_error</b>(3), <b>sd-bus-errors</b>(3), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3), <b><a href="/docs/linux/man/3-strerror_r/">strerror_r</a></b>(3)</p>
