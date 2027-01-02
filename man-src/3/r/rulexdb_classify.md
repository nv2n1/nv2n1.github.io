---
title: "rulexdb_classify(3)"
name: "rulexdb_classify"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rulexdb_classify/"
description: "rulexdb_classify – test specified word whether it represents a lexical base"
---

<p>rulexdb_classify – test specified word whether it represents a lexical base</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rulexdb.h&gt;
int rulexdb_classify(RULEXDB *rulexdb, const char *s);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rulexdb_classify</b>() function tests the word pointed by <i>s</i> argument trying to determine if it can be treated as a lexical base according to the rulex database referenced by <i>rulexdb</i> argument.</p> <h2>RETURN VALUE</h2>
<p>The <b>rulexdb_classify</b>() function returns <b>RULEXDB_SUCCESS</b> which is zero when the word represents no lexical base, positive value <b>RULEXDB_SPECIAL</b> when the word can be treated as a lexical base, or negative error code if something is wrong.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>RULEXDB_FAILURE</b></dt> 
<dd>Referenced database has not been opened, internal data structures are corrupted or some other general failure has occurred.</dd> 
<dt><b>RULEXDB_EMALLOC</b></dt> 
<dd>Internal memory allocation error.</dd> 
<dt><b>RULEXDB_EPARM</b></dt> 
<dd>Invalid parameters are specified.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rulexdb_close</b>(3), <b>rulexdb_dataset_name</b>(3), <b>rulexdb_discard_dictionary</b>(3), <b>rulexdb_discard_ruleset</b>(3), <b>rulexdb_fetch_rule</b>(3), <b>rulexdb_lexbase</b>(3), <b>rulexdb_load_ruleset</b>(3), <b>rulexdb_open</b>(3), <b>rulexdb_remove_item</b>(3), <b>rulexdb_remove_rule</b>(3), <b>rulexdb_remove_this_item</b>(3), <b>rulexdb_retrieve_item</b>(3), <b>rulexdb_search</b>(3), <b>rulexdb_seq</b>(3), <b>rulexdb_subscribe_item</b>(3), <b>rulexdb_subscribe_rule</b>(3)</p> <h2>AUTHOR</h2>
<p>Igor B. Poretsky &lt;poretsky@mlbox.ru&gt;.</p>
