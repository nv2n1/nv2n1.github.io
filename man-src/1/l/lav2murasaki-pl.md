---
title: "lav2murasaki.pl(1)"
name: "lav2murasaki-pl"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lav2murasaki-pl/"
description: "lav2murasaki.pl – convert a LAV file (ie: from Blastz) into a Murasaki set of files"
---

<p>lav2murasaki.pl -- convert a LAV file (ie: from Blastz) into a Murasaki set of files</p> <h2>SYNOPSIS</h2>
<pre><code>lav2murasaki.pl [options] &lt;input file&gt;</code></pre><h2>OPTIONS</h2>
<p>--ungapped|-u =&gt; LAV files have &quot;gapped regions&quot; composed of &quot;ungapped regions&quot;. Using this option creates 1 anchor for each ungapped region (this also provides a .bitscore file, as each ungapped region contains a percent identity field).</p>
<p>--verbose|-v =&gt; More verbose output to stdout. Can be applied up to 3 times (anything beyond 1 gets messy though, as each anchor gets 1 line of output).</p> <h2>COMMENTS</h2>
<p>You and Toadofsky make beautiful music!</p>
