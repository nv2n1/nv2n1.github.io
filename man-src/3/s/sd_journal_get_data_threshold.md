---
title: "sd_journal_get_data_threshold(3)"
name: "sd_journal_get_data_threshold"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_journal_get_data_threshold/"
description: "sd_journal_get_data, sd_journal_enumerate_data, sd_journal_enumerate_available_data, sd_journal_restart_data, SD_JOURNAL_FOREACH_DATA, sd_journal_set_data_threshold, sd_journal_get_data_threshold – Read data fields from the current journal entry"
---

<p>sd_journal_get_data, sd_journal_enumerate_data, sd_journal_enumerate_available_data, sd_journal_restart_data, SD_JOURNAL_FOREACH_DATA, sd_journal_set_data_threshold, sd_journal_get_data_threshold – Read data fields from the current journal entry</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-journal.h&gt;
int sd_journal_get_data(sd_journal *j,
    const char *field,
    const void **data,
    size_t *length);
int
    sd_journal_enumerate_data(sd_journal *j,
    const void **data,
    size_t *length);
int
    sd_journal_enumerate_available_data(sd_journal *j,
    const void **data,
    size_t *length);
void
    sd_journal_restart_data(sd_journal *j);
SD_JOURNAL_FOREACH_DATA(sd_journal *j,
    const void *data,
    size_t length);
int
    sd_journal_set_data_threshold(sd_journal *j,
    size_t sz);
int
    sd_journal_get_data_threshold(sd_journal *j,
    size_t *sz);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_journal_get_data()</b> gets the data object associated with a specific field from the current journal entry. It takes four arguments: the journal context object, a string with the field name to request, plus a pair of optional pointers to pointer/size variables where the data object and its size shall be stored in. Either pointer may be <b>NULL</b>, in which case the corresponding value is not returned (this is supported since version 261). The field name should be an entry field name. Well-known field names are listed in <b><a href="/docs/linux/man/7-systemd-journal-fields/">systemd.journal-fields</a></b>(7), but any field can be specified. The returned data is in a read-only memory map and is only valid until the next invocation of <b>sd_journal_get_data()</b>, <b>sd_journal_enumerate_data()</b>, <b>sd_journal_enumerate_available_data()</b>, or when the read pointer is altered. Note that the data returned will be prefixed with the field name and &quot;=&quot;. Also note that, by default, data fields larger than 64K might get truncated to 64K. This threshold may be changed and turned off with <b>sd_journal_set_data_threshold()</b> (see below).</p>
<p><b>sd_journal_enumerate_data()</b> may be used to iterate through all fields of the current entry. On each invocation the data for the next field is returned. The order of these fields is not defined. The data returned is in the same format as with <b>sd_journal_get_data()</b> and also follows the same life-time semantics.</p>
<p><b>sd_journal_enumerate_available_data()</b> is similar to <b>sd_journal_enumerate_data()</b>, but silently skips any fields which may be valid, but are too large or not supported by current implementation.</p>
<p><b>sd_journal_restart_data()</b> resets the data enumeration index to the beginning of the entry. The next invocation of <b>sd_journal_enumerate_data()</b> will return the first field of the entry again.</p>
<p>Note that the <b>SD_JOURNAL_FOREACH_DATA()</b> macro may be used as a handy wrapper around <b>sd_journal_restart_data()</b> and <b>sd_journal_enumerate_available_data()</b>.</p>
<p>Note that these functions will not work before <b><a href="/docs/linux/man/3-sd_journal_next/">sd_journal_next</a></b>(3) (or related call) has been called at least once, in order to position the read pointer at a valid entry.</p>
<p><b>sd_journal_set_data_threshold()</b> may be used to change the data field size threshold for data returned by <b>sd_journal_get_data()</b>, <b>sd_journal_enumerate_data()</b> and <b>sd_journal_enumerate_unique()</b>. This threshold is a hint only: it indicates that the client program is interested only in the initial parts of the data fields, up to the threshold in size — but the library might still return larger data objects. That means applications should not rely exclusively on this setting to limit the size of the data fields returned, but need to apply an explicit size limit on the returned data as well. This threshold defaults to 64K by default. To retrieve the complete data fields this threshold should be turned off by setting it to 0, so that the library always returns the complete data objects. It is recommended to set this threshold as low as possible since this relieves the library from having to decompress large compressed data objects in full.</p>
<p><b>sd_journal_get_data_threshold()</b> returns the currently configured data field size threshold.</p> <h2>RETURN VALUE</h2>
<p><b>sd_journal_get_data()</b> returns 0 on success or a negative errno-style error code. <b>sd_journal_enumerate_data()</b> and <b>sd_journal_enumerate_available_data()</b> return a positive integer if the next field has been read, 0 when no more fields remain, or a negative errno-style error code. <b>sd_journal_restart_data()</b> does not return anything. <b>sd_journal_set_data_threshold()</b> and <b>sd_journal_get_threshold()</b> return 0 on success or a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>One of the required parameters is <b>NULL</b> or invalid. For <b>sd_journal_get_data()</b>, only the journal context object and field name are required non-<b>NULL</b>. For <b>sd_journal_enumerate_data()</b> and <b>sd_journal_enumerate_available_data()</b>, <i>ret_data</i> and <i>ret_size</i> are required as well.</p><p>Added in version 246.</p> <p><b>-ECHILD</b></p>
<p>The journal object was created in a different process, library or module instance.</p><p>Added in version 246.</p> <p><b>-EADDRNOTAVAIL</b></p>
<p>The read pointer is not positioned at a valid entry; <b><a href="/docs/linux/man/3-sd_journal_next/">sd_journal_next</a></b>(3) or a related call has not been called at least once.</p><p>Added in version 246.</p> <p><b>-ENOENT</b></p>
<p>The current entry does not include the specified field.</p><p>Added in version 246.</p> <p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p><p>Added in version 246.</p> <p><b>-ENOBUFS</b></p>
<p>A compressed entry is too large.</p><p>Added in version 246.</p> <p><b>-E2BIG</b></p>
<p>The data field is too large for this computer architecture (e.g. above 4 GB on a 32-bit architecture).</p><p>Added in version 246.</p> <p><b>-EPROTONOSUPPORT</b></p>
<p>The journal is compressed with an unsupported method or the journal uses an unsupported feature.</p><p>Added in version 246.</p> <p><b>-EBADMSG</b></p>
<p>The journal is corrupted (possibly just the entry being iterated over).</p><p>Added in version 246.</p> <p><b>-EIO</b></p>
<p>An I/O error was reported by the kernel.</p><p>Added in version 246.</p> <h2>NOTES</h2>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/3-sd_journal_next/">sd_journal_next</a></b>(3) for a complete example how to use <b>sd_journal_get_data()</b>.</p>
<p>Use the <b>SD_JOURNAL_FOREACH_DATA()</b> macro to iterate through all fields of the current journal entry:</p>
 <pre>...
int print_fields(sd_journal *j) {
  const void *data;
  size_t length;
  SD_JOURNAL_FOREACH_DATA(j, data, length)
    printf(&quot;%.*s\n&quot;, (int) length, data);
}
...</pre> <h2>HISTORY</h2>
<p><b>sd_journal_get_data()</b>, <b>sd_journal_enumerate_data()</b>, <b>sd_journal_restart_data()</b>, and <b>SD_JOURNAL_FOREACH_DATA()</b> were added in version 187.</p>
<p><b>sd_journal_set_data_threshold()</b> and <b>sd_journal_get_data_threshold()</b> were added in version 196.</p>
<p><b>sd_journal_enumerate_available_data()</b> was added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/7-systemd-journal-fields/">systemd.journal-fields</a></b>(7), <b><a href="/docs/linux/man/3-sd-journal/">sd-journal</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_open/">sd_journal_open</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_next/">sd_journal_next</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_get_realtime_usec/">sd_journal_get_realtime_usec</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_query_unique/">sd_journal_query_unique</a></b>(3)</p>
