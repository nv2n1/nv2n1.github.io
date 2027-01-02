---
title: "Gedcom::Individual(3)"
name: "gedcom-individual"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gedcom-individual/"
description: "Gedcom::Individual – a module to manipulate GEDCOM individuals"
---

<p>Gedcom::Individual – a module to manipulate GEDCOM individuals</p>
<p>Version 1.22 - 15th November 2019</p> <h2>SYNOPSIS</h2>
<pre><code>  use Gedcom::Individual;
  my $name = $i-&gt;name;
  my $cased_name = $i-&gt;cased_name;
  my $surname = $i-&gt;surname;
  my $given_names = $i-&gt;given_names;
  my $soundex = $i-&gt;soundex;
  my $sex = $i-&gt;sex;
  my @rel = $i-&gt;father;
  my @rel = $i-&gt;mother;
  my @rel = $i-&gt;parents;
  my @rel = $i-&gt;husband;
  my @rel = $i-&gt;wife;
  my @rel = $i-&gt;spouse;
  my @rel = $i-&gt;siblings;
  my @rel = $i-&gt;half_siblings;
  my @rel = $i-&gt;brothers;
  my @rel = $i-&gt;half_brothers;
  my @rel = $i-&gt;sisters;
  my @rel = $i-&gt;half_sisters;
  my @rel = $i-&gt;children;
  my @rel = $i-&gt;sons;
  my @rel = $i-&gt;daughters;
  my @rel = $i-&gt;descendents;
  my @rel = $i-&gt;ancestors;
  my $ok  = $i-&gt;delete;
  my @fam = $i-&gt;famc;
  my @fam = $i-&gt;fams;</code></pre><h2>DESCRIPTION</h2>
<p>A selection of subroutines to handle individuals in a GEDCOM file.</p>
<p>Derived from Gedcom::Record.</p> <h2>HASH MEMBERS</h2>
<p>None.</p> <h2>METHODS</h2> <h3>name</h3>
<pre>  my $name = $i-&gt;name;
</pre>
<p>Return the name of the individual, with spaces normalised.</p> <h3>cased_name</h3>
<pre>  my $cased_name = $i-&gt;cased_name;
</pre>
<p>Return the name of the individual, with spaces normalised, and surname in upper case.</p> <h3>surname</h3>
<pre>  my $surname = $i-&gt;surname;
</pre>
<p>Return the surname of the individual.</p> <h3>given_names</h3>
<pre>  my $given_names = $i-&gt;given_names;
</pre>
<p>Return the given names of the individual, with spaces normalised.</p> <h3>soundex</h3>
<pre>  my $soundex = $i-&gt;soundex;
</pre>
<p>Return the soundex code of the individual. This function is only available if <i>Text::Soundex.pm</i> is available.</p> <h3>sex</h3>
<pre>  my $sex = $i-&gt;sex;
</pre>
<p>Return the sex of the individual, &quot;M&quot;, &quot;F&quot; or &quot;U&quot;.</p> <h3>Individual functions</h3>
<pre>  my @rel = $i-&gt;father;
  my @rel = $i-&gt;mother;
  my @rel = $i-&gt;parents;
  my @rel = $i-&gt;husband;
  my @rel = $i-&gt;wife;
  my @rel = $i-&gt;spouse;
  my @rel = $i-&gt;siblings;
  my @rel = $i-&gt;half_siblings;
  my @rel = $i-&gt;older_siblings;
  my @rel = $i-&gt;younger_siblings;
  my @rel = $i-&gt;brothers;
  my @rel = $i-&gt;half_brothers;
  my @rel = $i-&gt;sisters;
  my @rel = $i-&gt;half_sisters;
  my @rel = $i-&gt;children;
  my @rel = $i-&gt;sons;
  my @rel = $i-&gt;daughters;
  my @rel = $i-&gt;descendents;
  my @rel = $i-&gt;ancestors;
</pre>
<p>Return a list of individuals related to $i.</p>
<p>Each function, even those with a singular name such as <b>father()</b>, returns a list of individuals holding that relation to $i.</p>
<p>More complex relationships can easily be found using the map function. eg:</p>

<pre>  my @grandparents = map { $_-&gt;parents } $i-&gt;parents;
</pre> <h3>delete</h3>
<pre>  my $ok  = $i-&gt;delete;
</pre>
<p>Delete $i from the data structure.</p>
<p>This function will also set $i to undef. This is to remind you that the individual cannot be used again.</p>
<p>Returns true if $i was successfully deleted.</p> <h3>Family functions</h3>
<pre>  my @fam = $i-&gt;famc;
  my @fam = $i-&gt;fams;
</pre>
<p>Return a list of families to which $i belongs.</p>
<p><b>famc()</b> returns those families in which $i is a child. <b>fams()</b> returns those families in which $i is a spouse.</p>
