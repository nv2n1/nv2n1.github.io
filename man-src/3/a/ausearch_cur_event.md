---
title: "ausearch_cur_event(3)"
name: "ausearch_cur_event"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ausearch_cur_event/"
description: "ausearch_cur_event – check if the current event meets search criteria"
---

<p>ausearch_cur_event – check if the current event meets search criteria</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;auparse.h&gt;</code></pre><p>int ausearch_cur_event(auparse_state_t *au);"</p><h2>DESCRIPTION</h2>
<p>ausearch_cur_event will scan the input source and evaluate whether any record in the current event contains the data being searched for. Evaluation is done at the record level. If a match is found, the cursor is repositioned; otherwise, it remains on the last successfully parsed record within the current event.</p>
 <h2>RETURN VALUE</h2>
<p>Returns -1 if an error occurs, 0 if no matches, and 1 for success.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ausearch_add_item/">ausearch_add_item</a></b>(3), <b><a href="/docs/linux/man/3-ausearch_add_regex/">ausearch_add_regex</a></b>(3), <b><a href="/docs/linux/man/3-ausearch_next_event/">ausearch_next_event</a></b>(3), <b><a href="/docs/linux/man/3-ausearch_set_stop/">ausearch_set_stop</a></b>(3).</p>
 <h2>AUTHOR</h2>
<p>Attila Lakatos</p>
