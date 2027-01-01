---
title: "pmSearchInfo(3)"
name: "pmsearchinfo"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmsearchinfo/"
description: "pmSearchInfo – diagnostic metrics of PCP search services"
---

<p><b>pmSearchInfo</b> - diagnostic metrics of PCP search services</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmwebapi.h&gt;</b></p>
<p>int pmSearchInfo(pmSearchSettings *<i>settings</i>, <br/> sds <i>key</i>, void *<i>arg</i>); <br/>
</p>
<p>cc ... -lpcp_web</p> <h2>DESCRIPTION</h2>
<p>Diagnostic metrics related to the Performance Co-Pilot (PCP) fast, scalable and full-text capable search services.</p>
<p>Currently, as all full-text related services are using single ValkeySearch index, diagnostic metrics are requestable by passing in <i>key</i> with a value of <b>`text'</b>. The results will passed to <b>on_metrics</b> callback provided by <b>settings.</b></p> <h2>DIAGNOSTICS</h2>
<p>This function always returns zero on success. On failure a negative PMAPI error code is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmsearch/">pmsearch</a></b>(1), <b>pmSearchSetup</b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmwebapi/">PMWEBAPI</a></b>(3).</p>
