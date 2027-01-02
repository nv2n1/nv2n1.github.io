---
title: "DBIx::DBStag::Constraint(3)"
name: "dbix-dbstag-constraint"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-dbstag-constraint/"
description: "DBIx::DBStag::Constraint – recursive structure for representing query constraints"
---

<p>DBIx::DBStag::Constraint – recursive structure for representing query constraints</p>  <h2>DESCRIPTION</h2>
<p>A constraint is a recursive structure for representing query constraints;</p>

<pre>  AND ---  x=1
    \
     \---- OR   ---  y&gt;2
            \
             \-----  boolfunc(z)
</pre>
<p>A constraint is either a bool (AND, OR, NOT) with &gt;0 children, or it can be a leaf node representing an atomic constraint</p>
<p>the constraint corresponds to a SQLTemplate option block; eg</p>

<pre>  [ name LIKE &amp;name&amp; ]
  [ name =&gt; &amp;name&amp; ]
  [ start &gt; &amp;min_start&amp; ]
  [ start =&gt; &amp;start&amp; ]
  [ somefunc(&amp;x&amp;) ]
  [ somefunc(&amp;x&amp;, &amp;y&amp;) ]
  [ somefunc(t.col, &amp;x&amp;, &amp;y&amp;) =&gt; &amp;z&amp; ]
</pre>
<p>the constraint consists of an operator (represented by =&gt; in the option block). If no =&gt; is present, then it is a simple variable binding.</p>
<p>A constraint can consist of multiple variable bindings</p> <h2>WEBSITE</h2>
<p>&lt;http://stag.sourceforge.net&gt;</p> <h2>AUTHOR</h2>
<p>Chris Mungall &lt;<i>cjm@fruitfly.org</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003 Chris Mungall</p>
<p>This module is free software. You may distribute this module under the same terms as perl itself</p>
