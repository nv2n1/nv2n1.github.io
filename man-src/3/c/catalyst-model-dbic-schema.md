---
title: "Catalyst::Model::DBIC::Schema(3)"
name: "catalyst-model-dbic-schema"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-model-dbic-schema/"
description: "Catalyst::Model::DBIC::Schema – DBIx::Class::Schema Model Class"
---

<p>Catalyst::Model::DBIC::Schema – DBIx::Class::Schema Model Class</p> <h2>SYNOPSIS</h2>
<p>First, prepare your database schema using DBIx::Class, see Catalyst::Helper::Model::DBIC::Schema for how to generate a DBIx::Class::Schema from your database using the Helper script, and DBIx::Class::Schema::Loader::Base.</p><p>A typical usage of the helper script would be:</p><pre><code>    script/myapp_create.pl model FilmDB DBIC::Schema MyApp::Schema::FilmDB \
        create=static dbi:mysql:filmdb dbusername dbpass \
        quote_names=1</code></pre><p>If you are unfamiliar with DBIx::Class, see DBIx::Class::Manual::Intro first.</p><p>These examples assume that you already have a schema called "MyApp::Schema::FilmDB", which defines some Result classes for tables in "MyApp::Schema::FilmDB::Result::Actor" and "MyApp::Schema::FilmDB::Result::Film". Either created by the helper script (as shown above) or manually.</p><p>The helper also creates a Model in "lib/MyApp/Model/FilmDB.pm", if you already have a schema you can create just the Model using:</p><pre><code>    script/myapp_create.pl model FilmDB DBIC::Schema MyApp::Schema::FilmDB
        dbi:mysql:filmdb dbusername dbpass</code></pre><p>The connect_info is optional and will be hardcoded into the Model if provided. It's better to configure it in your Catalyst config file, which will also override any hardcoded config, see "connect_info" for examples.</p><p>Now you have a working Model which accesses your separate DBIC Schema. This can be used/accessed in the normal Catalyst manner, via "$c-&gt;model()":</p><pre><code>  my $db_model = $c-&gt;model('FilmDB');         # a Catalyst::Model
  my $dbic     = $c-&gt;model('FilmDB')-&gt;schema; # the actual DBIC object</code></pre><p>There is also a shortcut, which returns a DBIx::Class::ResultSet directly, instead of a Catalyst::Model:</p><pre><code>  my $rs = $c-&gt;model('FilmDB::Actor');</code></pre><p>See DBIx::Class::ResultSet to find out more about which methods can be called on ResultSets.</p><p>You can also define your own ResultSet methods to encapsulate the database/business logic of your applications. These go into, for example, "lib/MyApp/Schema/FilmDB/ResultSet/Actor.pm". The class must inherit from DBIx::Class::ResultSet and is automatically loaded.</p><p>Then call your methods like any other DBIx::Class::ResultSet method:</p><pre><code>    $c-&gt;model('FilmDB::Actor')-&gt;SAG_members</code></pre><h3>Some examples:</h3><pre><code>  # to access schema methods directly:
  $c-&gt;model('FilmDB')-&gt;schema-&gt;source(...);
  # to access the source object, resultset, and class:
  $c-&gt;model('FilmDB')-&gt;source(...);
  $c-&gt;model('FilmDB')-&gt;resultset(...);
  $c-&gt;model('FilmDB')-&gt;class(...);
  # For resultsets, there's an even quicker shortcut:
  $c-&gt;model('FilmDB::Actor')
  # is the same as $c-&gt;model('FilmDB')-&gt;resultset('Actor')
  # To get the composed schema for making new connections:
  my $newconn = $c-&gt;model('FilmDB')-&gt;composed_schema-&gt;connect(...);
  # Or the same thing via a convenience shortcut:
  my $newconn = $c-&gt;model('FilmDB')-&gt;connect(...);
  # or, if your schema works on different storage drivers:
  my $newconn = $c-&gt;model('FilmDB')-&gt;composed_schema-&gt;clone();
  $newconn-&gt;storage_type('::LDAP');
  $newconn-&gt;connection(...);
  # and again, a convenience shortcut
  my $newconn = $c-&gt;model('FilmDB')-&gt;clone();
  $newconn-&gt;storage_type('::LDAP');
  $newconn-&gt;connection(...);</code></pre><p>To set up authentication, see "Setting up DBIC authentication" below.</p><h2>DESCRIPTION</h2>
<p>This is a Catalyst Model for DBIx::Class::Schema-based Models. See the documentation for Catalyst::Helper::Model::DBIC::Schema for information on generating these Models via Helper scripts.</p>
<p>When your Catalyst app starts up, a thin Model layer is created as an interface to your DBIC Schema. It should be clearly noted that the model object returned by &quot;$c-&gt;model('FilmDB')&quot; is NOT itself a DBIC schema or resultset object, but merely a wrapper proving methods to access the underlying schema.</p>
<p>In addition to this model class, a shortcut class is generated for each source in the schema, allowing easy and direct access to a resultset of the corresponding type. These generated classes are even thinner than the model class, providing no public methods but simply hooking into Catalyst's <b>model()</b> accessor via the ACCEPT_CONTEXT mechanism. The complete contents of each generated class is roughly equivalent to the following:</p>

<pre>  package MyApp::Model::FilmDB::Actor
  sub ACCEPT_CONTEXT {
      my ($self, $c) = @_;
      $c-&gt;model('FilmDB')-&gt;resultset('Actor');
  }
</pre>
<p>In short, there are three techniques available for obtaining a DBIC resultset object:</p>

<pre>  # the long way
  my $rs = $c-&gt;model('FilmDB')-&gt;schema-&gt;resultset('Actor');
  # using the shortcut method on the model object
  my $rs = $c-&gt;model('FilmDB')-&gt;resultset('Actor');
  # using the generated class directly
  my $rs = $c-&gt;model('FilmDB::Actor');
</pre>
<p>In order to add methods to a DBIC resultset, you cannot simply add them to the source (row, table) definition class; you must define a separate custom resultset class. This is just a matter of making a &quot;lib/MyApp/Schema/ResultSet/Actor.pm&quot; class that inherits from DBIx::Class::ResultSet, if you are using &quot;load_namespaces&quot; in DBIx::Class::Schema, the default for helper script generated schemas.</p>
<p>See &quot;Predefined searches&quot; in DBIx::Class::Manual::Cookbook for information on definining your own DBIx::Class::ResultSet classes for use with &quot;load_classes&quot; in DBIx::Class::Schema, the old default.</p> <h2>CONFIG PARAMETERS</h2> <h3>schema_class</h3>
<p>This is the classname of your DBIx::Class::Schema Schema. It needs to be findable in @INC, but it does not need to be inside the &quot;Catalyst::Model::&quot; namespace. This parameter is required.</p> <h3>connect_info</h3>
<p>This is a hashref or arrayref of connection parameters, which are specific to your &quot;storage_type&quot; (see your storage type documentation for more details). If you only need one parameter (e.g. the DSN), you can just pass a string.</p>
<p>This is not required if &quot;schema_class&quot; already has connection information defined inside itself (which isn't highly recommended, but can be done.)</p>
<p>For DBIx::Class::Storage::DBI, which is the only supported &quot;storage_type&quot; in DBIx::Class at the time of this writing, the parameters are your dsn, username, password, and connect options hashref.</p>
<p>See &quot;connect_info&quot; in DBIx::Class::Storage::DBI for a detailed explanation of the arguments supported.</p>
<p>Examples:</p>

<pre>  connect_info =&gt; {
    dsn =&gt; 'dbi:Pg:dbname=mypgdb',
    user =&gt; 'postgres',
    password =&gt; ''
  }
  connect_info =&gt; {
    dsn =&gt; 'dbi:SQLite:dbname=foo.db',
    on_connect_do =&gt; [
      'PRAGMA synchronous = OFF',
    ]
  }
  connect_info =&gt; {
    dsn =&gt; 'dbi:Pg:dbname=mypgdb',
    user =&gt; 'postgres',
    password =&gt; '',
    pg_enable_utf8 =&gt; 1,
    on_connect_do =&gt; [
      'some SQL statement',
      'another SQL statement',
    ],
  }
</pre>
<p>Or using Config::General:</p>

<pre>    &lt;Model::FilmDB&gt;
        schema_class   MyApp::Schema::FilmDB
        traits Caching
        &lt;connect_info&gt;
            dsn   dbi:Pg:dbname=mypgdb
            user   postgres
            password &quot;&quot;
            auto_savepoint 1
            quote_names 1
            on_connect_do   some SQL statement
            on_connect_do   another SQL statement
        &lt;/connect_info&gt;
        user_defined_schema_accessor foo
    &lt;/Model::FilmDB&gt;
</pre>
<p>or</p>

<pre>    &lt;Model::FilmDB&gt;
        schema_class   MyApp::Schema::FilmDB
        connect_info   dbi:SQLite:dbname=foo.db
    &lt;/Model::FilmDB&gt;
</pre>
<p>Or using YAML:</p>

<pre>  Model::MyDB:
      schema_class: MyDB
      traits: Caching
      connect_info:
          dsn: dbi:Oracle:mydb
          user: mtfnpy
          password: mypass
          LongReadLen: 1000000
          LongTruncOk: 1
          on_connect_call: 'datetime_setup'
          quote_names: 1
</pre>
<p>The old arrayref style with hashrefs for DBI then DBIx::Class options is also supported:</p>

<pre>  connect_info =&gt; [
    'dbi:Pg:dbname=mypgdb',
    'postgres',
    '',
    {
      pg_enable_utf8 =&gt; 1,
    },
    {
      auto_savepoint =&gt; 1,
      on_connect_do =&gt; [
        'some SQL statement',
        'another SQL statement',
      ],
    }
  ]
</pre> <h3>traits</h3>
<p>Array of Traits to apply to the instance. Traits are Moose::Roles.</p>
<p>They are relative to the &quot;MyApp::TraitFor::Model::DBIC::Schema::&quot;, then the &quot;Catalyst::TraitFor::Model::DBIC::Schema::&quot; namespaces, unless prefixed with &quot;+&quot; in which case they are taken to be a fully qualified name. E.g.:</p>

<pre>    traits Caching
    traits +MyApp::TraitFor::Model::Foo
</pre>
<p>A new instance is created at application time, so any consumed required attributes, coercions and modifiers will work.</p>
<p>Traits are applied at &quot;COMPONENT&quot; in Catalyst::Component time using CatalystX::Component::Traits.</p>
<p>&quot;ref $self&quot; will be an anon class if any traits are applied, &quot;$self-&gt;_original_class_name&quot; will be the original class.</p>
<p>When writing a Trait, interesting points to modify are &quot;BUILD&quot;, &quot;setup&quot; and &quot;ACCEPT_CONTEXT&quot;.</p>
<p>Traits that come with the distribution:</p>
<dl> 
<dt>Catalyst::TraitFor::Model::DBIC::Schema::Caching</dt> 
 
<dt>Catalyst::TraitFor::Model::DBIC::Schema::Replicated</dt> 
 
<dt>Catalyst::TraitFor::Model::DBIC::Schema::SchemaProxy</dt> 
 
<dt>Catalyst::TraitFor::Model::DBIC::Schema::PerRequestSchema</dt> 

</dl> <h3>compose_namespaces</h3>
<p>This model calls &quot;compose_namespace&quot; in DBIx::Class::Schema by default to install classes into the model namespaces. You can turn that off by setting this attribute to false. Default is true.</p> <h3>install_model_shortcuts</h3>
<p>If you don't want shortcut models so you can do e.g. &quot;$c-&gt;model('DB::Book')&quot; set this attribute to false, Default is true.</p> <h3>storage_type</h3>
<p>Allows the use of a different &quot;storage_type&quot; than what is set in your &quot;schema_class&quot; (which in turn defaults to &quot;::DBI&quot; if not set in current DBIx::Class). Completely optional, and probably unnecessary for most people until other storage backends become available for DBIx::Class.</p> <h2>ATTRIBUTES</h2>
<p>The keys you pass in the model configuration are available as attributes.</p>
<p>Other attributes available:</p> <h3>connect_info</h3>
<p>Your connect_info args normalized to hashref form (with dsn/user/password.) See &quot;connect_info&quot; in DBIx::Class::Storage::DBI for more info on the hashref form of &quot;connect_info&quot;.</p> <h3>model_name</h3>
<p>The model name Catalyst uses to resolve this model, the part after &quot;::Model::&quot; or &quot;::M::&quot; in your class name. E.g. if your class name is &quot;MyApp::Model::DB&quot; the &quot;model_name&quot; will be &quot;DB&quot;.</p> <h3>_default_cursor_class</h3>
<p>What to reset your &quot;cursor_class&quot; in DBIx::Class::Storage::DBI to if a custom one doesn't work out. Defaults to DBIx::Class::Storage::DBI::Cursor.</p> <h2>ATTRIBUTES FROM MooseX::Traits::Pluggable</h2> <h3>_original_class_name</h3>
<p>The class name of your model before any &quot;traits&quot; are applied. E.g. &quot;MyApp::Model::DB&quot;.</p> <h3>_traits</h3>
<p>Unresolved arrayref of traits passed in the config.</p> <h3>_resolved_traits</h3>
<p>Traits you used resolved to full class names.</p> <h2>CONFIGURING YOUR SCHEMA AND RESULTSETS</h2>
<p>See the documentation for Catalyst::TraitFor::Model::DBIC::Schema::SchemaProxy for instructions on how to pass config values from your Catalyst config to your DBIx::Class::Schema and/or DBIx::Class::ResultSet classes.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Instantiates the Model based on the above-documented -&gt;config parameters. The only required parameter is &quot;schema_class&quot;. &quot;connect_info&quot; is required in the case that &quot;schema_class&quot; does not already have connection information defined for it.</p> <h3>schema</h3>
<p>Accessor which returns the connected schema being used by the this model. There are direct shortcuts on the model class itself for schema-&gt;resultset, schema-&gt;source, and schema-&gt;class.</p> <h3>composed_schema</h3>
<p>Accessor which returns the composed schema, which has no connection info, which was used in constructing the &quot;schema&quot;. Useful for creating new connections based on the same schema/model. There are direct shortcuts from the model object for composed_schema-&gt;clone and composed_schema-&gt;connect</p>
<p>If &quot;compose_namespaces&quot; is not true, &quot;composed_schema&quot; is equivalent to &quot;$model-&gt;schema_class-&gt;clone&quot;.</p> <h3>clone</h3>
<p>Shortcut for -&gt;composed_schema-&gt;clone</p> <h3>connect</h3>
<p>Shortcut for -&gt;composed_schema-&gt;connect</p> <h3>source</h3>
<p>Shortcut for -&gt;schema-&gt;source</p> <h3>class</h3>
<p>Shortcut for -&gt;schema-&gt;class</p> <h3>resultset</h3>
<p>Shortcut for -&gt;schema-&gt;resultset</p> <h3>txn_do</h3>
<p>Shortcut for -&gt;schema-&gt;txn_do</p> <h3>txn_scope_guard</h3>
<p>Shortcut for -&gt;schema-&gt;txn_scope_guard</p> <h3>storage</h3>
<p>Provides an accessor for the connected schema's storage object.</p>
<p>See DBIx::Class::Storage and DBIx::Class::Storage::DBI.</p> <h3>setup</h3>
<p>Called at &quot;BUILD&quot; time before configuration, but after &quot;connect_info&quot; is set. To do something after configuuration use &quot;after BUILD =&gt;&quot;.</p>
<p>Receives a hashref of args passed to &quot;BUILD&quot;.</p> <h3>ACCEPT_CONTEXT</h3>
<p>Point of extension for doing things at &quot;$c-&gt;model&quot; time with context, returns the model instance, see &quot;ACCEPT_CONTEXT&quot; in Catalyst::Manual::Intro for more information.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>CMDS_NO_SOURCES</dt> 
<dd>Set this variable if you will be using schemas with no sources (Result classes) to disable the warning. The warning is there because having no Result classes is usually a mistake.</dd>
</dl> <h2>Setting up DBIC authentication</h2>
<p>You can set this up with Catalyst::Authentication::Store::DBIx::Class in MyApp.pm:</p>

<pre>  package MyApp;
  use Catalyst qw/... Authentication .../;
  ...
  __PACKAGE__-&gt;config('Plugin::Authentication' =&gt;
                {
                    default_realm =&gt; 'members',
                    members =&gt; {
                        credential =&gt; {
                            class =&gt; 'Password',
                            password_field =&gt; 'password',
                            password_type =&gt; 'hashed'
                            password_hash_type =&gt; 'SHA-256'
                        },
                        store =&gt; {
                            class =&gt; 'DBIx::Class',
                            user_model =&gt; 'DB::User',
                            role_relation =&gt; 'roles',
                            role_field =&gt; 'rolename',
                        }
                    }
                });
</pre> <h2>METHOD PROXYING</h2>
<p>The automatic proxying to the underlying DBIx::Class::Schema has been removed as of version 0.34, to enable this feature add &quot;SchemaProxy&quot; to &quot;traits&quot;.</p>
<p>See Catalyst::TraitFor::Model::DBIC::Schema::SchemaProxy.</p> <h2>SEE ALSO</h2>
<p>General Catalyst Stuff:</p>
<p>Catalyst::Manual, Catalyst::Test, Catalyst::Request, Catalyst::Response, Catalyst::Helper, Catalyst,</p>
<p>Stuff related to DBIC and this Model style:</p>
<p>DBIx::Class, DBIx::Class::Schema, DBIx::Class::Schema::Loader, Catalyst::Helper::Model::DBIC::Schema, CatalystX::Component::Traits, MooseX::Traits::Pluggable</p>
<p>Traits:</p>
<p>Catalyst::TraitFor::Model::DBIC::Schema::Caching, Catalyst::TraitFor::Model::DBIC::Schema::Replicated, Catalyst::TraitFor::Model::DBIC::Schema::SchemaProxy, Catalyst::TraitFor::Model::DBIC::Schema::PerRequestSchema, Catalyst::TraitFor::Model::DBIC::Schema::QueryLog</p> <h2>AUTHOR</h2>
<p>Brandon L Black &quot;blblack at gmail.com&quot;</p> <h2>CONTRIBUTORS</h2>
<p>caelum: Rafael Kitover &quot;rkitover at cpan.org&quot;</p>
<p>dandv: Dan Dascalescu &quot;dandv at cpan.org&quot;</p>
<p>bluefeet: Aran Deltac &quot;bluefeet@cpan.org&quot;</p>
<p>t0m: Tomas Doran &quot;bobtfish@bobtfish.net&quot;</p>
<p>osfameron: &quot;osfameron@cpan.org&quot;</p>
<p>ozum: Ozum Eldogan &quot;ozum@ozum.net&quot;</p>
<p>Pavel I. Shaydo &quot;zwon@trinitum.org&quot;</p>
<p>SineSwiper: Brendan Byrd &lt;byrd.b@insightcom.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006 - 2010 the Catalyst::Model::DBIC::Schema &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This program is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
