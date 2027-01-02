---
title: "guidellm2pcp(1)"
name: "guidellm2pcp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guidellm2pcp/"
description: "guidellm2pcp – GuideLLM benchmark results importer"
---

<p><b>guidellm2pcp</b> - GuideLLM benchmark results importer</p> <h2>SYNOPSIS</h2>
<pre><code>guidellm2pcp [-hv] [-a archive] [-H hostname] results [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>guidellm2pcp</b> is a performance metrics importer tool that creates a PCP archive from the JSON results of a GuideLLM benchmark.</p>
<p>An archive spanning the time for which the benchmark and its run iterations were active. Discrete PCP metrics are created for each recorded aspect of a run, and logged once at the start and once at the end of each iteration, followed by a mark record.</p>
<p>This allows PCP tools to report on these metrics in a meaningful way alongside other system (kernel, hardware, vLLM, and so on) metrics gathered during the benchmark.</p>
<p>The only mandatory command line argument is the JSON <i>results</i> file from a GuideLLM invocation. This JSON can optionally be wrapped with additional Model Furnace metadata, and if this is detected additional PCP labels will be extracted and stored (such as model and inference server names).</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-a</b> <i>archive</i>, <b>--archive</b>=<i>archive</i></dt> 
<dd>Specified the name of the output PCP <i>archive</i> to be produced. By default, an archive name using the timestamp of the start of the benchmark run will be used.</dd> 
<dt><b>-H</b> <i>hostname</i>, <b>--hostname</b>=<i>hostname</i></dt> 
<dd>Sets the <i>hostname</i> that will be stamped into the PCP archive label header.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Report progress as each run is identified and its values saved.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b><a href="/docs/linux/man/1-pmrep/">pmrep</a></b>(1), <b><a href="/docs/linux/man/5-logarchive/">LOGARCHIVE</a></b>(5), and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
