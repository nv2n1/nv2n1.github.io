---
title: "sd_bus_message_dump_json(3)"
name: "sd_bus_message_dump_json"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_dump_json/"
description: "sd_bus_message_dump, sd_bus_message_dump_json – Produce a string representation of a message for debugging purposes"
---

<p>sd_bus_message_dump, sd_bus_message_dump_json – Produce a string representation of a message for debugging purposes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_dump(sd_bus_message *m, FILE *f, uint64_t flags);
int sd_bus_message_dump_json(sd_bus_message *m, uint64_t flags, sd_json_variant **ret);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sd_bus_message_dump()</b> function writes a textual representation of the message <i>m</i> to the stream <i>f</i>. If <i>f</i> is <b>NULL</b>, standard output (<b>stdio</b>) will be used. This function is intended to be used for debugging purposes, and the output is neither stable nor designed to be machine readable.</p>
<p>The <b>sd_bus_message_dump_json()</b> function converts the DBus message <i>m</i> to a JSON variant and stores it in <i>ret</i>. The caller should call <b>sd_json_variant_unref()</b> for the acquired JSON variant after use. Unlike <b>sd_bus_message_dump()</b>, the function itself does not print anything. To print the DBus message in the JSON format, please pass the returned JSON variant to <b>sd_json_variant_dump()</b>.</p>
<p>The <i>flags</i> parameter may be used to modify the output, and is a combination of zero or more of the following flags:</p>
<p><b>SD_BUS_MESSAGE_DUMP_WITH_HEADER</b></p>
<p>The header of the message that specifies the message type, flags, and several more additional metadata will be printed or included in the resulting JSON object.</p>
<p><b>SD_BUS_MESSAGE_DUMP_SUBTREE_ONLY</b></p>
<p>Only the current container will be printed or converted. When the flag is <i>not</i> specified, the contents of the whole message will be printed or converted.</p>
<p>Note that these functions move the read pointer of the message. It may be necessary to reset the position afterwards, for example with <b>sd_bus_message_rewind</b>(3).</p> <h2>EXAMPLES</h2>
<p>Output for a signal message (with <b>SD_BUS_MESSAGE_DUMP_WITH_HEADER</b>):</p>
 <pre>&gt; Type=signal  Endian=l  Flags=1  Version=1  Cookie=22
  Path=/value/a  Interface=org.freedesktop.DBus.Properties  Member=PropertiesChanged
  MESSAGE &quot;sa{sv}as&quot; {
          STRING &quot;org.freedesktop.systemd.ValueTest&quot;;
          ARRAY &quot;{sv}&quot; {
                  DICT_ENTRY &quot;sv&quot; {
                          STRING &quot;Value&quot;;
                          VARIANT &quot;s&quot; {
                                  STRING &quot;object 0x1e, path /value/a&quot;;
                          };
                  };
          };
          ARRAY &quot;s&quot; {
                  STRING &quot;Value2&quot;;
                  STRING &quot;AnExplicitProperty&quot;;
          };
  };</pre>  <h2>RETURN VALUE</h2>
<p>On success, this function returns 0 or a positive integer. On failure, it returns a negative errno-style error code. No error codes are currently defined.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd-json</b>(3)</p>
