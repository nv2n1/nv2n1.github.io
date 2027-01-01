---
title: "pmSearchTextSuggest(3)"
name: "pmsearchtextsuggest"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmsearchtextsuggest/"
description: "pmSearchTextSuggest – search for suggestions of metric or instance names using PCP search services"
---

<p><b>pmSearchTextSuggest</b> - search for suggestions of metric or instance names using PCP search services</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmwebapi.h&gt;</b></p>
<p>int pmSearchTextSuggest(pmSearchSettings *<i>settings</i>, <br/> pmSearchTextRequest *<i>request</i>, void *<i>arg</i>); <br/>
</p>
<p>cc ... -lpcp_web</p> <h2>DESCRIPTION</h2>
<p>Executes full-text search for names of metrics or instances suitable for auto-completion, specified by <i>request</i>:</p>
<dl> 
<dt><i>query</i></dt> 
<dd>Query string that will be used to search.</dd> 
<dt><i>count</i></dt> 
<dd>Limits number of results. Defaults to 10.</dd>
</dl>
<p>Words with length less than 2 are omitted.</p>
<p>This search matches terms inside entity name that either have <b>query</b> prefix or are within Levenshtein distance of 1, with former having slightly higher priority than the latter.</p>
<p>Each entity matched by the <b>request</b> above will be passed to <b>on_text_result</b> callback provided by <b>settings.</b></p> <h2>DIAGNOSTICS</h2>
<p>This function always returns zero on success. On failure a negative PMAPI error code is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmsearch/">pmsearch</a></b>(1), <b>pmSearchSetup</b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmwebapi/">PMWEBAPI</a></b>(3).</p>
