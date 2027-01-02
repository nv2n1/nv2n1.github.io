---
title: "whipper-cd-info(1)"
name: "whipper-cd-info"
section: "1"
letter: "w"
url: "/docs/linux/man/1-whipper-cd-info/"
description: "whipper-cd-info – Retrieve information about the currently inserted CD"
---

<p>whipper-cd-info - Retrieve information about the currently inserted CD</p> <h2>Synopsis</h2>
<pre><code>whipper cd info [-R &lt;RELEASE_ID&gt;] [-p] [-c &lt;COUNTRY&gt;]
whipper cd info -h</code></pre><h2>Options</h2>
<pre><b>-h</b> | <b>--help</b>
Show this help message and exit
</pre>

<pre><b>-R</b> <i>&lt;RELEASE_ID&gt;</i> | <b>--release-id</b> <i>&lt;RELEASE_ID&gt;</i>
MusicBrainz release id to match to (if there are multiple)
</pre>

<pre><b>-p</b> | <b>--prompt</b>
Prompt if there are multiple matching releases
</pre>

<pre><b>-c</b> <i>&lt;COUNTRY&gt;</i> | <b>--country</b> <i>&lt;COUNTRY&gt;</i>
Filter releases by country
</pre>
 <h2>See Also</h2>
<p>whipper(1), whipper-cd(1), whipper-cd-rip(1)</p> <h2>Author</h2>
<p>Louis-Philippe Véronneau</p>
