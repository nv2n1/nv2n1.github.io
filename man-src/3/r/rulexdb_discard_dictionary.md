---
title: "rulexdb_discard_dictionary(3)"
name: "rulexdb_discard_dictionary"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rulexdb_discard_dictionary/"
description: "rulexdb_discard_dictionary – remove specified dictionary dataset from a rulex database"
---

<p>rulexdb_discard_dictionary – remove specified dictionary dataset from a rulex database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rulexdb.h&gt;
int rulexdb_discard_dictionary(RULEXDB *rulexdb, int item_type);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rulexdb_discard_dictionary</b>() function removes all data from dictionary dataset specified by <i>item_type</i> argument that may accept one of the following values:</p>
<dl> 
<dt><b>RULEXDB_LEXBASE</b></dt> 
<dd>Discard the <b>Implicit</b> dictionary.</dd> 
<dt><b>RULEXDB_EXCEPTION</b></dt> 
<dd>Discard the <b>Explicit</b> dictionary.</dd>
</dl>
<p>Note that the data type must be specified explicitly. The value <b>RULEXDB_DEFAULT</b> is not allowed here.</p>
<p>The argument <i>rulexdb</i> references the database to deal with.</p> <h2>RETURN VALUE</h2>
<p>The <b>rulexdb_discard_dictionary</b>() function returns number of deleted records or negative error code.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>RULEXDB_FAILURE</b></dt> 
<dd>Referenced database has not been opened, internal data structures are corrupted or some other general failure has occurred.</dd> 
<dt><b>RULEXDB_EPARM</b></dt> 
<dd>Invalid arguments are specified.</dd> 
<dt><b>RULEXDB_EACCESS</b></dt> 
<dd>The database is not opened for updating.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rulexdb_classify</b>(3), <b>rulexdb_close</b>(3), <b>rulexdb_dataset_name</b>(3), <b>rulexdb_discard_ruleset</b>(3), <b>rulexdb_fetch_rule</b>(3), <b>rulexdb_lexbase</b>(3), <b>rulexdb_load_ruleset</b>(3), <b>rulexdb_open</b>(3), <b>rulexdb_remove_item</b>(3), <b>rulexdb_remove_rule</b>(3), <b>rulexdb_remove_this_item</b>(3), <b>rulexdb_retrieve_item</b>(3), <b>rulexdb_search</b>(3), <b>rulexdb_seq</b>(3), <b>rulexdb_subscribe_item</b>(3), <b>rulexdb_subscribe_rule</b>(3)</p> <h2>AUTHOR</h2>
<p>Igor B. Poretsky &lt;poretsky@mlbox.ru&gt;.</p>
