---
title: "gt-chain2dim(1)"
name: "gt-chain2dim"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-chain2dim/"
description: "gt-chain2dim – Chain pairwise matches."
---

<p>gt-chain2dim – Chain pairwise matches.</p> <h2>SYNOPSIS</h2>
<pre><code>gt chain2dim [options] -m matchfile</code></pre><h2>DESCRIPTION</h2>
<p><b>-m</b> [<i>filename</i>]</p>
<p>Specify file containing the matches mandatory option (default: undefined)</p>
<p><b>-global</b></p>
<p>perform global chaining</p>
<p>•optional parameter gc switches on gap costs (according to L1-model)</p>

<p>•optional parameter ov means that overlaps between matches are allowed</p>

<p>•optional parameter all means that all optimal chains are processed</p> <p><b>-local</b></p>
<p>perform local chaining compute local chains (according to L1-model).</p>
<p>•If no parameter is given, compute local chains with maximums score.</p>

<p>•If parameter is given, this must be a positive number optionally followed by the character b or p.</p>

<p>•If only the number, say k, is given, this is the minimum score of the chains output.</p>

<p>•If a number is followed by character b, then output all chains with the largest k scores.</p>

<p>•If a number is followed by character p, then output all chains with scores at most k percent away from the best score.</p> <p><b>-wf</b> [<i>value</i>]</p>
<p>specify weight factor &gt; 0.0 to obtain score of a fragment requires one of the options -local const -global gc -global ov (default: 1.000000)</p>
<p><b>-maxgap</b> [<i>value</i>]</p>
<p>specify maximal width of gap in chain (default: 0)</p>
<p><b>-silent</b> [<i>yes|no</i>]</p>
<p>do not output the chains but only report their lengths and scores (default: no)</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;kurtz@zbh.uni-hamburg.de&gt;.</p>
