---
title: "Bio::MAGE::Association(3)"
name: "bio-mage-association"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-mage-association/"
description: "Bio::MAGE::Association"
---

<h2>Bio::MAGE::Association</h2> <h3>SYNOPSIS</h3>
<pre>  use Bio::MAGE::Association qw(:CARD);
  # creating an empty instance
  my $association = Bio::MAGE::Association-&gt;new();
  # populating the instance in the constructor
  my $association = Bio::MAGE::Association-&gt;new(self=&gt;$assoc_end1,
                                                       other=&gt;$assoc_end2);
  # setting and retrieving the association ends
  my $self_end = $association-&gt;self();
  $association-&gt;self($value);
  my $other_end = $association-&gt;other();
  $association-&gt;other($value);
</pre> <h3>DESCRIPTION</h3>
<p>This class holds the two association ends for each UML association. &quot;self&quot; is the end nearest the class of interest, while &quot;other&quot; is the end furthest away. The ends are of type &quot;Bio::MAGE::Association::End&quot;.</p> <h3>CARDINALITY</h3>
<p>Associations in UML have a &quot;cardinality&quot; that determines how many objects can be associated. In the &quot;Bio::MAGE::Association&quot; modulte, &quot;cardinality&quot; has two primary dimensions: <b>optional</b> or <b>required</b>, and <b>single</b> or <b>list</b>. So there are four combinations of the two dimensions:</p>
<ul> <li>0..1 <p>This is an <b>optional</b> <b>single</b> association, meaning it can have one object associated, but it is optional.</p> </li> <li>1 <p>This is a <b>required</b> <b>single</b> association, meaning it <b>must</b> have exactly one object associated.</p> </li> <li>0..N <p>This is an <b>optional</b> <b>list</b> association, meaning it can have many objects associated.</p> </li> <li>1..N <p>This is an <b>required</b> <b>list</b> association, meaning it must have <b>at</b> <b>least</b> one object, but it <b>may</b> have many.</p> </li>
</ul>
<p>There are four constants defined in this module for handling the cardinalities, and they can be imported into an application using the <b>CARD</b> import tag:</p>

<pre>  use Bio::MAGE::Association qw(:CARD);
</pre>
<p>The four constants are: <b>CARD_0_OR_1</b>, <b>CARD_1</b>, <b>CARD_0_TO_N</b>, and <b>CARD_1_TO_N</b>.</p> <h2>Bio::MAGE::Association::End</h2> <h3>SYNOPSIS</h3>
<pre>  use Bio::MAGE::Association qw(:CARD);
  # creating an empty instance
  my $assoc_end = Bio::MAGE::Association::End-&gt;new();
  # populating the instance in the constructor
  my $assoc_end = Bio::MAGE::Association::End-&gt;new(
                                                name=&gt;$name,
                                                is_ref=&gt;$bool,
                                                cardinality=&gt;CARD_0_TO_N,
                                                class_name=&gt;$class_name,
                                                documentation=&gt;$doc_string,
                                                rank=&gt;$rank,
                                                ordered=&gt;$bool,
                                               );
  # setting and retrieving object attributes
  my $name = $assoc_end-&gt;name();
  $assoc_end-&gt;name($value);
  my $is_ref = $assoc_end-&gt;is_ref();
  $assoc_end-&gt;is_ref($value);
  my $cardinality = $assoc_end-&gt;cardinality();
  $assoc_end-&gt;cardinality($value);
  my $class_name = $assoc_end-&gt;class_name();
  $assoc_end-&gt;class_name($value);
  my $documentation = $assoc_end-&gt;documentation();
  $assoc_end-&gt;documentation($value);
  my $rank = $assoc_end-&gt;rank();
  $assoc_end-&gt;rank($value);
  my $ordered = $assoc_end-&gt;ordered();
  $assoc_end-&gt;ordered($value);
  #
  # Utility methods
  #
  # does this end of list cardinality (0..N or 1..N)
  my $bool = $assoc_end-&gt;is_list();
</pre> <h3>DESCRIPTION</h3>
<p>This class stores the information in a single UML association end.</p>
