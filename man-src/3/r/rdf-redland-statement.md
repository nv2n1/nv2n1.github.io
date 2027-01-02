---
title: "RDF::Redland::Statement(3)"
name: "rdf-redland-statement"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-redland-statement/"
description: "RDF::Redland::Statement – Redland RDF Statement Class"
---

<p>RDF::Redland::Statement – Redland RDF Statement Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Redland;
  my $statement1=new RDF::Redland::Statement($statement);
  my $statement2=new RDF::Redland::Statement($subject,$predicate,$object);
  ...
  if($statement-&gt;subject-&gt;equals($node)) { 
    ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>Manipulate RDF statements which comprise three RDF::Redland::Node objects. Also used for <i>partial</i> statements which can have empty parts and are used for matching statements in statement queries of the model - see the RDF::Redland::Model.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>new NODE NODE NODE|STATEMENT</dt> 
<dd>Create a new statement from nodes or copy an existing statement. <p>If three <i>NODE</i>s are given, make a new statement from them. Each Node can be a Redland::RDF:Node, a Redland::RDF::URI, a perl URI or a string literal. Otherwise <i>STATEMENT</i> must be an existing statement to copy.</p> </dd> 
<dt>clone</dt> 
<dd>Copy a RDF::Redland::Statement.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>subject [SUBJECT]</dt> 
<dd>Get/set the statement subject. When a RDF::Redland::Node <i>SUBJECT</i> is given, sets the subject of the statement, otherwise returns a reference to the statement RDF::Redland::Node subject.</dd> 
<dt>predicate [PREDICATE]</dt> 
<dd>Get/set the statement predicate. When RDF::Redland::Node <i>PREDICATE</i> is given, sets the predicate of the statement, otherwise returns a reference to the statement RDF::Redland::Node predicate.</dd> 
<dt>object [OBJECT]</dt> 
<dd>Get/set the statement object. When RDF::Redland::Node <i>OBJECT</i> is given, sets the object of the statement, otherwise returns a reference to the statement RDF::Redland::Node object.</dd> 
<dt>as_string</dt> 
<dd>Return the statement formatted as a string (UTF-8 encoded).</dd> 
<dt>equals STATEMENT</dt> 
<dd>Return non zero if this statement is equal to STATEMENT</dd>
</dl> <h2>OLD METHODS</h2>
<dl> 
<dt>new_from_nodes SUBJECT PREDICATE OBJECT</dt> 
<dd>Create a new RDF::Redland::Statement with the given RDF::Redland::Node objects as parts (or undef when empty for a <i>partial</i> statement). Use instead:  <pre>  $a=new RDF::Redland::Statement($subject, $predicate, $object);
    </pre> </dd> 
<dt>new_from_statement STATEMENT</dt> 
<dd>Create a new RDF::Redland::Statement object from RDF::Redland::Statement <i>STATEMENT</i> (copy constructor). Use instead:  <pre>  $s=$old_statement-&gt;clone;
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>RDF::Redland::Node</p> <h2>AUTHOR</h2>
<p>Dave Beckett - http://www.dajobe.org/</p>
