---
title: "gh-run-watch(1)"
name: "gh-run-watch"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-run-watch/"
description: "gh-run-watch – Watch a run until it completes, showing its progress"
---

<p>gh-run-watch – Watch a run until it completes, showing its progress</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh run watch &lt;run-id&gt; [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Watch a run until it completes, showing its progress.</p>

<p>This command does not support authenticating via fine grained PATs as it is not currently possible to create a PAT with the <b>checks:read</b> permission.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--exit-status</b></dt> 
<dd>Exit with non-zero status if run fails  </dd> 
<dt><b>-i</b>, <b>--interval</b> <b>&lt;int&gt; (default 3)</b></dt> 
<dd>Refresh interval in seconds   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># Watch a run until it's done
gh run watch
# Run some other command when the run is finished
gh run watch &amp;&amp; notify-send &quot;run is done!&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-run(1)</b></p>
