---
title: "GO::Model::Relationship(3)"
name: "go-model-relationship"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-model-relationship/"
description: "GO::Model::Relationship – a relationship between two GO::Model::Terms"
---

<pre>  GO::Model::Relationship - relationship between two terms
</pre>  <h2>DESCRIPTION</h2>
<p>a relationship between two GO::Model::Terms</p>
<p>relationships can be thought of as <b>statements</b> or sentences of the form</p>

<pre>  SUBJECT-TERM PREDICATE OBJECT-TERM
</pre>
<p>for example,</p>

<pre>  &quot;dog&quot; IS_A &quot;animal&quot;
  &quot;G-Protein coupled receptor&quot; IS_A &quot;transmembrane receptor&quot;
</pre>
<p>Statements have a <b>subject</b> (i.e. the subject of the sentence/statement), a predicate/relationship-type and an <b>object</b> (i.e. the object of the sentence/statement)</p>
<p>Relationships can also be seen as arcs in a directed graph, with the subject being equivalent to the child, and the object equivalent to the parent. The arc is labeled with the predicate/relationship-type.</p>
<p>A Relationship object currently does not contain an actual pointer to a GO::Model::Term object. Instead it stores the ID of that term. This is intended to be used in conjunction with the Graph object, or with the database.</p> <h3>subject_acc</h3>
<pre> Title   : subject_acc
 Usage   : $obj-&gt;subject_acc($newid)
 Usage   : $currid = $obj-&gt;subject_acc()
 Synonyms: subj_acc, acc2, child_acc
 Function: gets or sets the identifier for the child/subject term
 Example : 
 Returns : value of subject_acc (string)
 Args    : on set, new value (string)
</pre>
<p>All Relationships can be thought of &quot;subject-predicate-object&quot; statements. The statement is *about* the subject, and states something about the relationship *to* the object.</p>
<p>For example, the if we have a Relationship:</p>

<pre>  cell
    ^
    |
    | [part_of]
    |
 cell nucleus
</pre>
<p>This is a statement about cell nuclei in general, so &quot;cell nucleus&quot; is the subject (sometimes called the child node). The Relationship tells us that all cell nuclei are part_of some cell, so the object of the relationship (sometimes called the parent node) is &quot;cell&quot;</p> <h3>object_acc</h3>
<pre> Title   : object_acc
 Usage   : $obj-&gt;object_acc($newid)
 Usage   : $currid = $obj-&gt;object_acc()
 Synonyms: obj_acc, acc1, parent_acc
 Function: gets or sets the identifier for the parent/object term
 Example : 
 Returns : value of object_acc (string)
 Args    : on set, new value (string)
 See Also: subj_acc
</pre> <h3>type</h3>
<pre> Title   : type
 Usage   : $obj-&gt;type($newval)
 Usage   : $currval = $obj-&gt;type()
 Synonyms: 
 Function: gets or sets the relationship type (a string)
 Example : 
 Returns : value of type (string)
 Args    : on set, new value (string)
</pre>
<p>Currently any string is allowed; in future the type string may be constrained to come from a controlled vocabulary of relationship types</p>
