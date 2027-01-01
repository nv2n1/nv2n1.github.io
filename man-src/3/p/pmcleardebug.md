---
title: "pmClearDebug(3)"
name: "pmcleardebug"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmcleardebug/"
description: "pmSetDebug, pmDebug, pmGetDebug, pmClearDebug – manipulate PCP debugging control options"
---

<p><b>pmSetDebug</b>, <b>pmDebug</b>, <b>pmGetDebug</b>, <b>pmClearDebug</b> - manipulate PCP debugging control options</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmSetDebug(const char *<i>spec</i>); <br/> int pmDebug(const char *<i>spec</i>); <br/> char *pmGetDebug(void); <br/> int pmClearDebug(const char *<i>spec</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Within the libraries and applications of the Performance Co-Pilot (PCP) there is an extensive set of debugging options that may be enabled or disabled at run-time.</p>
<p><b>pmSetDebug</b>, <b>pmDebug</b> and <b>pmClearDebug</b> all parse <i>spec</i> assuming it to be a comma separated list of PCP debug option names.</p>
<p>The names of the available options may be found using the <b>-l</b> argument to <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1).</p>
<p>As a special case, the name ``all'' is treated as a synonym for identifying all option names.</p>
<p><b>pmSetDebug</b> will set the corresponding options, while <b>pmClearDebug</b> will clear the corresponding options.</p>
<p><b>pmDebug</b> is used to test if options have been set and returns 1 if at least one of the options in <i>spec</i> has been set, else it returns 0.</p>
<p>Consecutive calls to either <b>pmSetDebug</b> or <b>pmClearDebug</b> will be additive. For example the following code fragments are equivalent in terms of the final state of the debug options.</p>

<pre>sts = pmClearDebug(&quot;all&quot;);
sts = pmSetDebug(&quot;appl0&quot;);
sts = pmSetDebug(&quot;pdu,fetch&quot;);
sts = pmSetDebug(&quot;fetch,profile,context&quot;);
sts = pmClearDebug(&quot;appl0&quot;);

sts = pmClearDebug(&quot;all&quot;);
sts = pmSetDebug(&quot;pdu,fetch,profile,context&quot;);
</pre>
<p>For applications that use <b>pmGetOptions</b>(3) to process command line options and arguments, setting the environment variable <b>$PCP_DEBUG</b> provides an alternative mechanism to set debug flags, as described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1).</p>
<p><b>pmGetDebug</b> returns the current set of enabled debug options as a a comma separated list. If no options are set then the result is an empty string. If every option is set then the result is ``all''. The result is allocated by <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) and the caller is responsible for calling <b><a href="/docs/linux/man/3-free/">free</a></b>(3) when the result is no longer needed.</p> <h2>DIAGNOSTICS</h2>
<p>If successful, the routines <b>pmSetDebug</b>, <b>pmDebug</b> and <b>pmClearDebug</b> return 0 or 1, otherwise the return is <b>PM_ERR_CONV</b> to indicate an error parsing <i>spec</i>.</p>
<p>For <b>pmGetDebug</b> a return value of NULL indicates a <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) failure.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1), <b><a href="/docs/linux/man/3-free/">free</a></b>(3) and <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3).</p>
