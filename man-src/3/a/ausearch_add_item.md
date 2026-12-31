---

title: "ausearch_add_item(3)"
name: "ausearch_add_item"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ausearch_add_item/"
description: "ausearch_add_item – build up search rule"
---

<p>ausearch_add_item – build up search rule</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;auparse.h&gt;
int ausearch_add_item(auparse_state_t *au, const char *field, const char *op, const char *value, ausearch_rule_t how);"</code></pre><h2>DESCRIPTION</h2>
<p>ausearch_add_item adds one search condition to the current audit search expression. The search conditions can then be used to scan logs, files, or buffers for something of interest. The <i>field</i> value is the field name that the <i>value</i> will be checked for. The <i>op</i> variable describes what kind of check is to be done. Legal <i>op</i> values are:</p>
 <dl> 
<dt><i>exists</i></dt> 
<dd>just check that a field name exists</dd> 
<dt><i>=</i></dt> 
<dd>locate the field name and check that the value associated with it is equal to the value given in this rule.</dd> 
<dt><i>!=</i></dt> 
<dd>locate the field name and check that the value associated with it is NOT equal to the value given in this rule.</dd>
</dl> <p>The value parameter is compared to the uninterpreted field value. If you are trying to match against a field who's type is AUPARSE_TYPE_ESCAPED, you will want to use the ausearch_add_interpreted_item() function instead.</p>
<p>The <i>how</i> value determines how this search condition will affect the existing search expression if one is already defined. The possible values are:</p> <dl> 
<dt><i>AUSEARCH_RULE_CLEAR</i></dt> 
<dd>Clear the current search expression, if any, and use only this search condition.</dd> 
<dt><i>AUSEARCH_RULE_OR</i></dt> 
<dd>If a search expression <i>E</i> is already configured, replace it by <b>(</b><i>E</i><b> || </b><i>this_search_condition</i><b>)</b>.</dd> 
<dt><i>AUSEARCH_RULE_AND</i></dt> 
<dd>If a search expression <i>E</i> is already configured, replace it by <b>(</b><i>E</i><b> &amp;&amp; </b><i>this_search_condition</i><b>)</b>.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns -1 if an error occurs; otherwise, 0 for success.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ausearch_add_expression/">ausearch_add_expression</a></b>(3), <b><a href="/docs/linux/man/3-ausearch_add_interpreted_item/">ausearch_add_interpreted_item</a></b>(3), <b><a href="/docs/linux/man/3-ausearch_add_timestamp_item/">ausearch_add_timestamp_item</a></b>(3), <b><a href="/docs/linux/man/3-ausearch_add_regex/">ausearch_add_regex</a></b>(3), <b><a href="/docs/linux/man/3-ausearch_set_stop/">ausearch_set_stop</a></b>(3), <b><a href="/docs/linux/man/3-ausearch_clear/">ausearch_clear</a></b>(3), <b><a href="/docs/linux/man/3-ausearch_next_event/">ausearch_next_event</a></b>(3), <b>ausearch_cur_event</b>(3), <b><a href="/docs/linux/man/5-ausearch-expression/">ausearch-expression</a></b>(5).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
