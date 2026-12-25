---
title: "sd_journal_foreach_backwards(3)"
name: "sd_journal_foreach_backwards"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_journal_foreach_backwards/"
description: "sd_journal_next, sd_journal_previous, sd_journal_step_one, sd_journal_next_skip, sd_journal_previous_skip, SD_JOURNAL_FOREACH, SD_JOURNAL_FOREACH_BACKWARDS – Advance or set back the read pointer in the journal"
---

<p>sd_journal_next, sd_journal_previous, sd_journal_step_one, sd_journal_next_skip, sd_journal_previous_skip, SD_JOURNAL_FOREACH, SD_JOURNAL_FOREACH_BACKWARDS – Advance or set back the read pointer in the journal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-journal.h&gt;
int
  sd_journal_next(sd_journal *j);
int
    sd_journal_previous(sd_journal *j);
int sd_journal_step_one(sd_journal *j,
    int advanced);
int sd_journal_next_skip(sd_journal *j,
    uint64_t skip);
int
    sd_journal_previous_skip(sd_journal *j,
    uint64_t skip);
SD_JOURNAL_FOREACH(sd_journal *j);
SD_JOURNAL_FOREACH_BACKWARDS(sd_journal *j);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_journal_next()</b> advances the read pointer into the journal by one entry. The only argument taken is a journal context object as allocated via <b><a href="/docs/linux/man/3-sd_journal_open/">sd_journal_open</a></b>(3). After successful invocation the entry may be read with functions such as <b><a href="/docs/linux/man/3-sd_journal_get_data/">sd_journal_get_data</a></b>(3).</p>
<p>Similarly, <b>sd_journal_previous()</b> sets the read pointer back one entry.</p>
<p><b>sd_journal_step_one()</b> also moves the read pointer. If the current location is the head of the journal, e.g. when this is called following <b>sd_journal_seek_head()</b>, then this is equivalent to <b>sd_journal_next()</b>, and the argument <i>advanced</i> will be ignored. Similarly, if the current location is the tail of the journal, e.g. when this is called following <b>sd_journal_seek_tail()</b>, then this is equivalent to <b>sd_journal_previous()</b>, and <i>advanced</i> will be ignored. Otherwise, this is equivalent to <b>sd_journal_next()</b> when <i>advanced</i> is non-zero, and <b>sd_journal_previous()</b> when <i>advanced</i> is zero.</p>
<p><b>sd_journal_next_skip()</b> and <b>sd_journal_previous_skip()</b> advance/set back the read pointer by multiple entries at once, as specified in the <i>skip</i> parameter. The <i>skip</i> parameter must be less than or equal to 2147483647 (2³¹-1).</p>
<p>The journal is strictly ordered by reception time, and hence advancing to the next entry guarantees that the entry then pointing to is later in time than then previous one, or has the same timestamp.</p>
<p>Note that <b><a href="/docs/linux/man/3-sd_journal_get_data/">sd_journal_get_data</a></b>(3) and related calls will fail unless <b>sd_journal_next()</b> has been invoked at least once in order to position the read pointer on a journal entry.</p>
<p>Note that the <b>SD_JOURNAL_FOREACH()</b> macro may be used as a wrapper around <b><a href="/docs/linux/man/3-sd_journal_seek_head/">sd_journal_seek_head</a></b>(3) and <b>sd_journal_next()</b> in order to make iterating through the journal easier. See below for an example. Similarly, <b>SD_JOURNAL_FOREACH_BACKWARDS()</b> may be used for iterating the journal in reverse order.</p> <h2>RETURN VALUE</h2>
<p>The four calls return the number of entries advanced/set back on success or a negative errno-style error code. When the end or beginning of the journal is reached, a number smaller than requested is returned. More specifically, if <b>sd_journal_next()</b> or <b>sd_journal_previous()</b> reach the end/beginning of the journal they will return 0, instead of 1 when they are successful. This should be considered an EOF marker.</p> <h2>NOTES</h2>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p> <h2>EXAMPLES</h2>
<p>Iterating through the journal:</p>
 <pre>/* SPDX-License-Identifier: MIT-0 */
#include &lt;errno.h&gt;
#include &lt;stdio.h&gt;
#include &lt;systemd/sd-journal.h&gt;
int main(int argc, char *argv[]) {
  int r;
  sd_journal *j;
  r = sd_journal_open(&amp;j, SD_JOURNAL_LOCAL_ONLY);
  if (r &lt; 0) {
    fprintf(stderr, &quot;Failed to open journal: %s\n&quot;, strerror(-r));
    return 1;
  }
  SD_JOURNAL_FOREACH(j) {
    const char *d;
    size_t l;
    r = sd_journal_get_data(j, &quot;MESSAGE&quot;, (const void **)&amp;d, &amp;l);
    if (r &lt; 0) {
      fprintf(stderr, &quot;Failed to read message field: %s\n&quot;, strerror(-r));
      continue;
    }
    printf(&quot;%.*s\n&quot;, (int) l, d);
  }
  sd_journal_close(j);
  return 0;
}</pre> <h2>HISTORY</h2>
<p><b>sd_journal_next()</b>, <b>sd_journal_previous()</b>, <b>sd_journal_next_skip()</b>, <b>sd_journal_previous_skip()</b>, <b>SD_JOURNAL_FOREACH()</b>, and <b>SD_JOURNAL_FOREACH_BACKWARDS()</b> were added in version 187.</p>
<p><b>sd_journal_step_one()</b> was added in version 254.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd-journal/">sd-journal</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_open/">sd_journal_open</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_get_data/">sd_journal_get_data</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_get_realtime_usec/">sd_journal_get_realtime_usec</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_get_cursor/">sd_journal_get_cursor</a></b>(3)</p>
