---
title: "Gedcom::Grammar(3)"
name: "gedcom-grammar"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gedcom-grammar/"
description: "Gedcom::Grammar – a module to manipulate GEDCOM grammars"
---

<p>Gedcom::Grammar – a module to manipulate GEDCOM grammars</p>
<p>Version 1.22 - 15th November 2019</p> <h2>SYNOPSIS</h2>
<pre><code>  use Gedcom::Grammar;
  my $st = $grammar-&gt;structure("GEDCOM");
  my @sgr = $grammar-&gt;item("DATE");
  my @items = $grammar-&gt;valid_items;
  my $min = $grammar-&gt;min;
  my $max = $grammar-&gt;max;
  my @items = $grammar-&gt;items;</code></pre><h2>DESCRIPTION</h2>
<p>A selection of subroutines to handle the grammar of a GEDCOM file.</p>
<p>Derived from Gedcom::Item.</p> <h2>HASH MEMBERS</h2>
<p>Some of the more important hash members are:</p> <h3>$grammar-&gt;{top}</h3>
<p>The top of the grammar tree.</p> <h3>$grammar-&gt;{top}{structures}</h3>
<p>A reference to a hash mapping the names of all structures to the grammar objects.</p> <h2>METHODS</h2> <h3>structures</h3>
<pre>  my $st = $grammar-&gt;structure(&quot;GEDCOM&quot;);
</pre>
<p>Return the grammar item of the specified structure, if it exists, or undef.</p> <h3>item</h3>
<pre>  my @sgr = $grammar-&gt;item(&quot;DATE&quot;);
</pre>
<p>Return a list of the possible grammar items of the specified sub-item, if it exists.</p> <h3>min</h3>
<pre>  my $min = $grammar-&gt;min;
</pre>
<p>Return the minimum permissible number of $grammar items</p> <h3>max</h3>
<pre>  my $max = $grammar-&gt;max;
</pre>
<p>Return the maximum permissible number of $grammar items</p> <h3>items</h3>
<pre>  my @items = $grammar-&gt;items;
</pre>
<p>Return a list of tags of the grammar's sub-items</p> <h3>valid_items</h3>
<pre>  my @items = $grammar-&gt;valid_items;
</pre>
<p>Return a hash detailing all the valid sub-items of the grammar item. The key is the tag of the sub-item and the value is an array of hashes with three members:</p>

<pre>  grammar =&gt; the sub-item grammar
  min     =&gt; the minimum permissible number of these sub-items
  max     =&gt; the maximum permissible number of these sub-items
</pre>
