---
title: "hime-phoa2d(1)"
name: "hime-phoa2d"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hime-phoa2d/"
description: "hime-phoa2d, hime-phod2a – hime's Bopomofo tools"
---

<p>hime-phoa2d, hime-phod2a – hime's Bopomofo tools</p> <h2>SYNOPSIS</h2>
<pre><code>hime-phoa2d
hime-phod2a</code></pre><h2>DESCRIPTION</h2>
<p><b>hime-phoa2d</b> converts $HOME/.config/hime/pho.tab.src to $HOME/.config/hime/pho.tab, which is used by Bopomofo and Tsin input methods.</p>
<p><b>hime-phod2a</b> converts $HOME/.config/hime/pho.tab to $HOME/.config/hime/pho.tab.src, which may be edited by users.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>HIME_NO_RELOAD</dt> 
<dd>Tell hime server do not reload data after execution of hime-phoa2d.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>hime</b>(1).</p> <h2>AUTHOR</h2>
<p>hime-phoa2d and hime-phod2a were written by Edward Der-Hua Liu &lt;cp76@csie.nctu.edu.tw&gt;.</p>
