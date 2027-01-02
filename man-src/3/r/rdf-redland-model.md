---
title: "RDF::Redland::Model(3)"
name: "rdf-redland-model"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-redland-model/"
description: "RDF::Redland::Model – Redland RDF Model Class"
---

<p>RDF::Redland::Model – Redland RDF Model Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Redland;
  my $storage=new RDF::Redland::Storage("hashes", "test", "new='yes',hash-type='memory'");
  my $model=new RDF::Redland::Model($storage, "");
  ...
  my(@sources)=$model-&gt;targets($predicate_node, $object_node);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Manipulate the RDF model.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>new STORAGE OPTIONS_STRING</dt> 
 
<dt>new_with_options STORAGE OPTIONS_HASH</dt> 
<dd>Create a new RDF::Redland::Model object using RDF::Redland::Storage object <i>STORAGE</i> with a options. The options can be given either as a string in the first form as <i>OPTIONS_STRING</i>. The options take the form key1='value1',key2='value2'. The quotes are required. In the second case <i>OPTIONS_HASH</i> is a reference to a Perl hash of options.</dd> 
<dt>new_from_model MODEL</dt> 
<dd>Create a new model from an existing RDF::Redland::Model <i>MODEL</i> (copy constructor).</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>size</dt> 
<dd>Return the size of the model (number of statements).</dd> 
<dt>sync</dt> 
<dd>Synchronise the model to the underlying storage.</dd> 
<dt>add SUBJECT PREDICATE OBJECT</dt> 
<dd>Add a new statement to the model with <i>SUBJECT</i>, <i>PREDICATE</i> and <i>OBJECT</i>. These can be RDF::Redland::Node, RDF::Redland::URI or perl URI objects.</dd> 
<dt>add_typed_literal_statement SUBJECT PREDICATE STRING [XML_LANGUAGE [DATATYPE]]</dt> 
<dd>Add a new statement to the model containing a typed literal string object <i>STRING</i> with (optional) XML language (xml:lang attribute) <i>XML_LANGUAGE</i> and (optional) datatype URI <i>DATATYPE</i>. <i>XML_LANGUAGE</i> or <i>DATATYPE</i> can either or both be set to undef.</dd> 
<dt>add_statement STATEMENT [CONTEXT] | NODE NODE NODE [CONTEXT]</dt> 
<dd>Add RDF::Redland::Statement <i>STATEMENT</i> or the statement formed by <i>NODE NODE NODE</i> to the model. If the optional <i>CONTEXT</i> is given, associate it with that context. Any of <i>NODE</i> or <i>CONTEXT</i> can be a RDF::Redland::Node, RDF::Redland::URI or perl URI object.</dd> 
<dt>add_statements STREAM [CONTEXT]</dt> 
<dd>Add the statements from the RDF::Redland::Stream <i>STREAM</i> to the model. If the optional <i>CONTEXT</i> is given, associate it with that context. <i>CONTEXT</i> can be a RDF::Redland::Node, RDF::Redland::URI or perl URI object.</dd> 
<dt>remove_statement STATEMENT [CONTEXT] | NODE NODE NODE [CONTEXT]</dt> 
<dd>Remove RDF::Redland::Statement <i>STATEMENT</i> or the statement formed by <i>NODE NODE NODE</i> from the model. If the optional <i>CONTEXT</i> is given, remove only the statement stored with that context. Any of <i>NODE</i> or <i>CONTEXT</i> can be a RDF::Redland::Node, RDF::Redland::URI or perl URI object.</dd> 
<dt>remove_context_statements CONTEXT</dt> 
<dd>Remove all RDF::Redland::Statement <i>STATEMENT</i>s from the model with the given <i>CONTEXT</i> context. <i>CONTEXT</i> can be a RDF::Redland::Node, RDF::Redland::URI or perl URI object.</dd> 
<dt>contains_statement STATEMENT</dt> 
<dd>Return non 0 if the model contains RDF::Redland::Statement <i>STATEMENT</i>.</dd> 
<dt>as_stream [CONTEXT]</dt> 
<dd>Return a new RDF::Redland::Stream object seralising the entire model, or just those statements with <i>CONTEXT</i>, as RDF::Redland::Statement objects. If given, <i>CONTEXT</i> can be a RDF::Redland::Node, RDF::Redland::URI or perl URI object.</dd> 
<dt>find_statements STATEMENT [CONTEXT]</dt> 
<dd>Find all matching statements in the model matching partial RDF::Redland::Statement <i>STATEMENT</i> (any of the subject, predicate, object RDF::Redland::Node can be undef). If <i>CONTEXT</i> is given, finds statements only in that context. <p>In an array context, returns an array of the matching RDF::Redland::Statement objects. In a scalar context, returns the RDF::Redland::Stream object representing the results.</p> </dd> 
<dt>sources ARC TARGET</dt> 
<dd>Get all source RDF::Redland::Node objects for a given arc <i>ARC</i>, target <i>TARGET</i>&gt; RDF::Redland::Node objects as a list of RDF::Redland::Node objects.</dd> 
<dt>arcs SOURCE TARGET</dt> 
<dd>Get all arc RDF::Redland::Node objects for a given source <i>SOURCE</i>, target <i>TARGET</i> RDF::Redland::Node objects as a list of RDF::Redland::Node objects.</dd> 
<dt>targets SOURCE ARC</dt> 
<dd>Get all target RDF::Redland::Node objects for a given source <i>SOURCE</i>, arc <i>ARC</i> RDF::Redland::Node objects as a list of RDF::Redland::Node objects.</dd> 
<dt>sources_iterator ARC TARGET</dt> 
<dd>Get all source RDF::Redland::Node objects for a given arc <i>ARC</i>, target <i>TARGET</i> RDF::Redland::Node objects as an RDF::Redland::Iterator or undef on failure.</dd> 
<dt>arcs_iterator SOURCE TARGET</dt> 
<dd>Get all arc RDF::Redland::Node objects for a given source <i>SOURCE</i>, target <i>TARGET</i> RDF::Redland::Node objects as an RDF::Redland::Iterator or undef on failure.</dd> 
<dt>targets_iterator SOURCE ARC</dt> 
<dd>Get all target RDF::Redland::Node objects for a given source <i>SOURCE</i>, arc <i>ARC</i> RDF::Redland::Node objects as an RDF::Redland::Iterator or undef on failure.</dd> 
<dt>source ARC TARGET</dt> 
<dd>Get one source RDF::Redland::Node object that matches a given arc <i>ARC</i>, target <i>TARGET</i> RDF::Redland::Node objects or undef if there is no match.</dd> 
<dt>arc SOURCE TARGET</dt> 
<dd>Get one arc RDF::Redland::Node object that matches a given source <i>SOURCE</i>, target <i>TARGET</i> RDF::Redland::Node objects or undef if there is no match.</dd> 
<dt>target SOURCE ARC</dt> 
<dd>Get one target RDF::Redland::Node object that matches a given source <i>SOURCE</i>, arc <i>ARC</i> RDF::Redland::Node objects or undef if there is no match.</dd> 
<dt>contexts</dt> 
<dd>Get all context RDF::Redland::Node objects in the model</dd> 
<dt>feature URI [VALUE]</dt> 
<dd>Get/set a model feature. The feature is named via RDF::Redland::URI <i>URI</i> and the value is a RDF::Redland::Node. If <i>VALUE</i> is given, the feature is set to that value, otherwise the current value is returned.</dd> 
<dt>query_execute QUERY</dt> 
<dd>Execute the <i>QUERY</i> RDF::Redland::Query against the model returning a result set RDF::Redland::QueryResults or undef on failure.</dd> 
<dt>load URI [SYNTAX-NAME [ MIME-TYPE [SYNTAX-URI [HANDLER ]]]</dt> 
<dd>Load content from <i>URI</i> into the model, guessing the parser.</dd> 
<dt>to_string [BASE-URI [SYNTAX-NAME [ MIME-TYPE [SYNTAX-URI]]]</dt> 
<dd>Serialize the model to a syntax. If no serializer name is given, the default serializer RDF/XML is used.</dd>
</dl> <h2>OLDER METHODS</h2>
<dl> 
<dt>serialise</dt> 
 
<dt>serialize</dt> 
<dd>Return a new RDF::Redland::Stream object seralising the model as RDF::Redland::Statement objects. Replaced by as_stream to reduce confusion with the RDF::Redland::Serializer class.</dd>
</dl> <h2>SEE ALSO</h2>
<p>RDF::Redland::Storage, RDF::Redland::Node and RDF::Redland::Statement</p> <h2>AUTHOR</h2>
<p>Dave Beckett - http://www.dajobe.org/</p>
