---
title: "pmSearchTextInDom(3)"
name: "pmsearchtextindom"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmsearchtextindom/"
description: "pmSearchTextInDom – search for all entities related to given instance domain"
---

<p><b>pmSearchTextInDom</b> - search for all entities related to given instance domain</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmwebapi.h&gt;</b></p>
<p>int pmSearchTextInDom(pmSearchSettings *<i>settings</i>, <br/> pmSearchTextRequest *<i>request</i>, void *<i>arg</i>); <br/>
</p>
<p>cc ... -lpcp_web</p> <h2>DESCRIPTION</h2>
<p>Executes search for all metrics, instances and instance domains, that are related to given instance domain as specified by <i>request</i>:</p>
<dl> 
<dt><i>query</i></dt> 
<dd>Target instance domain.</dd> 
<dt><i>count</i></dt> 
<dd>Limits number of results. Defaults to 10.</dd> 
<dt><i>offset</i></dt> 
<dd>Search offset. Defaults to 0.</dd>
</dl>
<p>Results are ordered by type in an ascending order.</p>
<p>Each entity matched by the <b>request</b> above will be passed to <b>on_text_result</b> callback provided by <b>settings.</b></p> <h2>DIAGNOSTICS</h2>
<p>This function always returns zero on success. On failure a negative PMAPI error code is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmsearch/">pmsearch</a></b>(1), <b>pmSearchSetup</b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmwebapi/">PMWEBAPI</a></b>(3).</p>
