---
title: "sd_journal_enumerate_unique(3)"
name: "sd_journal_enumerate_unique"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_journal_enumerate_unique/"
description: "sd_journal_query_unique, sd_journal_enumerate_unique, sd_journal_enumerate_available_unique, sd_journal_restart_unique, SD_JOURNAL_FOREACH_UNIQUE – Read unique data fields from the journal"
---

<p>sd_journal_query_unique, sd_journal_enumerate_unique, sd_journal_enumerate_available_unique, sd_journal_restart_unique, SD_JOURNAL_FOREACH_UNIQUE – Read unique data fields from the journal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-journal.h&gt;
int
    sd_journal_query_unique(sd_journal *j,
    const char *field);
int
    sd_journal_enumerate_available_unique(sd_journal *j,
    const void **data,
    size_t *length);
int
    sd_journal_enumerate_unique(sd_journal *j,
    const void **data,
    size_t *length);
void
    sd_journal_restart_unique(sd_journal *j);
SD_JOURNAL_FOREACH_UNIQUE(sd_journal *j,
    const void *data,
    size_t length);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_journal_query_unique()</b> queries the journal for all unique values the specified field can take. It takes two arguments: the journal to query and the field name to look for. Well-known field names are listed on <b><a href="/docs/linux/man/7-systemd-journal-fields/">systemd.journal-fields</a></b>(7), but any field can be specified. Field names must be specified without a trailing &quot;=&quot;. After this function has been executed successfully the field values may be queried using <b>sd_journal_enumerate_unique()</b> and <b>sd_journal_enumerate_available_unique()</b>. Invoking one of those calls will change the field name being queried and reset the enumeration index to the first field value that matches.</p>
<p><b>sd_journal_enumerate_unique()</b> may be used to iterate through all data fields which match the previously selected field name as set with <b>sd_journal_query_unique()</b>. On each invocation the next field data matching the field name is returned. The order of the returned data fields is not defined. It takes three arguments: the journal object, plus a pair of pointers to pointer/size variables where the data object and its size shall be stored. The returned data is in a read-only memory map and is only valid until the next invocation of <b>sd_journal_enumerate_unique()</b>. Note that the data returned will be prefixed with the field name and &quot;=&quot;. Note that this call is subject to the data field size threshold as controlled by <b>sd_journal_set_data_threshold()</b> and only the initial part of the field up to the threshold is returned. An error is returned for fields which cannot be retrieved. See the error list below for details.</p>
<p><b>sd_journal_enumerate_available_unique()</b> is similar to <b>sd_journal_enumerate_unique()</b>, but silently skips any fields which may be valid, but are too large or not supported by current implementation.</p>
<p><b>sd_journal_restart_unique()</b> resets the data enumeration index to the beginning of the list. The next invocation of <b>sd_journal_enumerate_unique()</b> will return the first field data matching the field name again.</p>
<p>Note that the <b>SD_JOURNAL_FOREACH_UNIQUE()</b> macro may be used as a handy wrapper around <b>sd_journal_restart_unique()</b> and <b>sd_journal_enumerate_available_unique()</b>.</p>
<p>Note that these functions currently are not influenced by matches set with <b>sd_journal_add_match()</b> but this might change in a later version of this software.</p>
<p>To enumerate all field names currently in use (and thus all suitable field parameters for <b>sd_journal_query_unique()</b>), use the <b>sd_journal_enumerate_fields</b>(3) call.</p> <h2>RETURN VALUE</h2>
<p><b>sd_journal_query_unique()</b> returns 0 on success or a negative errno-style error code. <b>sd_journal_enumerate_unique()</b> and <b>sd_journal_query_available_unique()</b> return a positive integer if the next field data has been read, 0 when no more fields remain, or a negative errno-style error code. <b>sd_journal_restart_unique()</b> does not return anything.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>One of the required parameters is <b>NULL</b> or invalid. For <b>sd_journal_get_data()</b>, only the journal context object and field name are required non-<b>NULL</b>. For <b>sd_journal_enumerate_data()</b> and <b>sd_journal_enumerate_available_data()</b>, <i>ret_data</i> and <i>ret_size</i> are required as well.</p><p>Added in version 246.</p> <p><b>-ECHILD</b></p>
<p>The journal object was created in a different process, library or module instance.</p><p>Added in version 246.</p> <p><b>-EADDRNOTAVAIL</b></p>
<p>The read pointer is not positioned at a valid entry; <b><a href="/docs/linux/man/3-sd_journal_next/">sd_journal_next</a></b>(3) or a related call has not been called at least once.</p><p>Added in version 246.</p> <p><b>-ENOENT</b></p>
<p>The current entry does not include the specified field.</p><p>Added in version 246.</p> <p><b>-ENOBUFS</b></p>
<p>A compressed entry is too large.</p><p>Added in version 246.</p> <p><b>-E2BIG</b></p>
<p>The data field is too large for this computer architecture (e.g. above 4 GB on a 32-bit architecture).</p><p>Added in version 246.</p> <p><b>-EPROTONOSUPPORT</b></p>
<p>The journal is compressed with an unsupported method or the journal uses an unsupported feature.</p><p>Added in version 246.</p> <p><b>-EBADMSG</b></p>
<p>The journal is corrupted (possibly just the entry being iterated over).</p><p>Added in version 246.</p> <p><b>-EIO</b></p>
<p>An I/O error was reported by the kernel.</p><p>Added in version 246.</p> <h2>NOTES</h2>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p> <h2>EXAMPLES</h2>
<p>Use the <b>SD_JOURNAL_FOREACH_UNIQUE()</b> macro to iterate through all values a field of the journal can take (and which can be accessed on the given architecture and are not compressed with an unsupported mechanism). The following example lists all unit names referenced in the journal:</p>
 <pre>/* SPDX-License-Identifier: MIT-0 */
#include &lt;errno.h&gt;
#include &lt;stdio.h&gt;
#include &lt;systemd/sd-journal.h&gt;
int main(int argc, char *argv[]) {
  sd_journal *j;
  const void *d;
  size_t l;
  int r;
  r = sd_journal_open(&amp;j, SD_JOURNAL_LOCAL_ONLY);
  if (r &lt; 0) {
    fprintf(stderr, &quot;Failed to open journal: %s\n&quot;, strerror(-r));
    return 1;
  }
  r = sd_journal_query_unique(j, &quot;_SYSTEMD_UNIT&quot;);
  if (r &lt; 0) {
    fprintf(stderr, &quot;Failed to query journal: %s\n&quot;, strerror(-r));
    return 1;
  }
  SD_JOURNAL_FOREACH_UNIQUE(j, d, l)
    printf(&quot;%.*s\n&quot;, (int) l, (const char*) d);
  sd_journal_close(j);
  return 0;
}</pre> <h2>HISTORY</h2>
<p><b>sd_journal_query_unique()</b>, <b>sd_journal_enumerate_unique()</b>, <b>sd_journal_restart_unique()</b>, and <b>SD_JOURNAL_FOREACH_UNIQUE()</b> were added in version 195.</p>
<p><b>sd_journal_enumerate_available_unique()</b> was added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/7-systemd-journal-fields/">systemd.journal-fields</a></b>(7), <b><a href="/docs/linux/man/3-sd-journal/">sd-journal</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_open/">sd_journal_open</a></b>(3), <b>sd_journal_enumerate_fields</b>(3), <b><a href="/docs/linux/man/3-sd_journal_get_data/">sd_journal_get_data</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_add_match/">sd_journal_add_match</a></b>(3)</p>
