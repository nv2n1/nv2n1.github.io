---
title: "GO::Model::Xref(3)"
name: "go-model-xref"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-model-xref/"
description: "GO::Model::Xref – represents a cross reference to an external database."
---

<pre>  GO::Model::Xref - cross reference to an external database
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $xrefs = $term-&gt;dbxref_list();
  foreach my $xref (@$xrefs) P
    printf "Term %s has an xref %s:%s\n", 
            $term-&gt;name, $xref-&gt;xref_key, $xref-&gt;dbname;
  }</code></pre><h2>DESCRIPTION</h2>
<p>represents a cross reference to an external database. an Xref is made up of a key (ie the accession number, or whatever the value of the unique field being keyed off of is) and a database name. this should theorerically be enough to uniquely identify any databased entity.</p> <h2>NOTES</h2>
<p>Like all the GO::Model::* classes, this uses accessor methods to get or set the attributes. by using the accessor method without any arguments gets the value of the attribute. if you pass in an argument, then the attribuet will be set according to that argument.</p>
<p>for instance</p>

<pre>  # this sets the value of the attribute
  $my_object-&gt;attribute_name(&quot;my value&quot;);
  # this gets the value of the attribute
  $my_value = $my_object-&gt;attribute_name();
</pre> <h3>xref_key</h3>
<pre>  Alias   - acc
  Alias   - accession
  Usage   -
  Returns -
  Args    -
 accessor: gets/sets the key/id of the cross reference
</pre> <h3>xref_keytype</h3>
<pre>  Usage   -
  Returns -
  Args    -
 accessor: gets/sets the key/id type of the cross reference
</pre> <h3>as_str</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre> <h3>xref_dbname</h3>
<pre>  Alias   - dbname
  Usage   -
  Returns -
  Args    -
 accessor: gets/sets the database name of the cross reference
</pre>
<p>must be a valid database name</p> <h3>xref_desc</h3>
<pre>  Alias   - name
  Usage   -
  Returns -
  Args    -
 accessor: gets/sets the description of the accession no
</pre>
<p>useful for interpro</p> <h3>to_xml</h3>
<pre>  Usage   - print $xref-&gt;to_xml()
  Returns - string
  Args    - indent [integer]
</pre>
<p>XML representation; you probably shouldn't call this directly, this will be called by entities that own xrefs</p>
