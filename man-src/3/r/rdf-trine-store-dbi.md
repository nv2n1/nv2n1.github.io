---
title: "RDF::Trine::Store::DBI(3)"
name: "rdf-trine-store-dbi"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-store-dbi/"
description: "RDF::Trine::Store::DBI – Persistent RDF storage based on DBI"
---

<p>RDF::Trine::Store::DBI – Persistent RDF storage based on DBI</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Store::DBI version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Trine::Store::DBI;
  
  my $user = 'me';
  my $pass = 'secret';
  my $modelname = 'mymodel';
  # First, construct a DBI connection to your database
  my $dsn = "DBI:mysql:database=perlrdf";
  my $dbh = DBI-&gt;connect( $dsn, $user, $pass );
  
  # Second, create a new Store object with the database connection
  # and specifying (by name) which model in the Store you want to use
  my $store = RDF::Trine::Store::DBI-&gt;new( $modelname, $dbh );
  
  # Finally, wrap the Store objec into a Model, and use it to access your data
  my $model = RDF::Trine::Model-&gt;new($store);
  print $model-&gt;size . " RDF statements in store\n";</code></pre><h2>DESCRIPTION</h2>
<p>RDF::Trine::Store::DBI provides a persistent triple-store using the DBI module.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Store class.</p>
<dl> 
<dt>&quot;new ( $model_name, $dbh )&quot;</dt> 
 
<dt>&quot;new ( $model_name, $dsn, $user, $pass )&quot;</dt> 
<dd>Returns a new storage object using the supplied arguments to construct a DBI object for the underlying database.</dd> 
<dt>&quot;new_with_config ( $hashref )&quot;</dt> 
<dd>Returns a new storage object configured with a hashref with certain keys as arguments. <p>The &quot;storetype&quot; key must be &quot;DBI&quot; for this backend.</p> <p>These keys should also be used:</p> </dd>
</dl> <dl> 
<dt>&quot;name&quot;</dt> 
<dd>The name of the model.</dd> 
<dt>&quot;dsn&quot;</dt> 
<dd>The DBI Data Source Name for the underlying database.</dd> 
<dt>&quot;username&quot;</dt> 
<dd>The username of the database user.</dd> 
<dt>&quot;password&quot;</dt> 
<dd>The password of the database user.</dd>
</dl> 
<dl> 
<dt>&quot;new_with_object ( $dbi_db )&quot;</dt> 
<dd>Initialize the store with a DBI::db object.</dd> 
<dt>&quot;nuke&quot;</dt> 
<dd>Permanently removes the store and its data. Note that because of this module's use of the Redland schema, removing a store with this method will only delete the Statements table and remove the model's entry in the Models table. The node entries in the Literals, Bnodes, and Resources tables will still exist.</dd> 
<dt>&quot;supports ( [ $feature ] )&quot;</dt> 
<dd>If $feature is specified, returns true if the feature is supported by the store, false otherwise. If $feature is not specified, returns a list of supported features.</dd> 
<dt>&quot;temporary_store&quot;</dt> 
 
<dt>&quot;clear_restrictions&quot;</dt> 
<dd>Clear's the restrictions put on the binding of node types to the different statement positions. By default, the subject position is restricted to resources and blank nodes, and the predicate position to only resources. Calling this method will allow any node type in any statement position.</dd> 
<dt>&quot;get_statements ($subject, $predicate, $object [, $context] )&quot;</dt> 
<dd>Returns a stream object of all statements matching the specified subject, predicate and objects. Any of the arguments may be undef to match any value.</dd> 
<dt>&quot;get_pattern ( $bgp [, $context] )&quot;</dt> 
<dd>Returns a stream object of all bindings matching the specified graph pattern.</dd> 
<dt>&quot;get_contexts&quot;</dt> 
<dd>Returns an RDF::Trine::Iterator over the RDF::Trine::Node objects comprising the set of contexts of the stored quads.</dd> 
<dt>&quot;add_statement ( $statement [, $context] )&quot;</dt> 
<dd>Adds the specified $statement to the underlying model.</dd> 
<dt>&quot;remove_statement ( $statement [, $context])&quot;</dt> 
<dd>Removes the specified $statement from the underlying model.</dd> 
<dt>&quot;remove_statements ( $subject, $predicate, $object [, $context])&quot;</dt> 
<dd>Removes the specified $statement from the underlying model.</dd> 
<dt>&quot;count_statements ($subject, $predicate, $object)&quot;</dt> 
<dd>Returns a count of all the statements matching the specified subject, predicate and objects. Any of the arguments may be undef to match any value.</dd> 
<dt>&quot;add_uri ( $uri, $named, $format )&quot;</dt> 
<dd>Addsd the contents of the specified $uri to the model. If $named is true, the data is added to the model using $uri as the named context.</dd> 
<dt>&quot;add_string ( $data, $base_uri, $named, $format )&quot;</dt> 
<dd>Addsd the contents of $data to the model. If $named is true, the data is added to the model using $base_uri as the named context.</dd> 
<dt>&quot;add_statement ( $statement )&quot;</dt> 
<dd>Adds the specified $statement to the underlying model.</dd> 
<dt>&quot;remove_statement ( $statement )&quot;</dt> 
<dd>Removes the specified $statement from the underlying model.</dd> 
<dt>&quot;variable_columns ( $var )&quot;</dt> 
<dd>Given a variable name, returns the set of column aliases that store the values for the column (values for Literals, URIs, and Blank Nodes).</dd> 
<dt>&quot;add_variable_values_joins&quot;</dt> 
<dd>Modifies the query by adding LEFT JOINs to the tables in the database that contain the node values (for literals, resources, and blank nodes).</dd> 
<dt>&quot;_mysql_hash ( $data )&quot;</dt> 
<dd>Returns a hash value for the supplied $data string. This value is computed using the same algorithm that Redland's mysql storage backend uses.</dd> 
<dt>&quot;_mysql_node_hash ( $node )&quot;</dt> 
<dd>Returns a hash value (computed by &quot;_mysql_hash&quot; for the supplied $node. The hash value is based on the string value of the node and the node type.</dd> 
<dt>&quot;statements_table&quot;</dt> 
<dd>Returns the name of the Statements table.</dd> 
<dt>&quot;statements_prefix&quot;</dt> 
<dd>Returns the prefix for the underlying Statements database table.</dd> 
<dt>&quot;set_statements_prefix ( $prefix )&quot;</dt> 
<dd>Sets the prefix for the underlying Statements database table.</dd> 
<dt>&quot;model_name&quot;</dt> 
<dd>Returns the name of the underlying model.</dd> 
<dt>&quot;make_private_predicate_view ( $prefix, @preds )&quot;</dt> 
 
<dt>&quot;dbh&quot;</dt> 
<dd>Returns the underlying DBI database handle.</dd> 
<dt>&quot;init&quot;</dt> 
<dd>Creates the necessary tables in the underlying database.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
