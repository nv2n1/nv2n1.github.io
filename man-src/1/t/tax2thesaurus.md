---
title: "tax2thesaurus(1)"
name: "tax2thesaurus"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tax2thesaurus/"
description: "tax2thesaurus – indented taxonomy to thesaurus"
---

<p>tax2thesaurus – indented taxonomy to thesaurus</p> <h2>SYNOPSIS</h2>
<pre><code> tax2thesaurus file.tax &gt; file.the</code></pre><h2>DESCRIPTION</h2>
<p>A top term &quot;_top&quot; is added to the taxonomy.</p> <h3>example of the taxonomy format</h3>
<pre> science
   physics
      dynamics
   math
      algebra
      trignometry
 literature
</pre> <h3>Correspondent output</h3>
<pre> science
 BT  _top
 #lev 1
 
 physics
 BT  science
 #lev 2
 
 dynamics
 BT  physics
 #lev 3
 
 math
 BT  science
 #lev 2
 
 algebra
 BT  math
 #lev 3
 
 trignometry
 BT  math
 #lev 3
 
 literature
 BT  _top
 #lev 1
</pre> <h2>AUTHOR</h2>
<p>J.Joao Almeida, jj@di.uminho.pt</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
