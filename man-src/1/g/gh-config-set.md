---
title: "gh-config-set(1)"
name: "gh-config-set"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-config-set/"
description: "gh-config-set – Update configuration with a value for the given key"
---

<p>gh-config-set – Update configuration with a value for the given key</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh config set &lt;key&gt; &lt;value&gt; [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--host</b> <b>&lt;string&gt;</b></dt> 
<dd>Set per-host setting   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ gh config set editor vim
$ gh config set editor &quot;code --wait&quot;
$ gh config set git_protocol ssh --host github.com
$ gh config set prompt disabled
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-config(1)</b></p>
