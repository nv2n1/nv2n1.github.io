---
title: "DBIx::Class::CDBICompat(3)"
name: "dbix-class-cdbicompat"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-cdbicompat/"
description: "DBIx::Class::CDBICompat – Class::DBI Compatibility layer."
---

<p>DBIx::Class::CDBICompat – Class::DBI Compatibility layer.</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::CDBI;
  use base qw/DBIx::Class::CDBICompat/;
  ...continue as Class::DBI...</code></pre><h2>DESCRIPTION</h2>
<p>DBIx::Class features a fully featured compatibility layer with Class::DBI and some common plugins to ease transition for existing CDBI users.</p>
<p>This is not a wrapper or subclass of DBIx::Class but rather a series of plugins. The result being that even though you're using the Class::DBI emulation layer you are still getting DBIx::Class objects. You can use all DBIx::Class features and methods via CDBICompat. This allows you to take advantage of DBIx::Class features without having to rewrite your CDBI code.</p> <h3>Plugins</h3>
<p>CDBICompat is good enough that many CDBI plugins will work with CDBICompat, but many of the plugin features are better done with DBIx::Class methods.</p>
<p><i>Class::DBI::AbstractSearch</i></p>
<p>search_where() is fully emulated using DBIC's search. Aside from emulation there's no reason to use search_where().</p>
<p><i>Class::DBI::Plugin::NoCache</i></p>
<p>&quot;nocache&quot; is fully emulated.</p>
<p><i>Class::DBI::Sweet</i></p>
<p>The features of CDBI::Sweet are better done using DBIC methods which are almost exactly the same.</p>
<p><i>Class::DBI::Plugin::DeepAbstractSearch</i></p>
<p>This plugin will work, but it is more efficiently done using DBIC's native search facilities. The major difference is that DBIC will not infer the join for you, you have to tell it the join tables.</p> <h3>Choosing Features</h3>
<p>In fact, this class is just a recipe containing all the features emulated. If you like, you can choose which features to emulate by building your own class and loading it like this:</p>

<pre>  package My::DB;
  __PACKAGE__-&gt;load_own_components(qw/CDBICompat/);
</pre>
<p>this will automatically load the features included in My::DB::CDBICompat, provided it looks something like this:</p>

<pre>  package My::DB::CDBICompat;
  __PACKAGE__-&gt;load_components(qw/
    CDBICompat::ColumnGroups
    CDBICompat::Retrieve
    CDBICompat::HasA
    CDBICompat::HasMany
    CDBICompat::MightHave
  /);
</pre> <h2>LIMITATIONS</h2> <h3>Unimplemented</h3>
<p>The following methods and classes are not emulated, maybe in the future.</p>
<dl> 
<dt>Class::DBI::Query</dt> 
<dd>Deprecated in Class::DBI.</dd> 
<dt>Class::DBI::Column</dt> 
<dd>Not documented in Class::DBI. CDBICompat's <b>columns()</b> returns a plain string, not an object.</dd> 
<dt><b>data_type()</b></dt> 
<dd>Undocumented CDBI method.</dd>
</dl> <h3>Limited Support</h3>
<p>The following elements of Class::DBI have limited support.</p>
<dl> 
<dt>Class::DBI::Relationship</dt> 
<dd>The semi-documented Class::DBI::Relationship objects returned by &quot;meta_info($type, $col)&quot; are mostly emulated except for their &quot;args&quot; method.</dd> 
<dt>Relationships</dt> 
<dd>Relationships between tables (has_a, has_many...) must be declared after all tables in the relationship have been declared. Thus the usual CDBI idiom of declaring columns and relationships for each class together will not work. They must instead be done like so:  <pre>    package Foo;
    use base qw(Class::DBI);
    Foo-&gt;table(&quot;foo&quot;);
    Foo-&gt;columns( All =&gt; qw(this that bar) );
    package Bar;
    use base qw(Class::DBI);
    Bar-&gt;table(&quot;bar&quot;);
    Bar-&gt;columns( All =&gt; qw(up down) );
    # Now that Foo and Bar are declared it is safe to declare a
    # relationship between them
    Foo-&gt;has_a( bar =&gt; &quot;Bar&quot; );
    </pre> </dd>
</dl> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
