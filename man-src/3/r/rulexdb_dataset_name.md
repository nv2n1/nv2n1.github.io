---
title: "rulexdb_dataset_name(3)"
name: "rulexdb_dataset_name"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rulexdb_dataset_name/"
description: "rulexdb_dataset_name – get pointer to the dataset name string"
---

<p>rulexdb_dataset_name – get pointer to the dataset name string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rulexdb.h&gt;
const char *rulexdb_dataset_name(int item_type);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rulexdb_dataset_name</b>() function gets pointer to the constant string containing internal name of the dataset identified by <i>item_type</i> argument that may accept one of the following values:</p>
<dl> 
<dt><b>RULEXDB_LEXBASE</b></dt> 
<dd>The <b>Implicit</b> dictionary.</dd> 
<dt><b>RULEXDB_EXCEPTION</b></dt> 
<dd>The <b>Explicit</b> dictionary.</dd> 
<dt><b>RULEXDB_LEXCLASS</b></dt> 
<dd>The <b>Classifiers</b> ruleset.</dd> 
<dt><b>RULEXDB_PREFIX</b></dt> 
<dd>The <b>Prefix detectors</b> ruleset.</dd> 
<dt><b>RULEXDB_RULE</b></dt> 
<dd>The <b>General</b> ruleset.</dd> 
<dt><b>RULEXDB_CORRECTOR</b></dt> 
<dd>The <b>Correctors</b> ruleset.</dd>
</dl>
<p>Note that the dataset must be specified explicitly. The value <b>RULEXDB_DEFAULT</b> is not allowed here.</p> <h2>RETURN VALUE</h2>
<p>The <b>rulexdb_dataset_name</b>() function returns pointer to the dataset name string or NULL for unknown dataset.</p> <h2>SEE ALSO</h2>
<p><b>rulexdb_classify</b>(3), <b>rulexdb_close</b>(3), <b>rulexdb_discard_dictionary</b>(3), <b>rulexdb_discard_ruleset</b>(3), <b>rulexdb_fetch_rule</b>(3), <b>rulexdb_lexbase</b>(3), <b>rulexdb_load_ruleset</b>(3), <b>rulexdb_open</b>(3), <b>rulexdb_remove_item</b>(3), <b>rulexdb_remove_rule</b>(3), <b>rulexdb_remove_this_item</b>(3), <b>rulexdb_retrieve_item</b>(3), <b>rulexdb_search</b>(3), <b>rulexdb_seq</b>(3), <b>rulexdb_subscribe_item</b>(3), <b>rulexdb_subscribe_rule</b>(3)</p> <h2>AUTHOR</h2>
<p>Igor B. Poretsky &lt;poretsky@mlbox.ru&gt;.</p>
