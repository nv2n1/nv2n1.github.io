---
title: "Catalyst::Helper::Model::DBIC::Schema(3)"
name: "catalyst-helper-model-dbic-schema"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-helper-model-dbic-schema/"
description: "Catalyst::Helper::Model::DBIC::Schema – Helper for DBIC Schema Models"
---

<p>Catalyst::Helper::Model::DBIC::Schema – Helper for DBIC Schema Models</p> <h2>SYNOPSIS</h2>
<pre><code>  script/create.pl model CatalystModelName DBIC::Schema MyApp::SchemaClass \
    [ create=dynamic | create=static ] [ traits=trait1,trait2... ] \
    [ Schema::Loader opts ] [ dsn user pass ] \
    [ other connect_info args ]</code></pre><h2>DESCRIPTION</h2>
<p>Helper for the DBIC Schema Models.</p> <h3>Arguments:</h3>
<p>&quot;CatalystModelName&quot; is the short name for the Catalyst Model class being generated (i.e. callable with &quot;$c-&gt;model('CatalystModelName')&quot;).</p>
<p>&quot;MyApp::SchemaClass&quot; is the fully qualified classname of your Schema, which might or might not yet exist. Note that you should have a good reason to create this under a new global namespace, otherwise use an existing top level namespace for your schema class.</p>
<p>&quot;create=dynamic&quot; instructs this Helper to generate the named Schema class for you, basing it on DBIx::Class::Schema::Loader (which means the table information will always be dynamically loaded at runtime from the database).</p>
<p>&quot;create=static&quot; instructs this Helper to generate the named Schema class for you, using DBIx::Class::Schema::Loader in &quot;one shot&quot; mode to create a standard, manually-defined DBIx::Class::Schema setup, based on what the Loader sees in your database at this moment. A Schema/Model pair generated this way will not require DBIx::Class::Schema::Loader at runtime, and will not automatically adapt itself to changes in your database structure. You can edit the generated classes by hand to refine them.</p>
<p>&quot;traits&quot; is the list of traits to apply to the model, see Catalyst::Model::DBIC::Schema for details.</p>
<p>&quot;Schema::Loader opts&quot; are documented in DBIx::Class::Schema::Loader::Base and some examples are given in &quot;TYPICAL EXAMPLES&quot; below.</p>
<p>&quot;connect_info&quot; arguments are the same as what &quot;connect&quot; in DBIx::Class::Schema expects, and are storage_type-specific. They are documented in &quot;connect_info&quot; in DBIx::Class::Storage::DBI. For DBI-based storage, these arguments are the dsn, username, password, and connect options, respectively. These are optional for existing Schemas, but required if you use either of the &quot;create=&quot; options.</p>
<p>username and password can be omitted for &quot;SQLite&quot; dsns.</p>
<p>Use of either of the &quot;create=&quot; options requires DBIx::Class::Schema::Loader.</p> <h2>TYPICAL EXAMPLES</h2>
<p>Use DBIx::Class::Schema::Loader to create a static DBIx::Class::Schema, and a Model which references it:</p>

<pre>  script/myapp_create.pl model CatalystModelName DBIC::Schema \
    MyApp::SchemaClass create=static dbi:mysql:foodb myuname mypass
</pre>
<p>Same, with extra connect_info args user and pass can be omitted for sqlite, since they are always empty</p>

<pre>  script/myapp_create.pl model CatalystModelName DBIC::Schema \
    MyApp::SchemaClass create=static dbi:SQLite:foo.db \
    AutoCommit=1 cursor_class=DBIx::Class::Cursor::Cached \
    on_connect_do='[&quot;select 1&quot;, &quot;select 2&quot;]' quote_names=1
</pre>
<p><b>ON WINDOWS COMMAND LINES QUOTING RULES ARE DIFFERENT</b></p>
<p>In &quot;cmd.exe&quot; the above example would be:</p>

<pre>  script/myapp_create.pl model CatalystModelName DBIC::Schema \
    MyApp::SchemaClass create=static dbi:SQLite:foo.db \
    AutoCommit=1 cursor_class=DBIx::Class::Cursor::Cached \
    on_connect_do=&quot;[\&quot;select 1\&quot;, \&quot;select 2\&quot;]&quot; quote_names=1
</pre>
<p>Same, but with extra Schema::Loader args (separate multiple values by commas):</p>

<pre>  script/myapp_create.pl model CatalystModelName DBIC::Schema \
    MyApp::SchemaClass create=static db_schema=foodb components=Foo,Bar \
    exclude='^(wibble|wobble)$' moniker_map='{ foo =&gt; &quot;FOO&quot; }' \
    dbi:Pg:dbname=foodb myuname mypass
</pre>
<p>Coderefs are also supported:</p>

<pre>  script/myapp_create.pl model CatalystModelName DBIC::Schema \
    MyApp::SchemaClass create=static \
    inflect_singular='sub { $_[0] =~ /\A(.+?)(_id)?\z/; $1 }' \
    moniker_map='sub { join(q{}, map ucfirst, split(/[\W_]+/, lc $_[0])); }' \
    dbi:mysql:foodb myuname mypass
</pre>
<p>See DBIx::Class::Schema::Loader::Base for a list of options</p>
<p>Create a dynamic DBIx::Class::Schema::Loader-based Schema, and a Model which references it (<b>DEPRECATED</b>):</p>

<pre>  script/myapp_create.pl model CatalystModelName DBIC::Schema \
    MyApp::SchemaClass create=dynamic dbi:mysql:foodb myuname mypass
</pre>
<p>Reference an existing Schema of any kind, and provide some connection information for -&gt;config:</p>

<pre>  script/myapp_create.pl model CatalystModelName DBIC::Schema \
    MyApp::SchemaClass dbi:mysql:foodb myuname mypass
</pre>
<p>Same, but don't supply connect information yet (you'll need to do this in your app config, or [not recommended] in the schema itself).</p>

<pre>  script/myapp_create.pl model ModelName DBIC::Schema My::SchemaClass
</pre> <h2>METHODS</h2> <h3>mk_compclass</h3>
<p>This is called by Catalyst::Helper with the commandline args to generate the files.</p> <h3>run</h3>
<p>Can be called on an instance to generate the files.</p> <h2>SEE ALSO</h2>
<p>General Catalyst Stuff:</p>
<p>Catalyst::Manual, Catalyst::Test, Catalyst::Request, Catalyst::Response, Catalyst::Helper, Catalyst,</p>
<p>Stuff related to DBIC and this Model style:</p>
<p>DBIx::Class, DBIx::Class::Schema, DBIx::Class::Schema::Loader, Catalyst::Model::DBIC::Schema</p> <h2>AUTHOR</h2>
<p>See &quot;AUTHOR&quot; in Catalyst::Model::DBIC::Schema and &quot;CONTRIBUTORS&quot; in Catalyst::Model::DBIC::Schema.</p> <h2>COPYRIGHT</h2>
<p>See &quot;COPYRIGHT&quot; in Catalyst::Model::DBIC::Schema.</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
