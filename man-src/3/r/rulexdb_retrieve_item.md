---
title: "rulexdb_retrieve_item(3)"
name: "rulexdb_retrieve_item"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rulexdb_retrieve_item/"
description: "rulexdb_retrieve_item – retrieve an item from the rulex database"
---

<p>rulexdb_retrieve_item – retrieve an item from the rulex database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rulexdb.h&gt;
int rulexdb_retrieve_item(RULEXDB *rulexdb, const char *key, char *value, int item_type);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rulexdb_retrieve_item</b>() function retrieves an item from one of the dictionary datasets in the database referenced by <i>rulexdb</i> argument.</p>
<p>The argument <i>key</i> points to a text string containing the word to be fetched.</p>
<p>The argument <i>value</i> points to the memory area where corresponding pronunciation string will be placed.</p>
<p>The argument <i>item_type</i> specifies target dataset. It may accept one of the following values:</p>
<dl> 
<dt><b>RULEXDB_LEXBASE</b></dt> 
<dd>The item should be fetched from the <b>Implicit</b> dictionary and, therefore, it represents a lexical base.</dd> 
<dt><b>RULEXDB_EXCEPTION</b></dt> 
<dd>The item representing an exception should be fetched from the <b>Explicit</b> dictionary.</dd> 
<dt><b>RULEXDB_DEFAULT</b></dt> 
<dd>Target dictionary should be guessed according to the key specified: if it represents any lexical base, then <b>Implicit</b> dictionary will be chosen, otherwise the <b>Explicit</b> dictionary will be used.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>rulexdb_retrieve_item</b>() function returns <b>RULEXDB_SUCCESS</b> which is zero when specified item was successfully retrieved, positive value <b>RULEXDB_SPECIAL</b> when specified key does not exist in the dictionary, or negative error code otherwise.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>RULEXDB_FAILURE</b></dt> 
<dd>Referenced database has not been opened, internal data structures are corrupted or some other general failure has occurred.</dd> 
<dt><b>RULEXDB_EINVKEY</b></dt> 
<dd>Invalid key specified.</dd> 
<dt><b>RULEXDB_EPARM</b></dt> 
<dd>The argument <i>rulexdb</i> or <i>item_type</i> has an invalid value.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rulexdb_classify</b>(3), <b>rulexdb_close</b>(3), <b>rulexdb_dataset_name</b>(3), <b>rulexdb_discard_dictionary</b>(3), <b>rulexdb_discard_ruleset</b>(3), <b>rulexdb_fetch_rule</b>(3), <b>rulexdb_lexbase</b>(3), <b>rulexdb_load_ruleset</b>(3), <b>rulexdb_open</b>(3), <b>rulexdb_remove_item</b>(3), <b>rulexdb_remove_rule</b>(3), <b>rulexdb_remove_this_item</b>(3), <b>rulexdb_search</b>(3), <b>rulexdb_seq</b>(3), <b>rulexdb_subscribe_item</b>(3), <b>rulexdb_subscribe_rule</b>(3)</p> <h2>AUTHOR</h2>
<p>Igor B. Poretsky &lt;poretsky@mlbox.ru&gt;.</p>
