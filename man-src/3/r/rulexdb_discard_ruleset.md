---
title: "rulexdb_discard_ruleset(3)"
name: "rulexdb_discard_ruleset"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rulexdb_discard_ruleset/"
description: "rulexdb_discard_ruleset – remove specified ruleset from a rulex database"
---

<p>rulexdb_discard_ruleset – remove specified ruleset from a rulex database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rulexdb.h&gt;
int rulexdb_discard_ruleset(RULEXDB *rulexdb, int rule_type);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rulexdb_discard_ruleset</b>() function removes all data from the ruleset specified by <i>rule_type</i> argument that may accept one of the following values:</p>
<dl> 
<dt><b>RULEXDB_LEXCLASS</b></dt> 
<dd>Discard the <b>Classifiers</b> ruleset.</dd> 
<dt><b>RULEXDB_PREFIX</b></dt> 
<dd>Discard the <b>Prefix detectors</b> ruleset.</dd> 
<dt><b>RULEXDB_RULE</b></dt> 
<dd>Discard the <b>General</b> ruleset.</dd> 
<dt><b>RULEXDB_CORRECTOR</b></dt> 
<dd>Discard the <b>Correctors</b> ruleset.</dd>
</dl>
<p>The argument <i>rulexdb</i> references the database to deal with.</p> <h2>RETURN VALUE</h2>
<p>The <b>rulexdb_discard_ruleset</b>() function returns number of deleted records or negative error code.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>RULEXDB_FAILURE</b></dt> 
<dd>Referenced database has not been opened, internal data structures are corrupted or some other general failure has occurred.</dd> 
<dt><b>RULEXDB_EPARM</b></dt> 
<dd>Invalid arguments are specified.</dd> 
<dt><b>RULEXDB_EACCESS</b></dt> 
<dd>The database is not opened for updating.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rulexdb_classify</b>(3), <b>rulexdb_close</b>(3), <b>rulexdb_dataset_name</b>(3), <b>rulexdb_discard_dictionary</b>(3), <b>rulexdb_fetch_rule</b>(3), <b>rulexdb_lexbase</b>(3), <b>rulexdb_load_ruleset</b>(3), <b>rulexdb_open</b>(3), <b>rulexdb_remove_item</b>(3), <b>rulexdb_remove_rule</b>(3), <b>rulexdb_remove_this_item</b>(3), <b>rulexdb_retrieve_item</b>(3), <b>rulexdb_search</b>(3), <b>rulexdb_seq</b>(3), <b>rulexdb_subscribe_item</b>(3), <b>rulexdb_subscribe_rule</b>(3)</p> <h2>AUTHOR</h2>
<p>Igor B. Poretsky &lt;poretsky@mlbox.ru&gt;.</p>
