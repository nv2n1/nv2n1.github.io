---
title: "rulexdb_close(3)"
name: "rulexdb_close"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rulexdb_close/"
description: "rulexdb_close – close a rulex database"
---

<p>rulexdb_close – close a rulex database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rulexdb.h&gt;
void rulexdb_open(RULEXDB *rulexdb);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rulexdb_close</b>() function closes the database referenced by its argument, flushes all cached data if any, frees all associated resources and closes the underlying file.</p> <h2>SEE ALSO</h2>
<p><b>rulexdb_classify</b>(3), <b>rulexdb_dataset_name</b>(3), <b>rulexdb_discard_dictionary</b>(3), <b>rulexdb_discard_ruleset</b>(3), <b>rulexdb_fetch_rule</b>(3), <b>rulexdb_lexbase</b>(3), <b>rulexdb_load_ruleset</b>(3), <b>rulexdb_open</b>(3), <b>rulexdb_remove_item</b>(3), <b>rulexdb_remove_rule</b>(3), <b>rulexdb_remove_this_item</b>(3), <b>rulexdb_retrieve_item</b>(3), <b>rulexdb_search</b>(3), <b>rulexdb_seq</b>(3), <b>rulexdb_subscribe_item</b>(3), <b>rulexdb_subscribe_rule</b>(3)</p> <h2>AUTHOR</h2>
<p>Igor B. Poretsky &lt;poretsky@mlbox.ru&gt;.</p>
