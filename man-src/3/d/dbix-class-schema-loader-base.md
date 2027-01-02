---
title: "DBIx::Class::Schema::Loader::Base(3)"
name: "dbix-class-schema-loader-base"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-loader-base/"
description: "DBIx::Class::Schema::Loader::Base – Base DBIx::Class::Schema::Loader Implementation."
---

<p>DBIx::Class::Schema::Loader::Base – Base DBIx::Class::Schema::Loader Implementation.</p> <h2>SYNOPSIS</h2>
<pre><code>See DBIx::Class::Schema::Loader.</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class for the storage-specific &quot;DBIx::Class::Schema::*&quot; classes, and implements the common functionality between them.</p> <h2>CONSTRUCTOR OPTIONS</h2>
<p>These constructor options are the base options for &quot;loader_options&quot; in DBIx::Class::Schema::Loader. Available constructor options are:</p> <h3>skip_relationships</h3>
<p>Skip setting up relationships. The default is to attempt the loading of relationships.</p> <h3>skip_load_external</h3>
<p>Skip loading of other classes in @INC. The default is to merge all other classes with the same name found in @INC into the schema file we are creating.</p> <h3>naming</h3>
<p>Static schemas (ones dumped to disk) will, by default, use the new-style relationship names and singularized Results, unless you're overwriting an existing dump made by an older version of DBIx::Class::Schema::Loader, in which case the backward compatible RelBuilder will be activated, and the appropriate monikerization used.</p>
<p>Specifying</p>

<pre>    naming =&gt; 'current'
</pre>
<p>will disable the backward-compatible RelBuilder and use the new-style relationship names along with singularized Results, even when overwriting a dump made with an earlier version.</p>
<p>The option also takes a hashref:</p>

<pre>    naming =&gt; {
        relationships    =&gt; 'v8',
        monikers         =&gt; 'v8',
        column_accessors =&gt; 'v8',
        force_ascii      =&gt; 1,
    }
</pre>
<p>or</p>

<pre>    naming =&gt; { ALL =&gt; 'v8', force_ascii =&gt; 1 }
</pre>
<p>The keys are:</p>
<dl> 
<dt>ALL</dt> 
<dd>Set &quot;relationships&quot;, &quot;monikers&quot; and &quot;column_accessors&quot; to the specified value.</dd> 
<dt>relationships</dt> 
<dd>How to name relationship accessors.</dd> 
<dt>monikers</dt> 
<dd>How to name Result classes.</dd> 
<dt>column_accessors</dt> 
<dd>How to name column accessors in Result classes.</dd> 
<dt>force_ascii</dt> 
<dd>For &quot;v8&quot; mode and later, uses String::ToIdentifier::EN instead of String::ToIdentifier::EN::Unicode to force monikers and other identifiers to ASCII.</dd>
</dl>
<p>The values can be:</p>
<dl> 
<dt>current</dt> 
<dd>Latest style, whatever that happens to be.</dd> 
<dt>v4</dt> 
<dd>Unsingularlized monikers, &quot;has_many&quot; only relationships with no _id stripping.</dd> 
<dt>v5</dt> 
<dd>Monikers singularized as whole words, &quot;might_have&quot; relationships for FKs on &quot;UNIQUE&quot; constraints, &quot;_id&quot; stripping for belongs_to relationships. <p>Some of the &quot;_id&quot; stripping edge cases in 0.05003 have been reverted for the v5 RelBuilder.</p> </dd> 
<dt>v6</dt> 
<dd>All monikers and relationships are inflected using Lingua::EN::Inflect::Phrase, and there is more aggressive &quot;_id&quot; stripping from relationship names. <p>In general, there is very little difference between v5 and v6 schemas.</p> </dd> 
<dt>v7</dt> 
<dd>This mode is identical to &quot;v6&quot; mode, except that monikerization of CamelCase table names is also done better (but best in v8.) <p>CamelCase column names in case-preserving mode will also be handled better for relationship name inflection (but best in v8.) See &quot;preserve_case&quot;.</p> <p>In this mode, CamelCase &quot;column_accessors&quot; are normalized based on case transition instead of just being lowercased, so &quot;FooId&quot; becomes &quot;foo_id&quot;.</p> </dd> 
<dt>v8</dt> 
<dd>(EXPERIMENTAL) <p>The default mode is &quot;v7&quot;, to get &quot;v8&quot; mode, you have to specify it in &quot;naming&quot; explicitly until 0.08 comes out.</p> <p>&quot;monikers&quot; and &quot;column_accessors&quot; are created using String::ToIdentifier::EN::Unicode or String::ToIdentifier::EN if &quot;force_ascii&quot; is set; this is only significant for names with non-&quot;\w&quot; characters such as &quot;.&quot;.</p> <p>CamelCase identifiers with words in all caps, e.g. &quot;VLANValidID&quot; are supported correctly in this mode.</p> <p>For relationships, belongs_to accessors are made from column names by stripping postfixes other than &quot;_id&quot; as well, for example just &quot;Id&quot;, &quot;_?ref&quot;, &quot;_?cd&quot;, &quot;_?code&quot; and &quot;_?num&quot;, case insensitively.</p> </dd> 
<dt>preserve</dt> 
<dd>For &quot;monikers&quot;, this option does not inflect the table names but makes monikers based on the actual name. For &quot;column_accessors&quot; this option does not normalize CamelCase column names to lowercase column accessors, but makes accessors that are the same names as the columns (with any non-\w chars replaced with underscores.)</dd> 
<dt>singular</dt> 
<dd>For &quot;monikers&quot;, singularizes the names using the most current inflector. This is the same as setting the option to &quot;current&quot;.</dd> 
<dt>plural</dt> 
<dd>For &quot;monikers&quot;, pluralizes the names, using the most current inflector.</dd>
</dl>
<p>Dynamic schemas will always default to the 0.04XXX relationship names and won't singularize Results for backward compatibility, to activate the new RelBuilder and singularization put this in your &quot;Schema.pm&quot; file:</p>

<pre>    __PACKAGE__-&gt;naming('current');
</pre>
<p>Or if you prefer to use 0.07XXX features but insure that nothing breaks in the next major version upgrade:</p>

<pre>    __PACKAGE__-&gt;naming('v7');
</pre> <h3>quiet</h3>
<p>If true, will not print the usual &quot;Dumping manual schema ... Schema dump completed.&quot; messages. Does not affect warnings (except for warnings related to &quot;really_erase_my_files&quot;.)</p> <h3>dry_run</h3>
<p>If true, don't actually write out the generated files. This can only be used with static schema generation.</p> <h3>generate_pod</h3>
<p>By default POD will be generated for columns and relationships, using database metadata for the text if available and supported.</p>
<p>Comment metadata can be stored in two ways.</p>
<p>The first is that you can create two tables named &quot;table_comments&quot; and &quot;column_comments&quot; respectively. These tables must exist in the same database and schema as the tables they describe. They both need to have columns named &quot;table_name&quot; and &quot;comment_text&quot;. The second one needs to have a column named &quot;column_name&quot;. Then data stored in these tables will be used as a source of metadata about tables and comments.</p>
<p>(If you wish you can change the name of these tables with the parameters &quot;table_comments_table&quot; and &quot;column_comments_table&quot;.)</p>
<p>As a fallback you can use built-in commenting mechanisms. Currently this is only supported for PostgreSQL, Oracle and MySQL. To create comments in PostgreSQL you add statements of the form COMMENT ON TABLE some_table IS '...', the same syntax is used in Oracle. To create comments in MySQL you add &quot;COMMENT '...'&quot; to the end of the column or table definition. Note that MySQL restricts the length of comments, and also does not handle complex Unicode characters properly.</p>
<p>Set this to 0 to turn off all POD generation.</p> <h3>pod_comment_mode</h3>
<p>Controls where table comments appear in the generated POD. Smaller table comments are appended to the &quot;NAME&quot; section of the documentation, and larger ones are inserted into &quot;DESCRIPTION&quot; instead. You can force a &quot;DESCRIPTION&quot; section to be generated with the comment always, only use &quot;NAME&quot;, or choose the length threshold at which the comment is forced into the description.</p>
<dl> 
<dt>name</dt> 
<dd>Use &quot;NAME&quot; section only.</dd> 
<dt>description</dt> 
<dd>Force &quot;DESCRIPTION&quot; always.</dd> 
<dt>auto</dt> 
<dd>Use &quot;DESCRIPTION&quot; if length &gt; &quot;pod_comment_spillover_length&quot;, this is the default.</dd>
</dl> <h3>pod_comment_spillover_length</h3>
<p>When pod_comment_mode is set to &quot;auto&quot;, this is the length of the comment at which it will be forced into a separate description section.</p>
<p>The default is 60</p> <h3>table_comments_table</h3>
<p>The table to look for comments about tables in. By default &quot;table_comments&quot;. See &quot;generate_pod&quot; for details.</p>
<p>This must not be a fully qualified name, the table will be looked for in the same database and schema as the table whose comment is being retrieved.</p> <h3>column_comments_table</h3>
<p>The table to look for comments about columns in. By default &quot;column_comments&quot;. See &quot;generate_pod&quot; for details.</p>
<p>This must not be a fully qualified name, the table will be looked for in the same database and schema as the table/column whose comment is being retrieved.</p> <h3>relationship_attrs</h3>
<p>Hashref of attributes to pass to each generated relationship, listed by type. Also supports relationship type 'all', containing options to pass to all generated relationships. Attributes set for more specific relationship types override those set in 'all', and any attributes specified by this option override the introspected attributes of the foreign key if any.</p>
<p>For example:</p>

<pre>    relationship_attrs =&gt; {
        has_many   =&gt; { cascade_delete =&gt; 1, cascade_copy =&gt; 1 },
        might_have =&gt; { cascade_delete =&gt; 1, cascade_copy =&gt; 1 },
    },
</pre>
<p>use this to turn DBIx::Class cascades to on on your has_many and might_have relationships, they default to off.</p>
<p>Can also be a coderef, for more precise control, in which case the coderef gets this hash of parameters (as a list):</p>

<pre>    rel_name        # the name of the relationship
    rel_type        # the type of the relationship: 'belongs_to', 'has_many' or 'might_have'
    local_source    # the DBIx::Class::ResultSource object for the source the rel is *from*
    remote_source   # the DBIx::Class::ResultSource object for the source the rel is *to*
    local_table     # the DBIx::Class::Schema::Loader::Table object for the table of the source the rel is from
    local_cols      # an arrayref of column names of columns used in the rel in the source it is from
    remote_table    # the DBIx::Class::Schema::Loader::Table object for the table of the source the rel is to
    remote_cols     # an arrayref of column names of columns used in the rel in the source it is to
    attrs           # the attributes that would be set
</pre>
<p>it should return the new hashref of attributes, or nothing for no changes.</p>
<p>For example:</p>

<pre>    relationship_attrs =&gt; sub {
        my %p = @_;
        say &quot;the relationship name is: $p{rel_name}&quot;;
        say &quot;the relationship is a: $p{rel_type}&quot;;
        say &quot;the local class is: &quot;,  $p{local_source}-&gt;result_class;
        say &quot;the remote class is: &quot;, $p{remote_source}-&gt;result_class;
        say &quot;the local table is: &quot;, $p{local_table}-&gt;sql_name;
        say &quot;the rel columns in the local table are: &quot;, (join &quot;, &quot;, @{$p{local_cols}});
        say &quot;the remote table is: &quot;, $p{remote_table}-&gt;sql_name;
        say &quot;the rel columns in the remote table are: &quot;, (join &quot;, &quot;, @{$p{remote_cols}});
        if ($p{local_table} eq 'dogs' &amp;&amp; @{$p{local_cols}} == 1 &amp;&amp; $p{local_cols}[0] eq 'name') {
            $p{attrs}{could_be_snoopy} = 1;
            return $p{attrs};
        }
    },
</pre>
<p>These are the default attributes:</p>

<pre>    has_many =&gt; {
        cascade_delete =&gt; 0,
        cascade_copy   =&gt; 0,
    },
    might_have =&gt; {
        cascade_delete =&gt; 0,
        cascade_copy   =&gt; 0,
    },
    belongs_to =&gt; {
        on_delete =&gt; 'CASCADE',
        on_update =&gt; 'CASCADE',
        is_deferrable =&gt; 1,
    },
</pre>
<p>For belongs_to relationships, these defaults are overridden by the attributes introspected from the foreign key in the database, if this information is available (and the driver is capable of retrieving it.)</p>
<p>This information overrides the defaults mentioned above, and is then itself overridden by the user's &quot;relationship_attrs&quot; for &quot;belongs_to&quot; if any are specified.</p>
<p>In general, for most databases, for a plain foreign key with no rules, the values for a belongs_to relationship will be:</p>

<pre>    on_delete     =&gt; 'NO ACTION',
    on_update     =&gt; 'NO ACTION',
    is_deferrable =&gt; 0,
</pre>
<p>In the cases where an attribute is not supported by the DB, a value matching the actual behavior is used, for example Oracle does not support &quot;ON UPDATE&quot; rules, so &quot;on_update&quot; is set to &quot;NO ACTION&quot;. This is done so that the behavior of the schema is preserved when cross deploying to a different RDBMS such as SQLite for testing.</p>
<p>In the cases where the DB does not support &quot;DEFERRABLE&quot; foreign keys, the value is set to 1 if DBIx::Class has a working &quot;$storage-&gt;with_deferred_fk_checks&quot;. This is done so that the same DBIx::Class code can be used, and cross deployed from and to such databases.</p> <h3>debug</h3>
<p>If set to true, each constructive DBIx::Class statement the loader decides to execute will be &quot;warn&quot;-ed before execution.</p> <h3>db_schema</h3>
<p>Set the name of the schema to load (schema in the sense that your database vendor means it).</p>
<p>Can be set to an arrayref of schema names for multiple schemas, or the special value &quot;%&quot; for all schemas.</p>
<p>For MSSQL, Sybase ASE, and Informix can be set to a hashref of databases as keys and arrays of owners as values, set to the value:</p>

<pre>    { '%' =&gt; '%' }
</pre>
<p>for all owners in all databases.</p>
<p>Name clashes resulting from the same table name in different databases/schemas will be resolved automatically by prefixing the moniker with the database and/or schema.</p>
<p>To prefix/suffix all monikers with the database and/or schema, see &quot;moniker_parts&quot;.</p> <h3>moniker_parts</h3>
<p>The database table names are represented by the DBIx::Class::Schema::Loader::Table class in the loader, the DBIx::Class::Schema::Loader::Table::Sybase class for Sybase ASE and DBIx::Class::Schema::Loader::Table::Informix for Informix.</p>
<p>Monikers are created normally based on just the name property, corresponding to the table name, but can consist of other parts of the fully qualified name of the table.</p>
<p>The &quot;moniker_parts&quot; option is an arrayref of methods on the table class corresponding to parts of the fully qualified table name, defaulting to &quot;['name']&quot;, in the order those parts are used to create the moniker name. The parts are joined together using &quot;moniker_part_separator&quot;.</p>
<p>The 'name' entry <b>must</b> be present.</p>
<p>Below is a table of supported databases and possible &quot;moniker_parts&quot;.</p>
<ul> <li>DB2, Firebird, mysql, Oracle, Pg, SQLAnywhere, SQLite, MS Access <p>&quot;schema&quot;, &quot;name&quot;</p> </li> <li>Informix, MSSQL, Sybase ASE <p>&quot;database&quot;, &quot;schema&quot;, &quot;name&quot;</p> </li>
</ul> <h3>moniker_part_separator</h3>
<p>String used to join &quot;moniker_parts&quot; when creating the moniker. Defaults to the empty string. Use &quot;::&quot; to get a separate namespace per database and/or schema.</p> <h3>constraint</h3>
<p>Only load matching tables.</p>
<p>These can be specified either as a regex (preferably on the &quot;qr//&quot; form), or as an arrayref of arrayrefs. Regexes are matched against the (unqualified) table name, while arrayrefs are matched according to &quot;moniker_parts&quot;.</p>
<p>For example:</p>

<pre>    db_schema =&gt; [qw(some_schema other_schema)],
    moniker_parts =&gt; [qw(schema name)],
    constraint =&gt; [
        [ qr/\Asome_schema\z/ =&gt; qr/\A(?:foo|bar)\z/ ],
        [ qr/\Aother_schema\z/ =&gt; qr/\Abaz\z/ ],
    ],
</pre>
<p>In this case only the tables &quot;foo&quot; and &quot;bar&quot; in &quot;some_schema&quot; and &quot;baz&quot; in &quot;other_schema&quot; will be dumped.</p> <h3>exclude</h3>
<p>Exclude matching tables.</p>
<p>The tables to exclude are specified in the same way as for the &quot;constraint&quot; option.</p> <h3>moniker_map</h3>
<p>Overrides the default table name to moniker translation. Either</p>
<ul> <li>a nested hashref, which will be traversed according to &quot;moniker_parts&quot; <p>For example:</p>  <pre>    moniker_parts =&gt; [qw(schema name)],
    moniker_map =&gt; {
        foo =&gt; {
            bar  =&gt; &quot;FooishBar&quot;,
        },
    },
    </pre> <p>In which case the table &quot;bar&quot; in the &quot;foo&quot; schema would get the moniker &quot;FooishBar&quot;.</p> </li> <li>a hashref of unqualified table name keys and moniker values</li> <li>a coderef that returns the moniker, which is called with the following arguments:</li>
</ul> <ul> <li>the DBIx::Class::Schema::Loader::Table object for the table</li> <li>the default moniker that DBIC would ordinarily give this table</li> <li>a coderef that can be called with either of the hashref forms to get the moniker mapped accordingly. This is useful if you need to handle some monikers specially, but want to use the hashref form for the rest.</li>
</ul> 
<p>If the hash entry does not exist, or the function returns a false value, the code falls back to default behavior for that table name.</p>
<p>The default behavior is to split on case transition and non-alphanumeric boundaries, singularize the resulting phrase, then join the titlecased words together. Examples:</p>

<pre>    Table Name       | Moniker Name
    ---------------------------------
    luser            | Luser
    luser_group      | LuserGroup
    luser-opts       | LuserOpt
    stations_visited | StationVisited
    routeChange      | RouteChange
</pre> <h3>moniker_part_map</h3>
<p>Map for overriding the monikerization of individual &quot;moniker_parts&quot;. The keys are the moniker part to override, the value is either a hashref or coderef for mapping the corresponding part of the moniker. If a coderef is used, it gets called with the moniker part and the hash key the code ref was found under.</p>
<p>For example:</p>

<pre>    moniker_part_map =&gt; {
        schema =&gt; sub { ... },
    },
</pre>
<p>Given the table &quot;foo.bar&quot;, the code ref would be called with the arguments &quot;foo&quot; and &quot;schema&quot;, plus a coderef similar to the one described in &quot;moniker_map&quot;.</p>
<p>&quot;moniker_map&quot; takes precedence over this.</p> <h3>col_accessor_map</h3>
<p>Same as moniker_map, but for column accessor names. The nested hashref form is traversed according to &quot;moniker_parts&quot;, with an extra level at the bottom for the column name. If a coderef is passed, the code is called with the following arguments:</p>
<ul> <li>the DBIx::Class::Schema::Loader::Column object for the column</li> <li>the default accessor name that DBICSL would ordinarily give this column</li> <li>a hashref of this form:  <pre>    {
        table_class     =&gt; name of the DBIC class we are building,
        table_moniker   =&gt; calculated moniker for this table (after moniker_map if present),
        table           =&gt; the DBIx::Class::Schema::Loader::Table object for the table,
        full_table_name =&gt; schema-qualified name of the database table (RDBMS specific),
        schema_class    =&gt; name of the schema class we are building,
        column_info     =&gt; hashref of column info (data_type, is_nullable, etc),
    }
    </pre> </li> <li>a coderef that can be called with a hashref map</li>
</ul> <h3>rel_name_map</h3>
<p>Similar in idea to moniker_map, but different in the details. It can be a hashref or a code ref.</p>
<p>If it is a hashref, keys can be either the default relationship name, or the moniker. The keys that are the default relationship name should map to the name you want to change the relationship to. Keys that are monikers should map to hashes mapping relationship names to their translation. You can do both at once, and the more specific moniker version will be picked up first. So, for instance, you could have</p>

<pre>    {
        bar =&gt; &quot;baz&quot;,
        Foo =&gt; {
            bar =&gt; &quot;blat&quot;,
        },
    }
</pre>
<p>and relationships that would have been named &quot;bar&quot; will now be named &quot;baz&quot; except that in the table whose moniker is &quot;Foo&quot; it will be named &quot;blat&quot;.</p>
<p>If it is a coderef, it will be passed a hashref of this form:</p>

<pre>    {
        name           =&gt; default relationship name,
        type           =&gt; the relationship type eg: C&lt;has_many&gt;,
        local_class    =&gt; name of the DBIC class we are building,
        local_moniker  =&gt; moniker of the DBIC class we are building,
        local_columns  =&gt; columns in this table in the relationship,
        remote_class   =&gt; name of the DBIC class we are related to,
        remote_moniker =&gt; moniker of the DBIC class we are related to,
        remote_columns =&gt; columns in the other table in the relationship,
        # for type =&gt; &quot;many_to_many&quot; only:
        link_class     =&gt; name of the DBIC class for the link table,
        link_moniker   =&gt; moniker of the DBIC class for the link table,
        link_rel_name  =&gt; name of the relationship to the link table,
    }
</pre>
<p>In addition it is passed a coderef that can be called with a hashref map.</p>
<p>DBICSL will try to use the value returned as the relationship name.</p> <h3>inflect_plural</h3>
<p>Just like &quot;moniker_map&quot; above (can be hash/code-ref, falls back to default if hash key does not exist or coderef returns false), but acts as a map for pluralizing relationship names. The default behavior is to utilize &quot;to_PL&quot; in Lingua::EN::Inflect::Phrase.</p> <h3>inflect_singular</h3>
<p>As &quot;inflect_plural&quot; above, but for singularizing relationship names. Default behavior is to utilize &quot;to_S&quot; in Lingua::EN::Inflect::Phrase.</p> <h3>schema_base_class</h3>
<p>Base class for your schema classes. Defaults to 'DBIx::Class::Schema'.</p> <h3>schema_components</h3>
<p>List of components to load into the Schema class.</p> <h3>result_base_class</h3>
<p>Base class for your table classes (aka result classes). Defaults to 'DBIx::Class::Core'.</p> <h3>additional_base_classes</h3>
<p>List of additional base classes all of your table classes will use.</p> <h3>left_base_classes</h3>
<p>List of additional base classes all of your table classes will use that need to be leftmost.</p> <h3>additional_classes</h3>
<p>List of additional classes which all of your table classes will use.</p> <h3>components</h3>
<p>List of additional components to be loaded into all of your Result classes. A good example would be InflateColumn::DateTime</p> <h3>result_components_map</h3>
<p>A hashref of moniker keys and component values. Unlike &quot;components&quot;, which loads the given components into every Result class, this option allows you to load certain components for specified Result classes. For example:</p>

<pre>    result_components_map =&gt; {
        StationVisited =&gt; '+YourApp::Schema::Component::StationVisited',
        RouteChange    =&gt; [
                              '+YourApp::Schema::Component::RouteChange',
                              'InflateColumn::DateTime',
                          ],
    }
</pre>
<p>You may use this in conjunction with &quot;components&quot;.</p> <h3>result_roles</h3>
<p>List of Moose roles to be applied to all of your Result classes.</p> <h3>result_roles_map</h3>
<p>A hashref of moniker keys and role values. Unlike &quot;result_roles&quot;, which applies the given roles to every Result class, this option allows you to apply certain roles for specified Result classes. For example:</p>

<pre>    result_roles_map =&gt; {
        StationVisited =&gt; [
                              'YourApp::Role::Building',
                              'YourApp::Role::Destination',
                          ],
        RouteChange    =&gt; 'YourApp::Role::TripEvent',
    }
</pre>
<p>You may use this in conjunction with &quot;result_roles&quot;.</p> <h3>use_namespaces</h3>
<p>This is now the default, to go back to &quot;load_classes&quot; in DBIx::Class::Schema pass a 0.</p>
<p>Generate result class names suitable for &quot;load_namespaces&quot; in DBIx::Class::Schema and call that instead of &quot;load_classes&quot; in DBIx::Class::Schema. When using this option you can also specify any of the options for &quot;load_namespaces&quot; (i.e. &quot;result_namespace&quot;, &quot;resultset_namespace&quot;, &quot;default_resultset_class&quot;), and they will be added to the call (and the generated result class names adjusted appropriately).</p> <h3>dump_directory</h3>
<p>The value of this option is a perl libdir pathname. Within that directory this module will create a baseline manual DBIx::Class::Schema module set, based on what it creates at runtime.</p>
<p>The created schema class will have the same classname as the one on which you are setting this option (and the ResultSource classes will be based on this name as well).</p>
<p>Normally you wouldn't hard-code this setting in your schema class, as it is meant for one-time manual usage.</p>
<p>See &quot;dump_to_dir&quot; in DBIx::Class::Schema::Loader for examples of the recommended way to access this functionality.</p> <h3>dump_overwrite</h3>
<p>Deprecated. See &quot;really_erase_my_files&quot; below, which does *not* mean the same thing as the old &quot;dump_overwrite&quot; setting from previous releases.</p> <h3>really_erase_my_files</h3>
<p>Default false. If true, Loader will unconditionally delete any existing files before creating the new ones from scratch when dumping a schema to disk.</p>
<p>The default behavior is instead to only replace the top portion of the file, up to and including the final stanza which contains &quot;# DO NOT MODIFY THE FIRST PART OF THIS FILE&quot; leaving any customizations you placed after that as they were.</p>
<p>When &quot;really_erase_my_files&quot; is not set, if the output file already exists, but the aforementioned final stanza is not found, or the checksum contained there does not match the generated contents, Loader will croak and not touch the file.</p>
<p>You should really be using version control on your schema classes (and all of the rest of your code for that matter). Don't blame me if a bug in this code wipes something out when it shouldn't have, you've been warned.</p> <h3>overwrite_modifications</h3>
<p>Default false. If false, when updating existing files, Loader will refuse to modify any Loader-generated code that has been modified since its last run (as determined by the checksum Loader put in its comment lines).</p>
<p>If true, Loader will discard any manual modifications that have been made to Loader-generated code.</p>
<p>Again, you should be using version control on your schema classes. Be careful with this option.</p> <h3>omit_version</h3>
<p>Omit the package version from the signature comment.</p> <h3>omit_timestamp</h3>
<p>Omit the creation timestamp from the signature comment.</p> <h3>custom_column_info</h3>
<p>Hook for adding extra attributes to the column_info for a column.</p>
<p>Must be a coderef that returns a hashref with the extra attributes.</p>
<p>Receives the DBIx::Class::Schema::Loader::Table object, column name and column_info.</p>
<p>For example:</p>

<pre>    custom_column_info =&gt; sub {
        my ($table, $column_name, $column_info) = @_;
        if ($column_name eq 'dog' &amp;&amp; $column_info-&gt;{default_value} eq 'snoopy') {
            return { is_snoopy =&gt; 1 };
        }
    },
</pre>
<p>This attribute can also be used to set &quot;inflate_datetime&quot; on a non-datetime column so it also receives the &quot;datetime_timezone&quot; and/or &quot;datetime_locale&quot;.</p> <h3>datetime_timezone</h3>
<p>Sets the timezone attribute for DBIx::Class::InflateColumn::DateTime for all columns with the DATE/DATETIME/TIMESTAMP data_types.</p> <h3>datetime_locale</h3>
<p>Sets the locale attribute for DBIx::Class::InflateColumn::DateTime for all columns with the DATE/DATETIME/TIMESTAMP data_types.</p> <h3>datetime_undef_if_invalid</h3>
<p>Pass a 0 for this option when using MySQL if you <b>DON'T</b> want &quot;datetime_undef_if_invalid =&gt; 1&quot; in your column info for DATE, DATETIME and TIMESTAMP columns.</p>
<p>The default is recommended to deal with data such as &quot;00/00/00&quot; which sometimes ends up in such columns in MySQL.</p> <h3>config_file</h3>
<p>File in Perl format, which should return a HASH reference, from which to read loader options.</p> <h3>preserve_case</h3>
<p>Normally database names are lowercased and split by underscore, use this option if you have CamelCase database names.</p>
<p>Drivers for case sensitive databases like Sybase ASE or MSSQL with a case-sensitive collation will turn this option on unconditionally.</p>
<p><b>NOTE:</b> &quot;naming&quot; = &quot;v8&quot; is highly recommended with this option as the semantics of this mode are much improved for CamelCase database names.</p>
<p>&quot;naming&quot; = &quot;v7&quot; or greater is required with this option.</p> <h3>qualify_objects</h3>
<p>Set to true to prepend the &quot;db_schema&quot; to table names for &quot;__PACKAGE__-&gt;table&quot; calls, and to some other things like Oracle sequences.</p>
<p>This attribute is automatically set to true for multi db_schema configurations, unless explicitly set to false by the user.</p> <h3>use_moose</h3>
<p>Creates Schema and Result classes that use Moose, MooseX::NonMoose and MooseX::MarkAsMethods (or namespace::autoclean, see below). The default content after the md5 sum also makes the classes immutable.</p>
<p>It is safe to upgrade your existing Schema to this option.</p> <h3>only_autoclean</h3>
<p>By default, we use MooseX::MarkAsMethods to remove imported functions from your generated classes. It uses namespace::autoclean to do this, after telling your object's metaclass that any operator overloads in your class are methods, which will cause namespace::autoclean to spare them from removal.</p>
<p>This prevents the &quot;Hey, where'd my overloads go?!&quot; effect.</p>
<p>If you don't care about operator overloads (or if you know your Moose is at at least version 2.1400, where MooseX::MarkAsMethods is no longer necessary), enabling this option falls back to just using namespace::autoclean itself.</p>
<p>If none of the above made any sense, or you don't have some pressing need to only use namespace::autoclean, leaving this set to the default is just fine.</p> <h3>col_collision_map</h3>
<p>This option controls how accessors for column names which collide with perl methods are named. See &quot;COLUMN ACCESSOR COLLISIONS&quot; for more information.</p>
<p>This option takes either a single sprintf format or a hashref of strings which are compiled to regular expressions that map to sprintf formats.</p>
<p>Examples:</p>

<pre>    col_collision_map =&gt; 'column_%s'
    col_collision_map =&gt; { '(.*)' =&gt; 'column_%s' }
    col_collision_map =&gt; { '(foo).*(bar)' =&gt; 'column_%s_%s' }
</pre> <h3>rel_collision_map</h3>
<p>Works just like &quot;col_collision_map&quot;, but for relationship names/accessors rather than column names/accessors.</p>
<p>The default is to just append &quot;_rel&quot; to the relationship name, see &quot;RELATIONSHIP NAME COLLISIONS&quot;.</p> <h3>uniq_to_primary</h3>
<p>Automatically promotes the largest unique constraints with non-nullable columns on tables to primary keys, assuming there is only one largest unique constraint.</p> <h3>allow_extra_m2m_cols</h3>
<p>Generate &quot;many_to_many&quot; relationship bridges even if the link table has extra columns other than the foreign keys. The primary key must still equal the union of the foreign keys.</p> <h3>filter_generated_code</h3>
<p>An optional hook that lets you filter the generated text for various classes through a function that change it in any way that you want. The function will receive the type of file, &quot;schema&quot; or &quot;result&quot;, class and code; and returns the new code to use instead. For instance you could add custom comments, or do anything else that you want.</p>
<p>The option can also be set to a string, which is then used as a filter program, e.g. &quot;perltidy&quot;.</p>
<p>If this exists but fails to return text matching &quot;/\bpackage\b/&quot;, no file will be generated.</p>

<pre>    filter_generated_code =&gt; sub {
        my ($type, $class, $text) = @_;
        ...
        return $new_code;
    }
</pre>
<p>You can also use this option to set perltidy markers in your generated classes. This will leave the generated code in the default format, but will allow you to tidy your classes at any point in future, without worrying about changing the portions of the file which are checksummed, since &quot;perltidy&quot; will just ignore all text between the markers.</p>

<pre>    filter_generated_code =&gt; sub {
        return &quot;#&lt;&lt;&lt;\n$_[2]\n#&gt;&gt;&gt;&quot;;
    }
</pre> <h2>METHODS</h2>
<p>None of these methods are intended for direct invocation by regular users of DBIx::Class::Schema::Loader. Some are proxied via DBIx::Class::Schema::Loader.</p> <h3>new</h3>
<p>Constructor for DBIx::Class::Schema::Loader::Base, used internally by DBIx::Class::Schema::Loader.</p> <h3>load</h3>
<p>Does the actual schema-construction work.</p> <h3>rescan</h3>
<p>Arguments: schema</p>
<p>Rescan the database for changes. Returns a list of the newly added table monikers.</p>
<p>The schema argument should be the schema class or object to be affected. It should probably be derived from the original schema_class used during &quot;load&quot;.</p> <h3>get_dump_filename</h3>
<p>Arguments: class</p>
<p>Returns the full path to the file for a class that the class has been or will be dumped to. This is a file in a temp dir for a dynamic schema.</p> <h3>tables</h3>
<p>Returns a sorted list of loaded tables, using the original database table names.</p> <h3>monikers</h3>
<p>Returns a hashref of loaded table to moniker mappings. There will be two entries for each table, the original name and the &quot;normalized&quot; name, in the case that the two are different (such as databases that like uppercase table names, or preserve your original mixed-case definitions, or what-have-you).</p> <h3>classes</h3>
<p>Returns a hashref of table to class mappings. In some cases it will contain multiple entries per table for the original and normalized table names, as above in &quot;monikers&quot;.</p> <h3>generated_classes</h3>
<p>Returns an arrayref of classes that were actually generated (i.e. not skipped because there were no changes).</p> <h2>NON-ENGLISH DATABASES</h2>
<p>If you use the loader on a database with table and column names in a language other than English, you will want to turn off the English language specific heuristics.</p>
<p>To do so, use something like this in your loader options:</p>

<pre>    naming           =&gt; { monikers =&gt; 'v4' },
    inflect_singular =&gt; sub { &quot;$_[0]_rel&quot; },
    inflect_plural   =&gt; sub { &quot;$_[0]_rel&quot; },
</pre> <h2>COLUMN ACCESSOR COLLISIONS</h2>
<p>Occasionally you may have a column name that collides with a perl method, such as &quot;can&quot;. In such cases, the default action is to set the &quot;accessor&quot; of the column spec to &quot;undef&quot;.</p>
<p>You can then name the accessor yourself by placing code such as the following below the md5:</p>

<pre>    __PACKAGE__-&gt;add_column('+can' =&gt; { accessor =&gt; 'my_can' });
</pre>
<p>Another option is to use the &quot;col_collision_map&quot; option.</p> <h2>RELATIONSHIP NAME COLLISIONS</h2>
<p>In very rare cases, you may get a collision between a generated relationship name and a method in your Result class, for example if you have a foreign key called &quot;belongs_to&quot;.</p>
<p>This is a problem because relationship names are also relationship accessor methods in DBIx::Class.</p>
<p>The default behavior is to append &quot;_rel&quot; to the relationship name and print out a warning that refers to this text.</p>
<p>You can also control the renaming with the &quot;rel_collision_map&quot; option.</p> <h2>SEE ALSO</h2>
<p>DBIx::Class::Schema::Loader, dbicdump</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in DBIx::Class::Schema::Loader.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
