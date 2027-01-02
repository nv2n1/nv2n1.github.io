---
title: "rulexdb_lexbase(3)"
name: "rulexdb_lexbase"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rulexdb_lexbase/"
description: "rulexdb_lexbase – try to find lexical base for the specified word"
---

<p>rulexdb_lexbase – try to find lexical base for the specified word</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rulexdb.h&gt;
int rulexdb_lexbase(RULEXDB *rulexdb, const char *s, char *t, int n);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rulexdb_lexbase</b>() function scans <b>Classifiers</b> ruleset starting from <i>n</i> which must be positive trying to match the word pointed by <i>s</i>. When match succeeds, the lexical base is constructed in memory area <br/> pointed by <i>t</i>, which must have enough space for it, and the number of matched rule or 0 if no match found is returned.</p>
<p>The argument <i>rulexdb</i> references the rulex database to search in.</p> <h2>RETURN VALUE</h2>
<p>The <b>rulexdb_lexbase</b>() function returns the number of matched rule that is always positive, 0 when no match found, or negative error code.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>RULEXDB_FAILURE</b></dt> 
<dd>Referenced database has not been opened, internal data structures are corrupted or some other general failure has occurred.</dd> 
<dt><b>RULEXDB_EMALLOC</b></dt> 
<dd>Internal memory allocation error.</dd> 
<dt><b>RULEXDB_EPARM</b></dt> 
<dd>Invalid parameters are specified.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rulexdb_classify</b>(3), <b>rulexdb_close</b>(3), <b>rulexdb_dataset_name</b>(3), <b>rulexdb_discard_dictionary</b>(3), <b>rulexdb_discard_ruleset</b>(3), <b>rulexdb_fetch_rule</b>(3), <b>rulexdb_load_ruleset</b>(3), <b>rulexdb_open</b>(3), <b>rulexdb_remove_item</b>(3), <b>rulexdb_remove_rule</b>(3), <b>rulexdb_remove_this_item</b>(3), <b>rulexdb_retrieve_item</b>(3), <b>rulexdb_search</b>(3), <b>rulexdb_seq</b>(3), <b>rulexdb_subscribe_item</b>(3), <b>rulexdb_subscribe_rule</b>(3)</p> <h2>AUTHOR</h2>
<p>Igor B. Poretsky &lt;poretsky@mlbox.ru&gt;.</p>
