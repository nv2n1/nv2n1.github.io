---
title: "rulexdb_fetch_rule(3)"
name: "rulexdb_fetch_rule"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rulexdb_fetch_rule/"
description: "rulexdb_fetch_rule – extract specified rule from the rulex database"
---

<p>rulexdb_fetch_rule – extract specified rule from the rulex database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rulexdb.h&gt;
char *rulexdb_fetch_rule(RULEXDB *rulexdb, int rule_type, int position);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rulexdb_fetch_rule</b>() function retrieves a rule identified by its type and position in the ruleset from the rulex database referenced by <i>rulexdb</i> argument.</p>
<p>The argument <i>rule_type</i> specifies the rule type. It may accept one of the following values:</p>
<dl> 
<dt><b>RULEXDB_LEXCLASS</b></dt> 
<dd>The rule is the word classifier and belongs to the <b>Classifiers</b> dataset.</dd> 
<dt><b>RULEXDB_PREFIX</b></dt> 
<dd>The rule describes prefix detection and replacement and belongs to the <br/> <b>Prefix detectors</b> ruleset.</dd> 
<dt><b>RULEXDB_RULE</b></dt> 
<dd>The requested rule should be extracted from the <b>General</b> rules dataset.</dd> 
<dt><b>RULEXDB_CORRECTOR</b></dt> 
<dd>The rule is a correction rule that belongs to the <b>Correctors</b> dataset.</dd>
</dl>
<p>The argument <i>position</i> defines position of the requested rule in the ruleset.</p> <h2>RETURN VALUE</h2>
<p>Upon success, the <b>rulexdb_fetch_rule</b>() function returns pointer to the textual representation of the extracted rule. This pointer remains valid until the next database operation. Otherwise, NULL is returned.</p> <h2>SEE ALSO</h2>
<p><b>rulexdb_classify</b>(3), <b>rulexdb_close</b>(3), <b>rulexdb_dataset_name</b>(3), <b>rulexdb_discard_dictionary</b>(3), <b>rulexdb_discard_ruleset</b>(3), <b>rulexdb_lexbase</b>(3), <b>rulexdb_load_ruleset</b>(3), <b>rulexdb_open</b>(3), <b>rulexdb_remove_item</b>(3), <b>rulexdb_remove_rule</b>(3), <b>rulexdb_remove_this_item</b>(3), <b>rulexdb_retrieve_item</b>(3), <b>rulexdb_search</b>(3), <b>rulexdb_seq</b>(3), <b>rulexdb_subscribe_item</b>(3), <b>rulexdb_subscribe_rule</b>(3)</p> <h2>AUTHOR</h2>
<p>Igor B. Poretsky &lt;poretsky@mlbox.ru&gt;.</p>
