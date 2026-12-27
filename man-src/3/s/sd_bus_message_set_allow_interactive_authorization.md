---
title: "sd_bus_message_set_allow_interactive_authorization(3)"
name: "sd_bus_message_set_allow_interactive_authorization"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_set_allow_interactive_authorization/"
description: "sd_bus_message_set_expect_reply, sd_bus_message_get_expect_reply, sd_bus_message_set_auto_start, sd_bus_message_get_auto_start, sd_bus_message_set_allow_interactive_authorization, sd_bus_message_get_allow_interactive_authorization – Set and query bus message metadata"
---

<p>sd_bus_message_set_expect_reply, sd_bus_message_get_expect_reply, sd_bus_message_set_auto_start, sd_bus_message_get_auto_start, sd_bus_message_set_allow_interactive_authorization, sd_bus_message_get_allow_interactive_authorization - Set and query bus message metadata</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_set_expect_reply(sd_bus_message *message, int b);
int sd_bus_message_get_expect_reply(sd_bus_message *message);
int sd_bus_message_set_auto_start(sd_bus_message *message, int b);
int sd_bus_message_get_auto_start(sd_bus_message *message);
int sd_bus_message_set_allow_interactive_authorization(sd_bus_message *message, int b);
int sd_bus_message_get_allow_interactive_authorization(sd_bus_message *message);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_message_set_expect_reply()</b> sets or clears the <b>NO_REPLY_EXPECTED</b> flag on the message <i>m</i>. This flag matters only for method call messages and is used to specify that no method return or error reply is expected. It is ignored for other types. Thus, for a method call message, calling</p>
 <pre>sd_bus_message_set_expect_reply(..., 0)</pre> <p>sets the flag and suppresses the reply.</p>
<p><b>sd_bus_message_get_expect_reply()</b> checks if the <b>NO_REPLY_EXPECTED</b> flag is set on the message <i>m</i>. It will return positive if it is not set, and zero if it is.</p>
<p><b>sd_bus_message_set_auto_start()</b> sets or clears the <b>NO_AUTO_START</b> flag on the message <i>m</i>. When the flag is set, the bus must not launch an owner for the destination name in response to this message. Calling</p>
 <pre>sd_bus_message_set_auto_start(..., 0)</pre> <p>sets the flag.</p>
<p><b>sd_bus_message_get_auto_start()</b> checks if the <b>NO_AUTO_START</b> flag is set on the message <i>m</i>. It will return positive if it is not set, and zero if it is.</p>
<p><b>sd_bus_message_set_allow_interactive_authorization()</b> sets or clears the <b>ALLOW_INTERACTIVE_AUTHORIZATION</b> flag on the message <i>m</i>. Setting this flag informs the receiver that the caller is prepared to wait for interactive authorization via polkit or a similar framework. Note that setting this flag does not guarantee that the receiver will actually perform interactive authorization. Also, make sure to set a suitable message timeout when using this flag since interactive authorization could potentially take a long time as it depends on user input. If <i>b</i> is non-zero, the flag is set.</p>
<p><b>sd_bus_message_get_allow_interactive_authorization()</b> checks if the <b>ALLOW_INTERACTIVE_AUTHORIZATION</b> flag is set on the message <i>m</i>. It will return a positive integer if the flag is set. Otherwise, it returns zero.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a non-negative integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The <i>message</i> parameter is <b>NULL</b>.</p>
<p><b>-EPERM</b></p>
<p>The message <i>message</i> is sealed when trying to set a flag.</p><p>The message <i>message</i> has wrong type.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_message_set_expect_reply()</b>, <b>sd_bus_message_get_expect_reply()</b>, <b>sd_bus_message_set_auto_start()</b>, and <b>sd_bus_message_get_auto_start()</b> were added in version 240.</p>
<p><b>sd_bus_message_set_allow_interactive_authorization()</b> and <b>sd_bus_message_get_allow_interactive_authorization()</b> were added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_set_description</b>(3)</p>
