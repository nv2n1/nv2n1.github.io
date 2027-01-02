---
title: "RkEndBun(3)"
name: "rkendbun"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkendbun/"
description: "RkEndBun – terminate kana-kanji conversion"
---

<p><b><i>RkEndBun</i></b> - terminate kana-kanji conversion</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkEndBun(cxnum, mode)
int cxnum;
int mode;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkEndBun</i> releases the area that has been used for kana-kanji conversion. <i>mode</i> is a flag that specifies whether to enable learning on the basis of the conversion result. A value of <b><i>1</i></b> enables learning with reference to the current candidate.</p> <h2>SEE ALSO</h2>
<p><b><i>RkBgnBun</i></b>(3)</p>
