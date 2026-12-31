---

title: "auparse_goto_record_num(3)"
name: "auparse_goto_record_num"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auparse_goto_record_num/"
description: "auparse_goto_record_num – move record cursor to specific record"
---

<p>auparse_goto_record_num – move record cursor to specific record</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;auparse.h&gt;</code></pre><p>int auparse_goto_record_num(const auparse_state_t *au,unsignedint"num);"</p><h2>DESCRIPTION</h2>
<p>auparse_goto_record_num will move the internal library cursors to point to a specific physical record number. Records within the same event are numbered starting from 0. This is generally not needed but there are some cases where one may want precise control over the exact record being looked at.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 on error or 1 for success.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-auparse_get_num_records/">auparse_get_num_records</a></b>(3),<b><a href="/docs/linux/man/3-auparse_next_record/">auparse_next_record</a></b>(3).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
