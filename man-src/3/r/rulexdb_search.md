---
title: "rulexdb_search(3)"
name: "rulexdb_search"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rulexdb_search/"
description: "rulexdb_search – search rulex database for specified word"
---

<p>rulexdb_search – search rulex database for specified word</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rulexdb.h&gt;
int rulexdb_search(RULEXDB *rulexdb, const char *key, char *value, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rulexdb_search</b>() function searches the database referenced by <i>rulexdb</i> argument and tries to guess pronunciation for the word specified by string pointed by <i>key</i> argument according to the acquired info. The resulting string is <br/> placed into the buffer pointed by <i>value</i> argument. This buffer must have enough space for it. When no useful <br/> info is found, the original word is copied to the <i>value</i> buffer and <b>RULEXDB_SPECIAL</b> code is returned.</p>
<p>At first search is performed in the <b>Explicit</b> dictionary. If it <br/> succeeds, the result is returned and procedure exits <br/> successfully. Otherwise the word is treated as an implicit form and <br/> program tries to guess its base and find it in the <b>Implicit</b> <br/> dictionary. If this process succeeds, the pronunciation string is <br/> constructed according to the acquired data and procedure exits <br/> successfully. At last, the word is matched against general rules. If <br/> no match succeeds, then program exits with <b>RULEXDB_SPECIAL</b> code, returning the original word as a result.</p>
<p>If this process appears to be not fully unsuccessful and some information was found in the database, then the resulting string is matched against correction rules and the first matched one is applied if any.</p>
<p>The last argument specifies which steps of the described process are to be performed. It consists of the following flags which may be bitwise-<i>or</i>'d to form wanted search mode:</p>
<dl> 
<dt><b>RULEXDB_EXCEPTIONS</b></dt> 
<dd>Search the word in the exceptions dictionary.</dd> 
<dt><b>RULEXDB_FORMS</b></dt> 
<dd>Try to treat specified word as an implicit form.</dd> 
<dt><b>RULEXDB_RULES</b></dt> 
<dd>Try to apply general rules.</dd> 
<dt>Zero value (no flags) means that full search (all stages) should be</dt> 
<dd>performed.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>rulexdb_search</b>() function returns <b>RULEXDB_SUCCESS</b> which is zero upon success, positive value <b>RULEXDB_SPECIAL</b> when specified word was not found, or negative error code if something is wrong.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>RULEXDB_FAILURE</b></dt> 
<dd>Referenced database has not been opened, internal data structures are corrupted or some other general failure has occurred.</dd> 
<dt><b>RULEXDB_EMALLOC</b></dt> 
<dd>Internal memory allocation error.</dd> 
<dt><b>RULEXDB_EINVKEY</b></dt> 
<dd>Invalid key specified.</dd> 
<dt><b>RULEXDB_EPARM</b></dt> 
<dd>Invalid parameters are specified.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rulexdb_classify</b>(3), <b>rulexdb_close</b>(3), <b>rulexdb_dataset_name</b>(3), <b>rulexdb_discard_dictionary</b>(3), <b>rulexdb_discard_ruleset</b>(3), <b>rulexdb_fetch_rule</b>(3), <b>rulexdb_lexbase</b>(3), <b>rulexdb_load_ruleset</b>(3), <b>rulexdb_open</b>(3), <b>rulexdb_remove_item</b>(3), <b>rulexdb_remove_rule</b>(3), <b>rulexdb_remove_this_item</b>(3), <b>rulexdb_retrieve_item</b>(3), <b>rulexdb_seq</b>(3), <b>rulexdb_subscribe_item</b>(3), <b>rulexdb_subscribe_rule</b>(3)</p> <h2>AUTHOR</h2>
<p>Igor B. Poretsky &lt;poretsky@mlbox.ru&gt;.</p>
