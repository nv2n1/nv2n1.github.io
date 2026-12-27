---
title: "sd_journal_get_seqnum(3)"
name: "sd_journal_get_seqnum"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_journal_get_seqnum/"
description: "sd_journal_get_seqnum – Read sequence number from the current journal entry"
---

<p>sd_journal_get_seqnum – Read sequence number from the current journal entry</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-journal.h&gt;
int sd_journal_get_seqnum(sd_journal *j, uint64_t *ret_seqnum, sd_id128_t *ret_seqnum_id);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_journal_get_seqnum()</b> returns the sequence number of the current journal entry. It takes three arguments: the journal context object, a pointer to a 64-bit unsigned integer to store the sequence number in, and a buffer to return the 128-bit sequence number ID in.</p>
<p>When writing journal entries to disk each <b>systemd-journald</b> instance will number them sequentially, starting from 1 for the first entry written after subsystem initialization. Each such series of sequence numbers is associated with a 128-bit sequence number ID which is initialized randomly, once at <b>systemd-journal</b> initialization. Thus, while multiple instances of <b>systemd-journald</b> will assign the same sequence numbers to their written journal entries, they will have a distinct sequence number IDs. The sequence number is assigned at the moment of writing the entry to disk. If log entries are rewritten (for example because the volatile logs from /run/log/ are flushed to /var/log/ via systemd-journald-flush.service) they will get new sequence numbers assigned.</p>
<p>Sequence numbers may be used to order entries (entries associated with the same sequence number ID and lower sequence numbers should be ordered chronologically before those with higher sequence numbers), and to detect lost entries. Note that journal service instances typically write to multiple journal files in parallel (for example because <i>SplitMode=</i> is used), in which case each journal file will only contain a subset of the sequence numbers. To recover the full stream of journal entries the files must be combined (&quot;interleaved&quot;), a process that primarily relies on the sequence numbers. When journal files are rotated (due to size or time limits), the series of sequence numbers is continued in the replacement files. All journal files generated from the same journal instance will carry the same sequence number ID.</p>
<p>As the sequence numbers are assigned at the moment of writing the journal entries to disk they do not exist if storage is disabled via <i>SplitMode=</i>.</p>
<p>The <i>ret_seqnum</i> and <i>ret_seqnum_id</i> parameters may be specified as <b>NULL</b> in which case the relevant data is not returned (but the call will otherwise succeed).</p>
<p>Note that these functions will not work before <b><a href="/docs/linux/man/3-sd_journal_next/">sd_journal_next</a></b>(3) (or related call) has been called at least once, in order to position the read pointer at a valid entry.</p> <h2>RETURN VALUE</h2>
<p><b>sd_journal_get_seqnum()</b> returns 0 on success or a negative errno-style error code..</p> <h2>NOTES</h2>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p> <h2>HISTORY</h2>
<p><b>sd_journal_get_seqnum()</b> was added in version 254.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd-journal/">sd-journal</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_open/">sd_journal_open</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_next/">sd_journal_next</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_get_data/">sd_journal_get_data</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_get_monotonic_usec/">sd_journal_get_monotonic_usec</a></b>(3)</p>
