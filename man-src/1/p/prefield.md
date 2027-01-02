---
title: "prefield(1)"
name: "prefield"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prefield/"
description: "prefield – prepare input file for 'muplot' to plot 2-d fields by arrows"
---

<p>prefield – prepare input file for 'muplot' to plot 2-d fields by arrows</p> <h2>SYNOPSIS</h2>
<pre><code>prefield &lt;file&gt; &lt;scale&gt; x y F_x F_y</code></pre><h2>DESCRIPTION</h2>
<p>prefield will prepare input file for 'muplot' to plot 2-d fields by arrows</p>
<p>Example:</p>
<p>On running &quot;prefield test.dat 20 1 2 5 6&quot; the source file 'test.dat' will be read, and a field-data file will be produced with the 1st and 2nd columns being the x and y space-positions like in the source file, whereas the fields F_x and F_y are calculated from the values in the 5th and 6th columns of the source data multiplied by the second command line option, which means in this example a 20-fold magnification.</p>
<p>Use '-' as file name to read from &lt;stdin&gt; and write to &lt;stdout&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1997, 2001, 2005, 2007, 2009, 2011-2012 Dimitar Ivanov</p>
<p>License: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
