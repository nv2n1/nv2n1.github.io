---
title: "pmSearchTextQuery(3)"
name: "pmsearchtextquery"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmsearchtextquery/"
description: "pmSearchTextQuery – full-text search for metrics, instances and instance domains provided by PCP search services"
---

<p><b>pmSearchTextQuery</b> - full-text search for metrics, instances and instance domains provided by PCP search services</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmwebapi.h&gt;</b></p>
<p>int pmSearchTextQuery(pmSearchSettings *<i>settings</i>, <br/> pmSearchTextRequest *<i>request</i>, void *<i>arg</i>); <br/>
</p>
<p>cc ... -lpcp_web</p> <h2>DESCRIPTION</h2>
<p>Executes full-text search in name, oneline help, helptext (when available) as specified by <i>request</i>:</p>
<dl> 
<dt><i>query</i></dt> 
<dd>Query string that will be used to search.</dd> 
<dt><i>count</i></dt> 
<dd>Limits number of results. Defaults to 10.</dd> 
<dt><i>offset</i></dt> 
<dd>Search offset. Defaults to 0.</dd> 
<dt><i>type_metric</i>, <i>type_indom</i>, <i>type_inst</i></dt> 
<dd>Bit flags that limit query to only take into the account specific type of entities. Defaults to all.</dd> 
<dt><i>highlight_name</i>, <i>highlight_oneline</i>, <i>highlight_helptext</i></dt> 
<dd>Bit flags that specify whether or not to highlight matched terms in results. Defaults to none. Highlighted terms are wrapped with `&lt;b&gt;' and `&lt;/b&gt;'.</dd> 
<dt><i>infields_name</i>, <i>infields_oneline</i>, <i>infields_helptext</i></dt> 
<dd>Bit flags that allow limiting full-text search query matching only to specified fields. Defaults to all.</dd> 
<dt><i>return_name</i>, <i>return_indom</i>, <i>return_oneline</i>, <i>return_helptext</i>, <i>return_type</i></dt> 
<dd>Bit flags for omitting specific fields from result. Defaults to all. Fields may be omitted either way if value of a field doesn't exist for a given record.</dd>
</dl>
<p>Each entity matched by the <b>request</b> above will be passed to <b>on_text_result</b> callback provided by <b>settings.</b></p> <h2>DIAGNOSTICS</h2>
<p>This function always returns zero on success. On failure a negative PMAPI error code is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmsearch/">pmsearch</a></b>(1), <b>pmSearchSetup</b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmwebapi/">PMWEBAPI</a></b>(3).</p>
