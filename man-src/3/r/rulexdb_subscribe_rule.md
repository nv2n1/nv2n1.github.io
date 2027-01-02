---
title: "rulexdb_subscribe_rule(3)"
name: "rulexdb_subscribe_rule"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rulexdb_subscribe_rule/"
description: "rulexdb_subscribe_rule – store a new rule into the rulex database"
---

<p>rulexdb_subscribe_rule – store a new rule into the rulex database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rulexdb.h&gt;
int rulexdb_subscribe_rule(RULEXDB *rulexdb, const char *src, int rule_type, unsigned int position);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rulexdb_subscribe_rule</b>() function adds a new rule to the specified ruleset in the database referenced by <i>rulexdb</i> argument.</p>
<p>The argument <i>src</i> points to the text representation of the rule to be added.</p>
<p>The argument <i>rule_type</i> specifies the rule type. It may accept one of the following values:</p>
<dl> 
<dt><b>RULEXDB_LEXCLASS</b></dt> 
<dd>The rule is the word classifier and should be added to the <b>Classifiers</b> dataset.</dd> 
<dt><b>RULEXDB_PREFIX</b></dt> 
<dd>The rule should be added to the <b>Prefix detectors</b> ruleset.</dd> 
<dt><b>RULEXDB_RULE</b></dt> 
<dd>The rule should be treated as a general rule and added to the <b>General</b> rules dataset.</dd> 
<dt><b>RULEXDB_CORRECTOR</b></dt> 
<dd>The rule is a correction rule and should be added to the <b>Correctors</b> dataset.</dd>
</dl>
<p>The argument <i>position</i> defines position of the newly added rule in the ruleset. If 0, this rule is appended at the end of ruleset, otherwise the new rule will be inserted at the specified position.</p> <h2>RETURN VALUE</h2>
<p>The <b>rulexdb_subscribe_rule</b>() function returns <b>RULEXDB_SUCCESS</b> which is zero when success or non-zero error code otherwise.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>RULEXDB_FAILURE</b></dt> 
<dd>Referenced database has not been opened, internal data structures are corrupted or some other general failure has occurred.</dd> 
<dt><b>RULEXDB_EINVKEY</b></dt> 
<dd>The argument <i>position</i> has a non-zero value, but it is out of the ruleset range that must be continuous.</dd> 
<dt><b>RULEXDB_EPARM</b></dt> 
<dd>The argument <i>rulexdb</i> or <i>rule_type</i> has an invalid value.</dd> 
<dt><b>RULEXDB_EACCESS</b></dt> 
<dd>The database is not opened for updating.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rulexdb_classify</b>(3), <b>rulexdb_close</b>(3), <b>rulexdb_dataset_name</b>(3), <b>rulexdb_discard_dictionary</b>(3), <b>rulexdb_discard_ruleset</b>(3), <b>rulexdb_fetch_rule</b>(3), <b>rulexdb_lexbase</b>(3), <b>rulexdb_load_ruleset</b>(3), <b>rulexdb_open</b>(3), <b>rulexdb_remove_item</b>(3), <b>rulexdb_remove_rule</b>(3), <b>rulexdb_remove_this_item</b>(3), <b>rulexdb_retrieve_item</b>(3), <b>rulexdb_search</b>(3), <b>rulexdb_seq</b>(3), <b>rulexdb_subscribe_item</b>(3)</p> <h2>AUTHOR</h2>
<p>Igor B. Poretsky &lt;poretsky@mlbox.ru&gt;.</p>
