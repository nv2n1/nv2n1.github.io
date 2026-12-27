---
title: "sd_bus_set_allow_interactive_authorization(3)"
name: "sd_bus_set_allow_interactive_authorization"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_set_allow_interactive_authorization/"
description: "sd_bus_set_description, sd_bus_get_description, sd_bus_set_anonymous, sd_bus_is_anonymous, sd_bus_set_trusted, sd_bus_is_trusted, sd_bus_set_allow_interactive_authorization, sd_bus_get_allow_interactive_authorization, sd_bus_get_scope, sd_bus_get_tid, sd_bus_get_unique_name – Set or query properties of a bus object"
---

<p>sd_bus_set_description, sd_bus_get_description, sd_bus_set_anonymous, sd_bus_is_anonymous, sd_bus_set_trusted, sd_bus_is_trusted, sd_bus_set_allow_interactive_authorization, sd_bus_get_allow_interactive_authorization, sd_bus_get_scope, sd_bus_get_tid, sd_bus_get_unique_name - Set or query properties of a bus object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_set_description(sd_bus *bus, const char *description);
int sd_bus_get_description(sd_bus *bus, const char **description);
int sd_bus_set_anonymous(sd_bus *bus, int b);
int sd_bus_is_anonymous(sd_bus *bus);
int sd_bus_set_trusted(sd_bus *bus, int b);
int sd_bus_is_trusted(sd_bus *bus);
int sd_bus_set_allow_interactive_authorization(sd_bus *bus, int b);
int sd_bus_get_allow_interactive_authorization(sd_bus *bus);
int sd_bus_get_scope(sd_bus *bus, const char **scope);
int sd_bus_get_tid(sd_bus *bus, pid_t *tid);
int sd_bus_get_unique_name(sd_bus *bus, const char **unique);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_set_description()</b> sets the description string that is used in logging to the specified string. The string is copied internally and freed when the bus object is deallocated. The <i>description</i> argument may be <b>NULL</b>, in which case the description is unset. This function must be called before the bus is started.</p>
<p><b>sd_bus_get_description()</b> returns a description string in <i>description</i>. This string may have been previously set with <b>sd_bus_set_description()</b> or <b>sd_bus_open_with_description</b>(3) or similar. If not set this way, a default string like &quot;system&quot; or &quot;user&quot; will be returned for the system or user buses, and <b>-ENXIO</b> otherwise.</p>
<p><b>sd_bus_set_anonymous()</b> enables or disables &quot;anonymous authentication&quot;, i.e. lack of authentication, of the bus peer. This function must be called before the bus is started. See the <b>D-Bus Authentication Mechanisms</b>[1] section of the D-Bus specification for details.</p>
<p><b>sd_bus_is_anonymous()</b> returns true if the bus connection allows anonymous authentication (in the sense described in previous paragraph).</p>
<p><b>sd_bus_set_trusted()</b> sets the &quot;trusted&quot; state on the <i>bus</i> object. If true, all connections on the bus are trusted and access to all privileged and unprivileged methods is granted. This function must be called before the bus is started.</p>
<p><b>sd_bus_is_trusted()</b> returns true if the bus connection is trusted (in the sense described in previous paragraph).</p>
<p><b>sd_bus_set_allow_interactive_authorization()</b> enables or disables interactive authorization for method calls. If true, messages are marked with the <b>ALLOW_INTERACTIVE_AUTHORIZATION</b> flag specified by the <b>D-Bus</b>[2] specification, informing the receiving side that the caller is prepared to wait for interactive authorization, which might take a considerable time to complete. If this flag is set, the user may be queried for passwords or confirmation via <b>polkit</b>[3] or a similar framework.</p>
<p><b>sd_bus_get_allow_interactive_authorization()</b> returns true if interactive authorization is allowed and false if not.</p>
<p><b>sd_bus_get_scope()</b> stores the scope of the given bus object in <i>scope</i>. The scope of the system bus is &quot;system&quot;. The scope of a user session bus is &quot;user&quot;. If the given bus object is not the system or a user session bus, <b>sd_bus_get_scope()</b> returns an error.</p>
<p><b>sd_bus_get_tid()</b> stores the kernel thread id of the thread associated with the given bus object in <i>tid</i>. If <i>bus</i> is a default bus object obtained by calling one of the functions of the <b>sd_bus_default</b>(3) family of functions, it stores the thread id of the thread the bus object was created in. Otherwise, if the bus object is attached to an event loop, it stores the thread id of the thread the event loop object was created in. If <i>bus</i> is not a default bus object and is not attached to an event loop, <b>sd_bus_get_tid()</b> returns an error.</p>
<p><b>sd_bus_get_unique_name()</b> stores the unique name of the bus object on the bus in <i>unique</i>. See <b>The D-Bus specification</b>[4] for more information on bus names. Note that the caller does not own the string stored in <i>unique</i> and should not free it.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a non-negative integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>An argument is invalid.</p>
<p><b>-ENOPKG</b></p>
<p>The bus cannot be resolved.</p>
<p><b>-EPERM</b></p>
<p>The bus has already been started.</p>
<p><b>-ECHILD</b></p>
<p>The bus was created in a different process, library or module instance.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p>
<p><b>-ENODATA</b></p>
<p>The bus object passed to <b>sd_bus_get_scope()</b> was not a system or user session bus.</p><p>Added in version 246.</p> <p><b>-ENXIO</b></p>
<p>The bus object passed to <b>sd_bus_get_tid()</b> was not a default bus object and is not attached to an event loop.</p><p>The bus object passed to <b>sd_bus_get_description()</b> did not have a <i>description</i>.</p>
<p>Added in version 246.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_set_description()</b>, <b>sd_bus_get_description()</b>, <b>sd_bus_set_anonymous()</b>, <b>sd_bus_set_trusted()</b>, <b>sd_bus_set_allow_interactive_authorization()</b>, and <b>sd_bus_get_allow_interactive_authorization()</b> were added in version 240.</p>
<p><b>sd_bus_is_anonymous()</b>, <b>sd_bus_is_trusted()</b>, <b>sd_bus_get_scope()</b>, <b>sd_bus_get_tid()</b>, and <b>sd_bus_get_unique_name()</b> were added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_default_user</b>(3), <b>sd_bus_default_system</b>(3), <b>sd_bus_open_user</b>(3), <b>sd_bus_open_system</b>(3)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>D-Bus Authentication Mechanisms</dd>
</dl>
<p>view-source:https://dbus.freedesktop.org/doc/dbus-specification.html#auth-mechanisms</p>
<dl> 
<dt> 2.</dt> 
<dd>D-Bus</dd>
</dl>
<p>view-source:https://dbus.freedesktop.org/doc/dbus-specification.html</p>
<dl> 
<dt> 3.</dt> 
<dd>polkit</dd>
</dl>
<p>https://www.freedesktop.org/wiki/Software/polkit</p>
<dl> 
<dt> 4.</dt> 
<dd>The D-Bus specification</dd>
</dl>
<p>https://dbus.freedesktop.org/doc/dbus-specification.html#message-protocol-names-bus</p>
