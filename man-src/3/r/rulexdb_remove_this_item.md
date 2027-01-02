---
title: "rulexdb_remove_this_item(3)"
name: "rulexdb_remove_this_item"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rulexdb_remove_this_item/"
description: "rulexdb_remove_this_item – remove sequentially retrieved item from the rulex dictionary"
---

<p>rulexdb_remove_this_item – remove sequentially retrieved item from the rulex dictionary</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rulexdb.h&gt;
int rulexdb_remove_this_item(RULEXDB *rulexdb, int item_type);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rulexdb_remove_this_item</b>() function removes the last accessed via <b>rulexdb_seq</b>(3) lexical item from the dictionary dataset defined by <i>item_type</i> argument that may accept one of the following values:</p>
<dl> 
<dt><b>RULEXDB_LEXBASE</b></dt> 
<dd>Remove item from the <b>Implicit</b> dictionary.</dd> 
<dt><b>RULEXDB_EXCEPTION</b></dt> 
<dd>Remove item from the <b>Explicit</b> dictionary.</dd>
</dl>
<p>Note that the data type must be specified explicitly. The value <b>RULEXDB_DEFAULT</b> is not allowed here.</p>
<p>The argument <i>rulexdb</i> references the database to deal with.</p> <h2>RETURN VALUE</h2>
<p>The <b>rulexdb_remove_this_item</b>() function returns <b>RULEXDB_SUCCESS</b> which is zero when specified item was successfully removed, positive value <b>RULEXDB_SPECIAL</b> when this record is already deleted, or negative error code in the case of other failure.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>RULEXDB_FAILURE</b></dt> 
<dd>Referenced database has not been opened, internal data structures are corrupted or some other general failure has occurred.</dd> 
<dt><b>RULEXDB_EPARM</b></dt> 
<dd>The argument <i>rulexdb</i> or <i>item_type</i> has an invalid value.</dd> 
<dt><b>RULEXDB_EACCESS</b></dt> 
<dd>The database is not opened for updating or the dataset was never accessed sequentially yet.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rulexdb_classify</b>(3), <b>rulexdb_close</b>(3), <b>rulexdb_dataset_name</b>(3), <b>rulexdb_discard_dictionary</b>(3), <b>rulexdb_discard_ruleset</b>(3), <b>rulexdb_fetch_rule</b>(3), <b>rulexdb_lexbase</b>(3), <b>rulexdb_load_ruleset</b>(3), <b>rulexdb_open</b>(3), <b>rulexdb_remove_item</b>(3), <b>rulexdb_remove_rule</b>(3), <b>rulexdb_retrieve_item</b>(3), <b>rulexdb_search</b>(3), <b>rulexdb_seq</b>(3), <b>rulexdb_subscribe_item</b>(3), <b>rulexdb_subscribe_rule</b>(3)</p> <h2>AUTHOR</h2>
<p>Igor B. Poretsky &lt;poretsky@mlbox.ru&gt;.</p>
