---
title: "sd_journal_enumerate_fields(3)"
name: "sd_journal_enumerate_fields"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_journal_enumerate_fields/"
description: "sd_journal_enumerate_fields, sd_journal_restart_fields, SD_JOURNAL_FOREACH_FIELD – Read used field names from the journal"
---

<p>sd_journal_enumerate_fields, sd_journal_restart_fields, SD_JOURNAL_FOREACH_FIELD – Read used field names from the journal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-journal.h&gt;
int sd_journal_enumerate_fields(sd_journal *j, const char **field);
void sd_journal_restart_fields(sd_journal *j);
SD_JOURNAL_FOREACH_FIELD(sd_journal *j, const char *field);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_journal_enumerate_fields()</b> may be used to iterate through all field names used in the opened journal files. On each invocation the next field name is returned. The order of the returned field names is not defined. It takes two arguments: the journal context object, plus a pointer to a constant string pointer where the field name is stored in. The returned data is in a read-only memory map and is only valid until the next invocation of <b>sd_journal_enumerate_fields()</b>. Note that this call is subject to the data field size threshold as controlled by <b>sd_journal_set_data_threshold()</b>.</p>
<p><b>sd_journal_restart_fields()</b> resets the field name enumeration index to the beginning of the list. The next invocation of <b>sd_journal_enumerate_fields()</b> will return the first field name again.</p>
<p>The <b>SD_JOURNAL_FOREACH_FIELD()</b> macro may be used as a handy wrapper around <b>sd_journal_restart_fields()</b> and <b>sd_journal_enumerate_fields()</b>.</p>
<p>These functions currently are not influenced by matches set with <b>sd_journal_add_match()</b> but this might change in a later version of this software.</p>
<p>To retrieve the possible values a specific field can take use <b><a href="/docs/linux/man/3-sd_journal_query_unique/">sd_journal_query_unique</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>sd_journal_enumerate_fields()</b> returns a positive integer if the next field name has been read, 0 when no more field names are known, or a negative errno-style error code. <b>sd_journal_restart_fields()</b> returns nothing.</p> <h2>NOTES</h2>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p> <h2>EXAMPLES</h2>
<p>Use the <b>SD_JOURNAL_FOREACH_FIELD()</b> macro to iterate through all field names in use in the current journal.</p>
 <pre>/* SPDX-License-Identifier: MIT-0 */
#include &lt;errno.h&gt;
#include &lt;stdio.h&gt;
#include &lt;systemd/sd-journal.h&gt;
int main(int argc, char *argv[]) {
  sd_journal *j;
  const char *field;
  int r;
  r = sd_journal_open(&amp;j, SD_JOURNAL_LOCAL_ONLY);
  if (r &lt; 0) {
    fprintf(stderr, &quot;Failed to open journal: %s\n&quot;, strerror(-r));
    return 1;
  }
  SD_JOURNAL_FOREACH_FIELD(j, field)
    printf(&quot;%s\n&quot;, field);
  sd_journal_close(j);
  return 0;
}</pre> <h2>HISTORY</h2>
<p><b>sd_journal_enumerate_fields()</b>, <b>sd_journal_restart_fields()</b>, and <b>SD_JOURNAL_FOREACH_FIELD()</b> were added in version 229.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/7-systemd-journal-fields/">systemd.journal-fields</a></b>(7), <b><a href="/docs/linux/man/3-sd-journal/">sd-journal</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_open/">sd_journal_open</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_query_unique/">sd_journal_query_unique</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_get_data/">sd_journal_get_data</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_add_match/">sd_journal_add_match</a></b>(3)</p>
