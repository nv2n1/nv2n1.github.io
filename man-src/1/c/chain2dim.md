---
title: "chain2dim(1)"
name: "chain2dim"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chain2dim/"
description: "chain2dim – two-dimensional match chaining"
---

<p>chain2dim – two-dimensional match chaining</p> <h2>SYNOPSIS</h2>
<pre><code>chain2dim [options] &lt;matchfile&gt;</code></pre><h2>OPTIONS</h2>
<p><b>-global</b> &lt;param&gt;</p>
<p>Global chaining. Optional parameter &quot;gc&quot; switches on gap costs (according to L1-model). Optional parameter &quot;ov&quot; means that overlaps between matches are allowed.</p>
<p><b>-local</b> &lt;param&gt;</p>
<p>Compute local chains (according to L1-model). If no parameter is given, compute local chains with maximum score. If parameter is given, this must be a positive number optionally followed by the character b or p. If only the number, say k, is given, this is the minimum score of the chains output. If a number is followed by character b, then output all chains with the largest k scores. If a number is followed by character p, then output all chains with scores at most k percent away from the best score.</p>
<p><b>-wf</b> &lt;factor&gt;</p>
<p>Specify weight factor &gt; 0.0 to obtain the score of a fragment. Requires one of the options <b>-local</b>, <b>-global gc</b> or <b>-global ov</b>.</p>
<p><b>-maxgap</b> &lt;width&gt;</p>
<p>Maximal width of gap in chain.</p>
<p><b>-outprefix</b> &lt;prefix&gt;</p>
<p>Specify prefix of files to output chains.</p>
<p><b>-withinborders</b></p>
<p>Only compute chains which do not cross sequence borders (not possible for matches in open format).</p>
<p><b>-thread</b> &lt;keywords...&gt;</p>
<p>Thread the chains, i.e. close the gaps. Accepts an optional list of keywords &quot;minlen1 minlen2 maxerror1 maxerror2&quot;, each followed by a number specifies the minimum length and the maximum error rate of thread. 1 refers to match instance in indexed sequence, 2 refers to matching instance in query.</p>
<p><b>-silent</b></p>
<p>Do not output the chains and only report their lengths and scores.</p>
<p><b>-v</b></p>
<p>Be verbose.</p>
<p><b>-version</b></p>
<p>Show the version of the Vmatch package.</p>
<p><b>-help</b></p>
<p>Show help.</p> <h2>SEE ALSO</h2>
<p>vmatch(1)</p>
