---

title: "ausearch_add_expression(3)"
name: "ausearch_add_expression"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ausearch_add_expression/"
description: "ausearch_add_expression – build up search expression"
---

<p>ausearch_add_expression – build up search expression</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;auparse.h&gt;
int ausearch_add_expression(auparse_state_t *au, const char *expression, char **error, ausearch_rule_t how);"</code></pre><h2>DESCRIPTION</h2>
<p><b>ausearch_add_item</b> adds an expression to the current audit search expression. The search conditions can then be used to scan logs, files, or buffers for something of interest. The <i>expression</i> parameter contains an expression, as specified in <b><a href="/docs/linux/man/5-ausearch-expression/">ausearch-expression</a></b>(5). The <i>how</i> parameter determines how this search expression will affect the existing search expression, if one is already defined. The possible values are:</p> <dl> 
<dt><i>AUSEARCH_RULE_CLEAR</i></dt> 
<dd>Clear the current search expression, if any, and use only this search expression.</dd> 
<dt><i>AUSEARCH_RULE_OR</i></dt> 
<dd>If a search expression <i>E</i> is already configured, replace it by <b>(</b><i>E</i><b> || this_search_expression)</b>.</dd> 
<dt><i>AUSEARCH_RULE_AND</i></dt> 
<dd>If a search expression <i>E</i> is already configured, replace it by <b>(</b><i>E</i><b> &amp;&amp; this_search_expression)</b>.</dd>
</dl><p>The caller must free the error message using <b><a href="/docs/linux/man/3-free/">free</a></b>(3). If an error message is not available or can not be allocated, <b>*</b><i>error</i> is set to <b>NULL</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ausearch_add_item/">ausearch_add_item</a></b>(3), <b><a href="/docs/linux/man/3-ausearch_add_interpreted_item/">ausearch_add_interpreted_item</a></b>(3), <b><a href="/docs/linux/man/3-ausearch_add_timestamp_item/">ausearch_add_timestamp_item</a></b>(3), <b><a href="/docs/linux/man/3-ausearch_add_regex/">ausearch_add_regex</a></b>(3), <b><a href="/docs/linux/man/3-ausearch_set_stop/">ausearch_set_stop</a></b>(3), <b><a href="/docs/linux/man/3-ausearch_clear/">ausearch_clear</a></b>(3), <b><a href="/docs/linux/man/3-ausearch_next_event/">ausearch_next_event</a></b>(3), <b>ausearch_cur_event</b>(3), <b><a href="/docs/linux/man/5-ausearch-expression/">ausearch-expression</a></b>(5).</p>
 <h2>AUTHOR</h2>
<p>Miloslav Trmac</p>
