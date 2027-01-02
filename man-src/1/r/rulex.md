---
title: "rulex(1)"
name: "rulex"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rulex/"
description: "rulex – Simple Russian text markup utility for better pronunciation"
---

<p>rulex – Simple Russian text markup utility for better pronunciation</p> <h2>SYNOPSIS</h2>
<pre><code>rulex &lt;dictionary&gt; [&lt;logfile&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>rulex</b> reads text from standard input, markups it according to specified dictionary and writes to the standard output. It is generally intended for use in conjunction with the <b>ru_tts</b> speech synthesizer or pronunciation database testing.</p>
<p>The first command line argument specifies path to the pronunciation database. It is mandatory. The second argument is optional. It specifies file where all unknown words will be collected.</p> <h2>SEE ALSO</h2>
<p><b>lexholder-ru</b>(1), <b>ru_tts</b>(1).</p> <h2>AUTHOR</h2>
<p>Igor B. Poretsky &lt;poretsky@mlbox.ru&gt;.</p>
