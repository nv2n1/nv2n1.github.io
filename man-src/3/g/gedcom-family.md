---
title: "Gedcom::Family(3)"
name: "gedcom-family"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gedcom-family/"
description: "Gedcom::Family – a module to manipulate GEDCOM families"
---

<p>Gedcom::Family – a module to manipulate GEDCOM families</p>
<p>Version 1.22 - 15th November 2019</p> <h2>SYNOPSIS</h2>
<pre><code>  use Gedcom::Family;
  my @rel = $f-&gt;husband;
  my @rel = $f-&gt;wife;
  my @rel = $f-&gt;parents;
  my $nch = $f-&gt;number_of_children;
  my @rel = $f-&gt;children;
  my @rel = $f-&gt;boys;
  my @rel = $f-&gt;girls;
  $f-&gt;add_husband($i);
  $f-&gt;add_wife($i);
  $f-&gt;add_child($i);</code></pre><h2>DESCRIPTION</h2>
<p>A selection of subroutines to handle families in a GEDCOM file.</p>
<p>Derived from Gedcom::Record.</p> <h2>HASH MEMBERS</h2>
<p>None.</p> <h2>METHODS</h2>
<p>None yet.</p> <h3>Individual functions</h3>
<pre>  my @rel = $f-&gt;husband;
  my @rel = $f-&gt;wife;
  my @rel = $f-&gt;parents;
  my @rel = $f-&gt;children;
  my @rel = $f-&gt;boys;
  my @rel = $f-&gt;girls;
</pre>
<p>Return a list of individuals from family $f.</p>
<p>Each function, even those with a singular name such as <b>husband()</b>, returns a list of individuals holding that relation in $f.</p> <h3>number_of_children</h3>
<pre>  my $nch = $f-&gt;number_of_children;
</pre>
<p>Return the number of children in the family, as specified or from counting.</p> <h3>Add functions</h3>
<pre>  $f-&gt;add_husband($i);
  $f-&gt;add_wife($i);
  $f-&gt;add_child($i);
</pre>
<p>Add the specified individual to the family in the appropriate position.</p>
<p>These functions also take care of the references from the individual back to the family, and are to be preferred to the low level addition functions which do not do this.</p>
