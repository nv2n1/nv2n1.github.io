---
title: "rt-clean-shorteners(8)"
name: "rt-clean-shorteners"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rt-clean-shorteners/"
description: "rt-clean-shorteners – clean old temporary RT shorteners"
---

<p>rt-clean-shorteners – clean old temporary RT shorteners</p> <h2>SYNOPSIS</h2>
<pre><code>     rt-clean-shorteners [--verbose] --older &lt;NUM&gt;[H|D|M|Y]
     rt-clean-shorteners --older 3M
     rt-clean-shorteners --verbose --older 1Y</code></pre><h2>DESCRIPTION</h2>
<p>Script cleans RT temporary shorteners from DB.</p> <h2>OPTIONS</h2>
<dl> 
<dt>older</dt> 
<dd>Date interval in the &quot;&lt;NUM&gt;[&lt;unit&gt;]&quot; format. Default unit is D(ays). H(our), M(onth) and Y(ear) are also supported. <p>For example: &quot;rt-clean-shorteners --older 1M&quot; would delete all temporary shorteners that haven't been accessed for 1 month.</p> <p>Default value is 1M, you can specify &quot;--older 0&quot; to delete all temporary shorteners.</p> </dd> 
<dt>verbose</dt> 
<dd>print additional info to STDOUT</dd>
</dl>
