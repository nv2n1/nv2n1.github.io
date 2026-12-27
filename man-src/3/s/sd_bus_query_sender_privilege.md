---
title: "sd_bus_query_sender_privilege(3)"
name: "sd_bus_query_sender_privilege"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_query_sender_privilege/"
description: "sd_bus_query_sender_creds, sd_bus_query_sender_privilege – Query bus message sender credentials/privileges"
---

<p>sd_bus_query_sender_creds, sd_bus_query_sender_privilege – Query bus message sender credentials/privileges</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_query_sender_creds(sd_bus_message *m, uint64_t mask, sd_bus_creds **creds);
sd_bus_error* sd_bus_query_sender_privilege(sd_bus_message *m, int capability);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_query_sender_creds()</b> returns the credentials of the message <i>m</i>. The <i>mask</i> parameter is a combo of <b>SD_BUS_CREDS_*</b> flags that indicate which credential info the caller is interested in. See <b>sd_bus_creds_new_from_pid</b>(3) for a list of possible flags. First, this message checks if the requested credentials are attached to the message itself. If not, but the message contains the pid of the sender and the caller specified the <b>SD_BUS_CREDS_AUGMENT</b> flag, this function tries to figure out the missing credentials via other means (starting from the pid). If the PID is not available but the message has a sender, this function calls <b>sd_bus_get_name_creds</b>(3) to get the requested credentials. If the message has no sender (when a direct connection is used), this function calls <b>sd_bus_get_owner_creds</b>(3) to get the requested credentials. On success, the requested credentials are stored in <i>creds</i>. Ownership of the credentials object in <i>creds</i> is transferred to the caller and should be freed by calling <b>sd_bus_creds_unref</b>(3).</p>
<p><b>sd_bus_query_sender_privilege()</b> checks if the message <i>m</i> has the requested privileges. If <i>capability</i> is a non-negative integer, this function checks if the message has the capability with the same value. See <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7) for a list of capabilities. If <i>capability</i> is a negative integer, this function returns whether the sender of the message runs as the same user as the receiver of the message, or if the sender of the message runs as root and the receiver of the message does not run as root. On success and if the message has the requested privileges, this function returns a positive integer. If the message does not have the requested privileges, this function returns zero.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a non-negative integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The message <i>m</i> or an output parameter is <b>NULL</b>.</p><p>Added in version 246.</p> <p><b>-ENOTCONN</b></p>
<p>The bus of <i>m</i> is not connected.</p><p>Added in version 246.</p> <p><b>-ECHILD</b></p>
<p>The bus of <i>m</i> was created in a different process, library or module instance.</p><p>Added in version 246.</p> <p><b>-EPERM</b></p>
<p>The message <i>m</i> is not sealed.</p><p>Added in version 246.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_query_sender_creds()</b> and <b>sd_bus_query_sender_privilege()</b> were added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_creds_new_from_pid</b>(3), <b>sd_bus_get_name_creds</b>(3), <b>sd_bus_get_owner_creds</b>(3), <b>sd_bus_creds_unref</b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
