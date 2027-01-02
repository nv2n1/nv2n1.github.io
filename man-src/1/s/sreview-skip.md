---
title: "sreview-skip(1)"
name: "sreview-skip"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sreview-skip/"
description: "sreview-skip – skip a state in the SReview video review system"
---

<p>sreview-skip – skip a state in the SReview video review system</p> <h2>SYNOPSIS</h2>
<pre><code>sreview-skip id</code></pre><h2>DESCRIPTION</h2>
<p>sreview-skip is used for skipping a state in the SReview video review system. It simply marks the given talk as &quot;done&quot; in the current state, and quits, relying on sreview-dispatch to move it to the next used state.</p>
<p>While this may seem quite useless, it can be useful if a number of talks need to be retranscoded, but their cuts have already been removed and you don't want to have to manually okay every one of them.</p>
<p>It can also be useful when no notification is to be used.</p>
