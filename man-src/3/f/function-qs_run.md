---
title: "function::qs_run(3)"
name: "function-qs_run"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-qs_run/"
description: "function::qs_run – Function to record being moved from wait queue to being serviced"
---

<p>function::qs_run – Function to record being moved from wait queue to being serviced</p> <h2>SYNOPSIS</h2>
<pre><code>    qs_run(qname:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>qname</i></p>
<p>the name of the service being moved and started</p> <h2>DESCRIPTION</h2>
<p>This function records that the previous enqueued request was removed from the given wait queue and is now being serviced.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::queue_stats</i>(3stap)</p>
