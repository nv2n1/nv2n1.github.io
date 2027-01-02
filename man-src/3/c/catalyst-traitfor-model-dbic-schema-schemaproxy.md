---
title: "Catalyst::TraitFor::Model::DBIC::Schema::SchemaProxy(3)"
name: "catalyst-traitfor-model-dbic-schema-schemaproxy"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-traitfor-model-dbic-schema-schemaproxy/"
description: "Catalyst::TraitFor::Model::DBIC::Schema::SchemaProxy – Proxy Schema Methods and Options from Model"
---

<p>Catalyst::TraitFor::Model::DBIC::Schema::SchemaProxy – Proxy Schema Methods and Options from Model</p> <h2>DESCRIPTION</h2>
<p>Allows you to call your DBIx::Class::Schema methods directly on the Model instance, and passes config options to your DBIx::Class::Schema and DBIx::Class::ResultSet attributes at &quot;BUILD&quot; time.</p>
<p>Methods and attributes local to your &quot;Model&quot; take precedence over DBIx::Class::Schema or DBIx::Class::ResultSet methods and attributes.</p> <h2>CREATING SCHEMA CONFIG ATTRIBUTES</h2>
<p>To create attributes in your &quot;Schema.pm&quot;, use either Moose or Class::Accessor::Grouped, which is inherited from by all DBIx::Class classes automatically. E.g.:</p>

<pre>    __PACKAGE__-&gt;mk_group_accessors(simple =&gt; qw/
        config_key1
        config_key2
        ...
    /);
</pre>
<p>Or with Moose:</p>

<pre>    use Moose;
    has config_key1 =&gt; (is =&gt; 'rw', default =&gt; 'default_value');
</pre>
<p>This code can be added after the md5sum on DBIx::Class::Schema::Loader generated schemas.</p>
<p>At app startup, any non-local options will be passed to these accessors, and can be accessed as usual via &quot;$schema-&gt;config_key1&quot;.</p>
<p>These config values go into your &quot;Model::DB&quot; block, along with normal config values.</p> <h2>CREATING RESULTSET CONFIG ATTRIBUTES</h2>
<p>You can create classdata on DBIx::Class::ResultSet classes to hold values from Catalyst config.</p>
<p>The code for this looks something like this:</p>

<pre>    package MySchema::ResultSet::Foo;
    use base 'DBIx::Class::ResultSet';
    __PACKAGE__-&gt;mk_group_accessors(inherited =&gt; qw/
        rs_config_key1
        rs_config_key2
        ...
    /);
    __PACKAGE__-&gt;rs_config_key1('default_value');
</pre>
<p>Or, if you prefer Moose:</p>

<pre>    package MySchema::ResultSet::Foo;
    use Moose;
    use MooseX::NonMoose;
    use MooseX::ClassAttribute;
    extends 'DBIx::Class::ResultSet';
    sub BUILDARGS { $_[2] } # important
    class_has rs_config_key1 =&gt; (is =&gt; 'rw', default =&gt; 'default_value');
    ...
    __PACKAGE__-&gt;meta-&gt;make_immutable;
    1;
</pre>
<p>In your catalyst config, use the generated Model name as the config key, e.g.:</p>

<pre>    &lt;Model::DB::Users&gt;
        strict_passwords 1
    &lt;/Model::DB::Users&gt;
</pre> <h2>SEE ALSO</h2>
<p>Catalyst::Model::DBIC::Schema, DBIx::Class::Schema</p> <h2>AUTHOR</h2>
<p>See &quot;AUTHOR&quot; in Catalyst::Model::DBIC::Schema and &quot;CONTRIBUTORS&quot; in Catalyst::Model::DBIC::Schema.</p> <h2>COPYRIGHT</h2>
<p>See &quot;COPYRIGHT&quot; in Catalyst::Model::DBIC::Schema.</p> <h2>LICENSE</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
