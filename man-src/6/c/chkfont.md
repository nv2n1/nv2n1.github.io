---
title: "chkfont(6)"
name: "chkfont"
section: "6"
letter: "c"
url: "/docs/linux/man/6-chkfont/"
description: "chkfont – checks figlet 2.0 and up font files for format errors"
---

<p>chkfont – checks figlet 2.0 and up font files for format errors</p>
 <h2>SYNOPSIS</h2>
<pre><code>chkfont [ fontfile ]</code></pre><h2>DESCRIPTION</h2>
<p>This program checks figlet 2.0 and up font files for format errors. It also looks for signs of common problems and gives warnings. chkfont does not modify font files.</p>
 <h2>EXAMPLES</h2>
<p>To use <b>chkfont</b> on the &quot;big&quot; font</p> <p><b>example% chkfont /usr/share/figlet/big.flf</b></p>
  <h2>BUGS</h2>
<p>Doesn't work on compressed font files.</p>
 <h2>AUTHORS</h2>
<p>chkfont was written by Glenn Chappell &lt;ggc@uiuc.edu&gt;</p>
<p>This manual page was written by Jonathon Abbott for the Debian Project.</p>
 <h2>SEE ALSO</h2>
<p><b>figlet</b>(6), <b>showfigfonts</b>(6), <b>figlist</b>(6)</p>
