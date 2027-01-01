---
title: "pmParseMetricSpec(3)"
name: "pmparsemetricspec"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmparsemetricspec/"
description: "pmParseMetricSpec, pmFreeMetricSpec – uniform metric specification parser"
---

<p><b>pmParseMetricSpec</b>, <b>pmFreeMetricSpec</b> - uniform metric specification parser</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmParseMetricSpec(const char *<i>string</i>, <br/> int <i>isarch</i>, char *<i>source</i>, pmMetricSpec **<i>rsltp</i>, char **<i>errmsg</i>); <br/> <br/> void pmFreeMetricSpec(pmMetricSpec *<i>rslt</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmParseMetricSpec</b> accepts a <b>string</b> specifying the name of a PCP performance metric, and optionally the source (either a hostname or a PCP archive filename) and instances for that metric. The syntax is described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1).</p>
<p>If neither <b>host</b> nor <b>archive</b> component of the metric specification is provided, the <b>isarch</b> and <b>source</b> arguments are used to fill in the returned <b>pmMetricSpec</b> structure.</p>
<p>The <b>pmMetricSpec</b> structure that is returned via <b>rsltp</b> represents the parsed <b>string</b> and has the following declaration:</p>

<pre>    typedef struct {
        int     isarch;      /* source type: 0 -&gt; live host, 1 -&gt; archive, 2 -&gt; local context */
        char    *source;     /* name of source host or archive */
        char    *metric;     /* name of metric */
        int     ninst;       /* number of instances, 0 -&gt; all */
        char    *inst[1];    /* array of instance names */
    } pmMetricSpec;</pre>
<p><b>pmParseMetricSpec</b> returns 0 if the given <b>string</b> was successfully parsed. In this case all the storage allocated by <b>pmParseMetricSpec</b> can be released by a single call to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) using the address returned from <b>pmMetricSpec</b> via <b>rsltp</b>. The convenience macro <b>pmFreeMetricSpec</b> is a thinly disguised wrapper for <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p>
<p><b>pmParseMetricSpec</b> returns <b>PM_ERR_GENERIC</b> and a dynamically allocated error message string in <b>errmsg</b>, if the given <b>string</b> does not parse. Be sure to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) the error message string in this situation.</p>
<p>In the case of an error, <b>rsltp</b> is undefined. In the case of success, <b>errmsg</b> is undefined. If <b>rsltp-&gt;ninst</b> is 0, then <b>rsltp-&gt;inst[0]</b> is undefined.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmlookupname/">pmLookupName</a></b>(3).</p>
