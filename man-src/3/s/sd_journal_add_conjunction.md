---
title: "sd_journal_add_conjunction(3)"
name: "sd_journal_add_conjunction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_journal_add_conjunction/"
description: "sd_journal_add_match, sd_journal_add_disjunction, sd_journal_add_conjunction, sd_journal_flush_matches – Add or remove entry matches"
---

<p>sd_journal_add_match, sd_journal_add_disjunction, sd_journal_add_conjunction, sd_journal_flush_matches – Add or remove entry matches</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-journal.h&gt;
int sd_journal_add_match(sd_journal *j,
    const void *data,
    size_t size);
int
    sd_journal_add_disjunction(sd_journal *j);
int
    sd_journal_add_conjunction(sd_journal *j);
void
    sd_journal_flush_matches(sd_journal *j);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_journal_add_match()</b> adds a match by which to filter the entries of the journal file. Matches applied with this call will filter what can be iterated through and read from the journal file via calls like <b><a href="/docs/linux/man/3-sd_journal_next/">sd_journal_next</a></b>(3) and <b><a href="/docs/linux/man/3-sd_journal_get_data/">sd_journal_get_data</a></b>(3). Parameter <i>data</i> must be of the form &quot;<i>FIELD</i>=<i>value</i>&quot;, where the <i>FIELD</i> part is a short uppercase string consisting only of 0–9, A–Z and the underscore; it may not begin with two underscores or be the empty string. The <i>value</i> part may be anything, including binary. Parameter <i>size</i> specifies the number of bytes in <i>data</i> (i.e. the length of <i>FIELD</i>, plus one, plus the length of <i>value</i>). Parameter <i>size</i> may also be specified as <b>0</b>, in which case <i>data</i> must be a <b>NUL</b>-terminated string, and the bytes before the terminating zero are used as the match.</p>
<p>If a match is applied, only entries with this field set will be iterated. Multiple matches may be active at the same time: If they apply to different fields, only entries with both fields set like this will be iterated. If they apply to the same fields, only entries where the field takes one of the specified values will be iterated. Well known fields are documented in <b><a href="/docs/linux/man/7-systemd-journal-fields/">systemd.journal-fields</a></b>(7). Whenever a new match is added the current entry position is reset, and <b><a href="/docs/linux/man/3-sd_journal_next/">sd_journal_next</a></b>(3) (or a similar call) needs to be called before entries can be read again.</p>
<p><b>sd_journal_add_disjunction()</b> may be used to insert a disjunction (i.e. logical OR) in the match list. If this call is invoked, all previously added matches since the last invocation of <b>sd_journal_add_disjunction()</b> or <b>sd_journal_add_conjunction()</b> are combined in an OR with all matches added afterwards, until <b>sd_journal_add_disjunction()</b> or <b>sd_journal_add_conjunction()</b> is invoked again to begin the next OR or AND term.</p>
<p><b>sd_journal_add_conjunction()</b> may be used to insert a conjunction (i.e. logical AND) in the match list. If this call is invoked, all previously added matches since the last invocation of <b>sd_journal_add_conjunction()</b> are combined in an AND with all matches added afterwards, until <b>sd_journal_add_conjunction()</b> is invoked again to begin the next AND term. The combination of <b>sd_journal_add_match()</b>, <b>sd_journal_add_disjunction()</b> and <b>sd_journal_add_conjunction()</b> may be used to build complex search terms, even though full logical expressions are not available. Note that <b>sd_journal_add_conjunction()</b> operates one level 'higher' than <b>sd_journal_add_disjunction()</b>. It is hence possible to build an expression of AND terms, consisting of OR terms, consisting of AND terms, consisting of OR terms of matches (the latter OR expression is implicitly created for matches with the same field name, see above).</p>
<p><b>sd_journal_flush_matches()</b> may be used to flush all matches, disjunction and conjunction terms again. After this call all filtering is removed and all entries in the journal will be iterated again.</p>
<p>Note that filtering via matches only applies to the way the journal is read, it has no effect on storage on disk.</p> <h2>RETURN VALUE</h2>
<p><b>sd_journal_add_match()</b>, <b>sd_journal_add_disjunction()</b> and <b>sd_journal_add_conjunction()</b> return 0 on success or a negative errno-style error code. <b>sd_journal_flush_matches()</b> returns nothing.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>EXAMPLES</h2>
<p>The following example adds matches to a journal context object to iterate only through messages generated by the Avahi service at the four error log levels, plus all messages of the message ID 03bb1dab98ab4ecfbf6fff2738bdd964 coming from any service (this example lacks the necessary error checking):</p>
 <pre>...
int add_matches(sd_journal *j) {
  sd_journal_add_match(j, &quot;_SYSTEMD_UNIT=avahi-daemon.service&quot;, 0);
  sd_journal_add_match(j, &quot;PRIORITY=0&quot;, 0);
  sd_journal_add_match(j, &quot;PRIORITY=1&quot;, 0);
  sd_journal_add_match(j, &quot;PRIORITY=2&quot;, 0);
  sd_journal_add_match(j, &quot;PRIORITY=3&quot;, 0);
  sd_journal_add_disjunction(j);
  sd_journal_add_match(j, &quot;MESSAGE_ID=03bb1dab98ab4ecfbf6fff2738bdd964&quot;, 0);
}</pre> <h2>HISTORY</h2>
<p><b>sd_journal_add_match()</b>, <b>sd_journal_add_disjunction()</b>, and <b>sd_journal_flush_matches()</b> were added in version 187.</p>
<p><b>sd_journal_add_conjunction()</b> was added in version 202.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd-journal/">sd-journal</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_open/">sd_journal_open</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_next/">sd_journal_next</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_get_data/">sd_journal_get_data</a></b>(3), <b><a href="/docs/linux/man/7-systemd-journal-fields/">systemd.journal-fields</a></b>(7)</p>
