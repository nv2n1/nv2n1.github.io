---
title: "rulexdb_seq(3)"
name: "rulexdb_seq"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rulexdb_seq/"
description: "rulexdb_seq – sequential retrieving dictionary items from the rulex database"
---

<p>rulexdb_seq – sequential retrieving dictionary items from the rulex database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rulexdb.h&gt;
int rulexdb_search(RULEXDB *rulexdb, char *key, char *value, int item_type, int mode);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rulexdb_seq</b>() function sequentially fetches lexical records one by one. It's operations are not disturbed by the key-based search.</p>
<p>The argument <i>rulexdb</i> references the rulex database.</p>
<p>The arguments <i>key</i> and <i>value</i> must point to the buffers with enough space for retrieved data.</p>
<p>The argument <i>item_type</i> specifies the dictionary dataset from which data will be retrieved. It may accept one of the following values:</p>
<dl> 
<dt><b>RULEXDB_LEXBASE</b></dt> 
<dd>Extract data from the <b>Implicit</b> dictionary.</dd> 
<dt><b>RULEXDB_EXCEPTION</b></dt> 
<dd>Extract data from the <b>Explicit</b> dictionary.</dd>
</dl>
<p>Note that the data type must be specified explicitly. The value <b>RULEXDB_DEFAULT</b> is not allowed here.</p>
<p>When fetching data from the <b>Explicit</b> dictionary the correction rules will be applied. To prevent this feature you can specify <b>RULEXDB_EXCEPTION_RAW</b> instead of <b>RULEXDB_EXCEPTION</b>.</p>
<p>The <i>mode</i> argument specifies direction of the dictionary scanning. Allowed <br/> values are: <b>DB_FIRST</b>, <b>DB_NEXT</b>, <b>DB_PREV</b>, or <b>DB_LAST</b> as defined for the underlying database library.</p> <h2>RETURN VALUE</h2>
<p>The <b>rulexdb_seq</b>() function returns <b>RULEXDB_SUCCESS</b> which is zero upon success, positive value <b>RULEXDB_SPECIAL</b> when no more records can be fetched, or negative error code if something is wrong.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>RULEXDB_FAILURE</b></dt> 
<dd>Referenced database has not been opened, internal data structures are corrupted or some other general failure has occurred.</dd> 
<dt><b>RULEXDB_EMALLOC</b></dt> 
<dd>Internal memory allocation error.</dd> 
<dt><b>RULEXDB_EPARM</b></dt> 
<dd>Invalid parameters are specified.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rulexdb_classify</b>(3), <b>rulexdb_close</b>(3), <b>rulexdb_dataset_name</b>(3), <b>rulexdb_discard_dictionary</b>(3), <b>rulexdb_discard_ruleset</b>(3), <b>rulexdb_fetch_rule</b>(3), <b>rulexdb_lexbase</b>(3), <b>rulexdb_load_ruleset</b>(3), <b>rulexdb_open</b>(3), <b>rulexdb_remove_item</b>(3), <b>rulexdb_remove_rule</b>(3), <b>rulexdb_remove_this_item</b>(3), <b>rulexdb_retrieve_item</b>(3), <b>rulexdb_search</b>(3), <b>rulexdb_subscribe_item</b>(3), <b>rulexdb_subscribe_rule</b>(3)</p> <h2>AUTHOR</h2>
<p>Igor B. Poretsky &lt;poretsky@mlbox.ru&gt;.</p>
