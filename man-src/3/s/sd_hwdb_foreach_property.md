---
title: "SD_HWDB_FOREACH_PROPERTY(3)"
name: "sd_hwdb_foreach_property"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_hwdb_foreach_property/"
description: "sd_hwdb_get, sd_hwdb_seek, sd_hwdb_enumerate, SD_HWDB_FOREACH_PROPERTY – Seek to a location in hwdb or access entries"
---

<p>sd_hwdb_get, sd_hwdb_seek, sd_hwdb_enumerate, SD_HWDB_FOREACH_PROPERTY – Seek to a location in hwdb or access entries</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-hwdb.h&gt;
int sd_hwdb_get(sd_hwdb *hwdb, const char *modalias, const char *key, const char **value);
int sd_hwdb_seek(sd_hwdb *hwdb, const char *modalias);
int sd_hwdb_enumerate(sd_hwdb *hwdb, const char **key, const char **value);
SD_HWDB_FOREACH_PROPERTY(hwdb, modalias, key, value);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_hwdb_get()</b> queries the <i>hwdb</i> object created earlier with <b>sd_hwdb_new</b>(3) for entries matching the specified string <i>modalias</i>, and returns the value corresponding to the key <i>key</i>. The value is returned as a <b>NUL</b>-terminated string in <i>value</i>. It must not be modified by the caller and is valid as long as a reference to <i>hwdb</i> is kept. When multiple patterns in the database match <i>modalias</i>, the one with the highest priority is used. See <b><a href="/docs/linux/man/7-hwdb/">hwdb</a></b>(7) for details.</p>
<p><b>sd_hwdb_seek()</b> selects entries matching the specified string <i>modalias</i>. Subsequent queries with <b>sd_hwdb_enumerate()</b> will access the key-value pairs for that string.</p>
<p><b>sd_hwdb_enumerate()</b> returns (in turn) all the key-value pairs defined for the string used with <b>sd_hwdb_seek()</b>. Each pair is returned as <b>NUL</b>-terminated strings in <i>key</i> and <i>value</i>. The strings must not be modified by the caller and are valid as long as a reference to <i>hwdb</i> is kept. When multiple patterns in the database match <i>modalias</i>, the combination of all matching key-value pairs is used. See <b><a href="/docs/linux/man/7-hwdb/">hwdb</a></b>(7) for details.</p>
<p>The <b>SD_HWDB_FOREACH_PROPERTY()</b> macro combines <b>sd_hwdb_seek()</b> and <b>sd_hwdb_enumerate()</b>. No error handling is performed and iteration simply stops on error. See the example below.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_hwdb_get()</b> and <b>sd_hwdb_seek()</b> return a non-negative integer. On failure, they return a negative errno-style error code.</p>
<p><b>sd_hwdb_enumerate()</b> returns a positive integer if another key-value pair was found or zero if all entries have already been enumerated. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>A parameter is <b>NULL</b>.</p><p>Added in version 246.</p> <p><b>-ENOENT</b></p>
<p>An entry for the specified <i>modalias</i> was not found.</p><p>Added in version 246.</p> <p><b>-EAGAIN</b></p>
<p><b>sd_hwdb_seek()</b> was not called before <b>sd_hwdb_enumerate()</b>.</p><p>Added in version 246.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Look up hwdb entries for a USB device</b></p>
 <pre>/* SPDX-License-Identifier: MIT-0 */
#define _GNU_SOURCE 1
#include &lt;stdio.h&gt;
#include &lt;stdint.h&gt;
#include &lt;systemd/sd-hwdb.h&gt;
int print_usb_properties(uint16_t vid, uint16_t pid) {
  char match[128];
  sd_hwdb *hwdb;
  const char *key, *value;
  int r;
  /* Match this USB vendor and product ID combination */
  snprintf(match, sizeof match, &quot;usb:v%04Xp%04X&quot;, vid, pid);
  r = sd_hwdb_new(&amp;hwdb);
  if (r &lt; 0)
    return r;
  SD_HWDB_FOREACH_PROPERTY(hwdb, match, key, value)
    printf(&quot;%s: \&quot;%s\&quot; → \&quot;%s\&quot;\n&quot;, match, key, value);
  sd_hwdb_unref(hwdb);
  return 0;
}
int main(int argc, char **argv) {
  print_usb_properties(0x046D, 0xC534);
  return 0;
}</pre> <p>The effect is similar to calling <b>systemd-hwdb query usb:v046DpC534</b>.</p> <h2>HISTORY</h2>
<p><b>sd_hwdb_get()</b>, <b>sd_hwdb_seek()</b>, <b>sd_hwdb_enumerate()</b>, and <b>SD_HWDB_FOREACH_PROPERTY()</b> were added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/8-systemd-udevd-service/">systemd-udevd.service</a></b>(8), <b>sd-hwdb</b>(3), <b><a href="/docs/linux/man/8-systemd-hwdb/">systemd-hwdb</a></b>(8)</p>
