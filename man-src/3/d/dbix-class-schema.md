---
title: "DBIx::Class::Schema(3)"
name: "dbix-class-schema"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema/"
description: "DBIx::Class::Schema – composable schemas"
---

<p>DBIx::Class::Schema – composable schemas</p> <h2>SYNOPSIS</h2>
<pre><code>  package Library::Schema;
  use base qw/DBIx::Class::Schema/;
  # load all Result classes in Library/Schema/Result/
  __PACKAGE__-&gt;load_namespaces();
  package Library::Schema::Result::CD;
  use base qw/DBIx::Class::Core/;
  __PACKAGE__-&gt;load_components(qw/InflateColumn::DateTime/); # for example
  __PACKAGE__-&gt;table('cd');
  # Elsewhere in your code:
  my $schema1 = Library::Schema-&gt;connect(
    $dsn,
    $user,
    $password,
    { AutoCommit =&gt; 1 },
  );
  my $schema2 = Library::Schema-&gt;connect($coderef_returning_dbh);
  # fetch objects using Library::Schema::Result::DVD
  my $resultset = $schema1-&gt;resultset('DVD')-&gt;search( ... );
  my @dvd_objects = $schema2-&gt;resultset('DVD')-&gt;search( ... );</code></pre><h2>DESCRIPTION</h2>
<p>Creates database classes based on a schema. This is the recommended way to use DBIx::Class and allows you to use more than one concurrent connection with your classes.</p>
<p>NB: If you're used to Class::DBI it's worth reading the &quot;SYNOPSIS&quot; carefully, as DBIx::Class does things a little differently. Note in particular which module inherits off which.</p> <h2>SETUP METHODS</h2> <h3>load_namespaces</h3>
<dl> 
<dt>Arguments: %options?</dt> 

</dl>

<pre>  package MyApp::Schema;
  __PACKAGE__-&gt;load_namespaces();
  __PACKAGE__-&gt;load_namespaces(
     result_namespace =&gt; 'Res',
     resultset_namespace =&gt; 'RSet',
     default_resultset_class =&gt; '+MyApp::Othernamespace::RSet',
  );
</pre>
<p>With no arguments, this method uses Module::Find to load all of the Result and ResultSet classes under the namespace of the schema from which it is called. For example, &quot;My::Schema&quot; will by default find and load Result classes named &quot;My::Schema::Result::*&quot; and ResultSet classes named &quot;My::Schema::ResultSet::*&quot;.</p>
<p>ResultSet classes are associated with Result class of the same name. For example, &quot;My::Schema::Result::CD&quot; will get the ResultSet class &quot;My::Schema::ResultSet::CD&quot; if it is present.</p>
<p>Both Result and ResultSet namespaces are configurable via the &quot;result_namespace&quot; and &quot;resultset_namespace&quot; options.</p>
<p>Another option, &quot;default_resultset_class&quot; specifies a custom default ResultSet class for Result classes with no corresponding ResultSet.</p>
<p>All of the namespace and classname options are by default relative to the schema classname. To specify a fully-qualified name, prefix it with a literal &quot;+&quot;. For example, &quot;+Other::NameSpace::Result&quot;.</p>
<p><i>Warnings</i></p>
<p>You will be warned if ResultSet classes are discovered for which there are no matching Result classes like this:</p>

<pre>  load_namespaces found ResultSet class $classname with no corresponding Result class
</pre>
<p>If a ResultSource instance is found to already have a ResultSet class set using resultset_class to some other class, you will be warned like this:</p>

<pre>  We found ResultSet class '$rs_class' for '$result_class', but it seems
  that you had already set '$result_class' to use '$rs_set' instead
</pre>
<p><i>Examples</i></p>

<pre>  # load My::Schema::Result::CD, My::Schema::Result::Artist,
  #    My::Schema::ResultSet::CD, etc...
  My::Schema-&gt;load_namespaces;
  # Override everything to use ugly names.
  # In this example, if there is a My::Schema::Res::Foo, but no matching
  #   My::Schema::RSets::Foo, then Foo will have its
  #   resultset_class set to My::Schema::RSetBase
  My::Schema-&gt;load_namespaces(
    result_namespace =&gt; 'Res',
    resultset_namespace =&gt; 'RSets',
    default_resultset_class =&gt; 'RSetBase',
  );
  # Put things in other namespaces
  My::Schema-&gt;load_namespaces(
    result_namespace =&gt; '+Some::Place::Results',
    resultset_namespace =&gt; '+Another::Place::RSets',
  );
</pre>
<p>To search multiple namespaces for either Result or ResultSet classes, use an arrayref of namespaces for that option. In the case that the same result (or resultset) class exists in multiple namespaces, later entries in the list of namespaces will override earlier ones.</p>

<pre>  My::Schema-&gt;load_namespaces(
    # My::Schema::Results_C::Foo takes precedence over My::Schema::Results_B::Foo :
    result_namespace =&gt; [ 'Results_A', 'Results_B', 'Results_C' ],
    resultset_namespace =&gt; [ '+Some::Place::RSets', 'RSets' ],
  );
</pre> <h3>load_classes</h3>
<dl> 
<dt>Arguments: @classes?, { $namespace =&gt; [ @classes ] }+</dt> 

</dl>
<p>&quot;load_classes&quot; is an alternative method to &quot;load_namespaces&quot;, both of which serve similar purposes, each with different advantages and disadvantages. In the general case you should use &quot;load_namespaces&quot;, unless you need to be able to specify that only specific classes are loaded at runtime.</p>
<p>With no arguments, this method uses Module::Find to find all classes under the schema's namespace. Otherwise, this method loads the classes you specify (using use), and registers them (using &quot;register_class&quot;).</p>
<p>It is possible to comment out classes with a leading &quot;#&quot;, but note that perl will think it's a mistake (trying to use a comment in a qw list), so you'll need to add &quot;no warnings 'qw';&quot; before your load_classes call.</p>
<p>If any classes found do not appear to be Result class files, you will get the following warning:</p>

<pre>   Failed to load $comp_class. Can't find source_name method. Is
   $comp_class really a full DBIC result class? Fix it, move it elsewhere,
   or make your load_classes call more specific.
</pre>
<p>Example:</p>

<pre>  My::Schema-&gt;load_classes(); # loads My::Schema::CD, My::Schema::Artist,
                              # etc. (anything under the My::Schema namespace)
  # loads My::Schema::CD, My::Schema::Artist, Other::Namespace::Producer but
  # not Other::Namespace::LinerNotes nor My::Schema::Track
  My::Schema-&gt;load_classes(qw/ CD Artist #Track /, {
    Other::Namespace =&gt; [qw/ Producer #LinerNotes /],
  });
</pre> <h3>storage_type</h3>
<dl> 
<dt>Arguments: $storage_type|{$storage_type, \%args}</dt> 
 
<dt>Return Value: $storage_type|{$storage_type, \%args}</dt> 
 
<dt>Default value: DBIx::Class::Storage::DBI</dt> 

</dl>
<p>Set the storage class that will be instantiated when &quot;connect&quot; is called. If the classname starts with &quot;::&quot;, the prefix &quot;DBIx::Class::Storage&quot; is assumed by &quot;connect&quot;.</p>
<p>You want to use this to set subclasses of DBIx::Class::Storage::DBI in cases where the appropriate subclass is not autodetected.</p>
<p>If your storage type requires instantiation arguments, those are defined as a second argument in the form of a hashref and the entire value needs to be wrapped into an arrayref or a hashref. We support both types of refs here in order to play nice with your Config::[class] or your choice. See DBIx::Class::Storage::DBI::Replicated for an example of this.</p> <h3>exception_action</h3>
<dl> 
<dt>Arguments: $code_reference</dt> 
 
<dt>Return Value: $code_reference</dt> 
 
<dt>Default value: None</dt> 

</dl>
<p>When &quot;throw_exception&quot; is invoked and &quot;exception_action&quot; is set to a code reference, this reference will be called instead of &quot;throw&quot; in DBIx::Class::Exception, with the exception message passed as the only argument.</p>
<p>Your custom throw code <b>must</b> rethrow the exception, as &quot;throw_exception&quot; is an integral part of DBIC's internal execution control flow.</p>
<p>Example:</p>

<pre>   package My::Schema;
   use base qw/DBIx::Class::Schema/;
   use My::ExceptionClass;
   __PACKAGE__-&gt;exception_action(sub { My::ExceptionClass-&gt;throw(@_) });
   __PACKAGE__-&gt;load_classes;
   # or:
   my $schema_obj = My::Schema-&gt;connect( .... );
   $schema_obj-&gt;exception_action(sub { My::ExceptionClass-&gt;throw(@_) });
</pre> <h3>stacktrace</h3>
<dl> 
<dt>Arguments: boolean</dt> 

</dl>
<p>Whether &quot;throw_exception&quot; should include stack trace information. Defaults to false normally, but defaults to true if $ENV{DBIC_TRACE} is true.</p> <h3>sqlt_deploy_hook</h3>
<dl> 
<dt>Arguments: $sqlt_schema</dt> 

</dl>
<p>An optional sub which you can declare in your own Schema class that will get passed the SQL::Translator::Schema object when you deploy the schema via &quot;create_ddl_dir&quot; or &quot;deploy&quot;.</p>
<p>For an example of what you can do with this, see &quot;Adding Indexes And Functions To Your SQL&quot; in DBIx::Class::Manual::Cookbook.</p>
<p>Note that sqlt_deploy_hook is called by &quot;deployment_statements&quot;, which in turn is called before &quot;deploy&quot;. Therefore the hook can be used only to manipulate the SQL::Translator::Schema object before it is turned into SQL fed to the database. If you want to execute post-deploy statements which can not be generated by SQL::Translator, the currently suggested method is to overload &quot;deploy&quot; and use dbh_do.</p> <h2>METHODS</h2> <h3>connect</h3>
<dl> 
<dt>Arguments: @connectinfo</dt> 
 
<dt>Return Value: $new_schema</dt> 

</dl>
<p>Creates and returns a new Schema object. The connection info set on it is used to create a new instance of the storage backend and set it on the Schema object.</p>
<p>See &quot;connect_info&quot; in DBIx::Class::Storage::DBI for DBI-specific syntax on the @connectinfo argument, or DBIx::Class::Storage in general.</p>
<p>Note that &quot;connect_info&quot; expects an arrayref of arguments, but &quot;connect&quot; does not. &quot;connect&quot; wraps its arguments in an arrayref before passing them to &quot;connect_info&quot;.</p>
<p><i>Overloading</i></p>
<p>&quot;connect&quot; is a convenience method. It is equivalent to calling $schema-&gt;clone-&gt;connection(@connectinfo). To write your own overloaded version, overload &quot;connection&quot; instead.</p> <h3>resultset</h3>
<dl> 
<dt>Arguments: $source_name</dt> 
 
<dt>Return Value: $resultset</dt> 

</dl>

<pre>  my $rs = $schema-&gt;resultset('DVD');
</pre>
<p>Returns the DBIx::Class::ResultSet object for the registered source name.</p> <h3>sources</h3>
<dl> 
<dt>Return Value: @source_names</dt> 

</dl>

<pre>  my @source_names = $schema-&gt;sources;
</pre>
<p>Lists names of all the sources registered on this Schema object.</p> <h3>source</h3>
<dl> 
<dt>Arguments: $source_name</dt> 
 
<dt>Return Value: $result_source</dt> 

</dl>

<pre>  my $source = $schema-&gt;source('Book');
</pre>
<p>Returns the DBIx::Class::ResultSource object for the registered source name.</p> <h3>class</h3>
<dl> 
<dt>Arguments: $source_name</dt> 
 
<dt>Return Value: $classname</dt> 

</dl>

<pre>  my $class = $schema-&gt;class('CD');
</pre>
<p>Retrieves the Result class name for the given source name.</p> <h3>txn_do</h3>
<dl> 
<dt>Arguments: $coderef, @coderef_args?</dt> 
 
<dt>Return Value: The return value of $coderef</dt> 

</dl>
<p>Executes $coderef with (optional) arguments @coderef_args atomically, returning its result (if any). Equivalent to calling $schema-&gt;storage-&gt;txn_do. See &quot;txn_do&quot; in DBIx::Class::Storage for more information.</p>
<p>This interface is preferred over using the individual methods &quot;txn_begin&quot;, &quot;txn_commit&quot;, and &quot;txn_rollback&quot; below.</p>
<p>WARNING: If you are connected with &quot;AutoCommit =&gt; 0&quot; the transaction is considered nested, and you will still need to call &quot;txn_commit&quot; to write your changes when appropriate. You will also want to connect with auto_savepoint =&gt; 1 to get partial rollback to work, if the storage driver for your database supports it.</p>
<p>Connecting with &quot;AutoCommit =&gt; 1&quot; is recommended.</p> <h3>txn_scope_guard</h3>
<p>Runs &quot;txn_scope_guard&quot; on the schema's storage. See &quot;txn_scope_guard&quot; in DBIx::Class::Storage.</p> <h3>txn_begin</h3>
<p>Begins a transaction (does nothing if AutoCommit is off). Equivalent to calling $schema-&gt;storage-&gt;txn_begin. See &quot;txn_begin&quot; in DBIx::Class::Storage for more information.</p> <h3>txn_commit</h3>
<p>Commits the current transaction. Equivalent to calling $schema-&gt;storage-&gt;txn_commit. See &quot;txn_commit&quot; in DBIx::Class::Storage for more information.</p> <h3>txn_rollback</h3>
<p>Rolls back the current transaction. Equivalent to calling $schema-&gt;storage-&gt;txn_rollback. See &quot;txn_rollback&quot; in DBIx::Class::Storage for more information.</p> <h3>storage</h3>
<pre>  my $storage = $schema-&gt;storage;
</pre>
<p>Returns the DBIx::Class::Storage object for this Schema. Grab this if you want to turn on SQL statement debugging at runtime, or set the quote character. For the default storage, the documentation can be found in DBIx::Class::Storage::DBI.</p> <h3>populate</h3>
<dl> 
<dt>Arguments: $source_name, [ \@column_list, \@row_values+ ] | [ \%col_data+ ]</dt> 
 
<dt>Return Value: \@result_objects (scalar context) | @result_objects (list context)</dt> 

</dl>
<p>A convenience shortcut to &quot;populate&quot; in DBIx::Class::ResultSet. Equivalent to:</p>

<pre> $schema-&gt;resultset($source_name)-&gt;populate([...]);
</pre>
<dl> 
<dt>NOTE</dt> 
<dd>The context of this method call has an important effect on what is submitted to storage. In void context data is fed directly to fastpath insertion routines provided by the underlying storage (most often &quot;execute_for_fetch&quot; in DBI), bypassing the new and insert calls on the Result class, including any augmentation of these methods provided by components. For example if you are using something like DBIx::Class::UUIDColumns to create primary keys for you, you will find that your PKs are empty. In this case you will have to explicitly force scalar or list context in order to create those values.</dd>
</dl> <h3>connection</h3>
<dl> 
<dt>Arguments: @args</dt> 
 
<dt>Return Value: $new_schema</dt> 

</dl>
<p>Similar to &quot;connect&quot; except sets the storage object and connection data in-place on the Schema class. You should probably be calling &quot;connect&quot; to get a proper Schema object instead.</p>
<p><i>Overloading</i></p>
<p>Overload &quot;connection&quot; to change the behaviour of &quot;connect&quot;.</p> <h3>compose_namespace</h3>
<dl> 
<dt>Arguments: $target_namespace, $additional_base_class?</dt> 
 
<dt>Return Value: $new_schema</dt> 

</dl>
<p>For each DBIx::Class::ResultSource in the schema, this method creates a class in the target namespace (e.g. $target_namespace::CD, $target_namespace::Artist) that inherits from the corresponding classes attached to the current schema.</p>
<p>It also attaches a corresponding DBIx::Class::ResultSource object to the new $schema object. If $additional_base_class is given, the new composed classes will inherit from first the corresponding class from the current schema then the base class.</p>
<p>For example, for a schema with My::Schema::CD and My::Schema::Artist classes,</p>

<pre>  $schema-&gt;compose_namespace('My::DB', 'Base::Class');
  print join (', ', @My::DB::CD::ISA) . &quot;\n&quot;;
  print join (', ', @My::DB::Artist::ISA) .&quot;\n&quot;;
</pre>
<p>will produce the output</p>

<pre>  My::Schema::CD, Base::Class
  My::Schema::Artist, Base::Class
</pre> <h3>svp_begin</h3>
<p>Creates a new savepoint (does nothing outside a transaction). Equivalent to calling $schema-&gt;storage-&gt;svp_begin. See &quot;svp_begin&quot; in DBIx::Class::Storage for more information.</p> <h3>svp_release</h3>
<p>Releases a savepoint (does nothing outside a transaction). Equivalent to calling $schema-&gt;storage-&gt;svp_release. See &quot;svp_release&quot; in DBIx::Class::Storage for more information.</p> <h3>svp_rollback</h3>
<p>Rollback to a savepoint (does nothing outside a transaction). Equivalent to calling $schema-&gt;storage-&gt;svp_rollback. See &quot;svp_rollback&quot; in DBIx::Class::Storage for more information.</p> <h3>clone</h3>
<dl> 
<dt>Arguments: %attrs?</dt> 
 
<dt>Return Value: $new_schema</dt> 

</dl>
<p>Clones the schema and its associated result_source objects and returns the copy. The resulting copy will have the same attributes as the source schema, except for those attributes explicitly overridden by the provided %attrs.</p> <h3>throw_exception</h3>
<dl> 
<dt>Arguments: $message</dt> 

</dl>
<p>Throws an exception. Obeys the exemption rules of DBIx::Class::Carp to report errors from outer-user's perspective. See &quot;exception_action&quot; for details on overriding this method's behavior. If &quot;stacktrace&quot; is turned on, &quot;throw_exception&quot;'s default behavior will provide a detailed stack trace.</p> <h3>deploy</h3>
<dl> 
<dt>Arguments: \%sqlt_args, $dir</dt> 

</dl>
<p>Attempts to deploy the schema to the current storage using SQL::Translator.</p>
<p>See &quot;METHODS&quot; in SQL::Translator for a list of values for &quot;\%sqlt_args&quot;. The most common value for this would be &quot;{ add_drop_table =&gt; 1 }&quot; to have the SQL produced include a &quot;DROP TABLE&quot; statement for each table created. For quoting purposes supply &quot;quote_identifiers&quot;.</p>
<p>Additionally, the DBIx::Class parser accepts a &quot;sources&quot; parameter as a hash ref or an array ref, containing a list of source to deploy. If present, then only the sources listed will get deployed. Furthermore, you can use the &quot;add_fk_index&quot; parser parameter to prevent the parser from creating an index for each FK.</p> <h3>deployment_statements</h3>
<dl> 
<dt>Arguments: See &quot;deployment_statements&quot; in DBIx::Class::Storage::DBI</dt> 
 
<dt>Return Value: $listofstatements</dt> 

</dl>
<p>A convenient shortcut to &quot;$self-&gt;storage-&gt;deployment_statements($self, @args)&quot;. Returns the statements used by &quot;deploy&quot; and &quot;deploy&quot; in DBIx::Class::Storage.</p> <h3>create_ddl_dir</h3>
<dl> 
<dt>Arguments: See &quot;create_ddl_dir&quot; in DBIx::Class::Storage::DBI</dt> 

</dl>
<p>A convenient shortcut to &quot;$self-&gt;storage-&gt;create_ddl_dir($self, @args)&quot;.</p>
<p>Creates an SQL file based on the Schema, for each of the specified database types, in the given directory.</p> <h3>ddl_filename</h3>
<dl> 
<dt>Arguments: $database-type, $version, $directory, $preversion</dt> 
 
<dt>Return Value: $normalised_filename</dt> 

</dl>

<pre>  my $filename = $table-&gt;ddl_filename($type, $version, $dir, $preversion)
</pre>
<p>This method is called by &quot;create_ddl_dir&quot; to compose a file name out of the supplied directory, database type and version number. The default file name format is: &quot;$dir$schema-$version-$type.sql&quot;.</p>
<p>You may override this method in your schema if you wish to use a different format.</p>

<pre> WARNING
 Prior to DBIx::Class version 0.08100 this method had a different signature:
    my $filename = $table-&gt;ddl_filename($type, $dir, $version, $preversion)
 In recent versions variables $dir and $version were reversed in order to
 bring the signature in line with other Schema/Storage methods. If you
 really need to maintain backward compatibility, you can do the following
 in any overriding methods:
    ($dir, $version) = ($version, $dir) if ($DBIx::Class::VERSION &lt; 0.08100);
</pre> <h3>thaw</h3>
<p>Provided as the recommended way of thawing schema objects. You can call &quot;Storable::thaw&quot; directly if you wish, but the thawed objects will not have a reference to any schema, so are rather useless.</p> <h3>freeze</h3>
<p>This doesn't actually do anything beyond calling nfreeze, it is just provided here for symmetry.</p> <h3>dclone</h3>
<dl> 
<dt>Arguments: $object</dt> 
 
<dt>Return Value: dcloned $object</dt> 

</dl>
<p>Recommended way of dcloning DBIx::Class::Row and DBIx::Class::ResultSet objects so their references to the schema object (which itself is <b>not</b> cloned) are properly maintained.</p> <h3>schema_version</h3>
<p>Returns the current schema class' $VERSION in a normalised way.</p> <h3>register_class</h3>
<dl> 
<dt>Arguments: $source_name, $component_class</dt> 

</dl>
<p>This method is called by &quot;load_namespaces&quot; and &quot;load_classes&quot; to install the found classes into your Schema. You should be using those instead of this one.</p>
<p>You will only need this method if you have your Result classes in files which are not named after the packages (or all in the same file). You may also need it to register classes at runtime.</p>
<p>Registers a class which isa DBIx::Class::ResultSourceProxy. Equivalent to calling:</p>

<pre>  $schema-&gt;register_source($source_name, $component_class-&gt;result_source_instance);
</pre> <h3>register_source</h3>
<dl> 
<dt>Arguments: $source_name, $result_source</dt> 

</dl>
<p>This method is called by &quot;register_class&quot;.</p>
<p>Registers the DBIx::Class::ResultSource in the schema with the given source name.</p> <h3>unregister_source</h3>
<dl> 
<dt>Arguments: $source_name</dt> 

</dl>
<p>Removes the DBIx::Class::ResultSource from the schema for the given source name.</p> <h3>register_extra_source</h3>
<dl> 
<dt>Arguments: $source_name, $result_source</dt> 

</dl>
<p>As &quot;register_source&quot; but should be used if the result class already has a source and you want to register an extra one.</p> <h3>compose_connection (DEPRECATED)</h3>
<dl> 
<dt>Arguments: $target_namespace, @db_info</dt> 
 
<dt>Return Value: $new_schema</dt> 

</dl>
<p>DEPRECATED. You probably wanted compose_namespace.</p>
<p>Actually, you probably just wanted to call connect.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
