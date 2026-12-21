---
title: "tc-hfsc(8)"
name: "tc-hfsc"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-hfsc/"
description: "HFSC – Hierarchical Fair Service Curve's control under linux"
---

<p>HFSC – Hierarchical Fair Service Curve's control under linux</p> <h2>SYNOPSIS</h2>
<pre><code>tc qdisc add ... hfsc [ default CLASSID ]
tc class add ... hfsc [ [ rt SC ] [ ls SC ] | [ sc SC ] ] [ ul SC ]
rt : realtime service curve
ls : linkshare service curve
sc : rt+ls service curve
ul : upperlimit service curve
• at least one of rt, ls or sc must be specified
• ul can only be specified with ls or sc</code></pre><dl> 
<dt>SC := [ [ <b>m1</b> BPS ] <b>d</b> SEC ] <b>m2</b> BPS</dt> 
<dd> <pre><b>m1</b> : slope of the first segment
<b>d</b>  : x-coordinate of intersection
<b>m2</b> : slope of the second segment</pre> </dd> 
<dt>SC := [ [ <b>umax</b> BYTE ] <b>dmax</b> SEC ] <b>rate</b> BPS</dt> 
<dd> <pre><b>umax</b> : maximum unit of work
<b>dmax</b> : maximum delay
<b>rate</b> : rate</pre> </dd>
</dl><pre><code></code></pre><p>For description of BYTE, BPS and SEC - please see UNITS section of <a href="/docs/linux/man/8-tc/">tc</a>(8).</p><h2>DESCRIPTION (qdisc)</h2>
<p>HFSC qdisc has only one optional parameter - <b>default</b>. CLASSID specifies the minor part of the default classid, where packets not classified by other means (e.g. u32 filter, CLASSIFY target of iptables) will be enqueued. If <b>default</b> is not specified, unclassified packets will be dropped.</p> <h2>DESCRIPTION (class)</h2>
<p>HFSC class is used to create a class hierarchy for HFSC scheduler. For explanation of the algorithm, and the meaning behind <b>rt</b>, <b>ls</b>, <b>sc</b> and <b>ul</b> service curves - please refer to <b><a href="/docs/linux/man/7-tc-hfsc/">tc-hfsc</a></b>(7).</p>
<p>As you can see in <b>SYNOPSIS</b>, service curve (SC) can be specified in two ways. Either as maximum delay for certain amount of work, or as a bandwidth assigned for certain amount of time. Obviously, <b>m1</b> is simply <b>umax</b>/<b>dmax</b>.</p>
<p>Both <b>m2</b> and <b>rate</b> are mandatory. If you omit other parameters, you will specify linear service curve.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/7-tc-hfsc/">tc-hfsc</a></b>(7), <b><a href="/docs/linux/man/8-tc-stab/">tc-stab</a></b>(8)</p>
<p>Please direct bugreports and patches to: &lt;netdev@vger.kernel.org&gt;</p> <h2>AUTHOR</h2>
<p>Manpage created by Michal Soltys (soltys@ziu.info)</p>
