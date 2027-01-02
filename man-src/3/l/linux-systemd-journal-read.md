---
title: "Linux::Systemd::Journal::Read(3)"
name: "linux-systemd-journal-read"
section: "3"
letter: "l"
url: "/docs/linux/man/3-linux-systemd-journal-read/"
description: "Linux::Systemd::Journal::Read – Read from systemd journals"
---

<p>Linux::Systemd::Journal::Read – Read from systemd journals</p> <h2>VERSION</h2>
<p>version 1.201600</p> <h2>METHODS</h2> <h3>c&lt;get_usage&gt;</h3>
<p>Returns the number of bytes used by the open journal</p> <h3>&quot;seek_head&quot;</h3>
<p>Seeks to the start of the open journal.</p> <h3>&quot;seek_tail&quot;</h3>
<p>Seeks to the end of the open journal.</p> <h3>&quot;next&quot;</h3>
<p>Moves to the next record.</p> <h3>get_data($field)</h3>
<p>Returns the value of $field from the current record.</p>
<p>See <b><a href="/docs/linux/man/7-systemd-journal-fields/">systemd.journal-fields</a></b>(7) for a list of well-known fields.</p> <h3>&quot;get_entry&quot;</h3>
<p>Returns a hashref of all the fields in the current entry.</p>
<p>This method is not a direct wrap of the journal API.</p> <h3>&quot;get_next_entry&quot;</h3>
<p>Convenience wrapper which calls &quot;next&quot; before &quot;get_entry&quot;</p>
<p>This method is not a direct wrap of the journal API.</p> <h3>&quot;match(field =&quot; value)&gt;</h3> <h3>&quot;match_and(field =&quot; value)&gt;</h3> <h3>&quot;match_or(field =&quot; value)&gt;</h3> <h3>&quot;flush_matches&quot;</h3>
<p>Clears the match filters.</p> <h2>AUTHOR</h2>
<p>Ioan Rogers &lt;ioanr@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Ioan Rogers.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
