---
title: "DBIx::Class::Candy(3)"
name: "dbix-class-candy"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-candy/"
description: "DBIx::Class::Candy – Sugar for your favorite ORM, DBIx::Class"
---

<p>DBIx::Class::Candy – Sugar for your favorite ORM, DBIx::Class</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema::Result::Artist;
 use DBIx::Class::Candy -autotable =&gt; v1;
 primary_column id =&gt; {
   data_type =&gt; 'int',
   is_auto_increment =&gt; 1,
 };
 column name =&gt; {
   data_type =&gt; 'varchar',
   size =&gt; 25,
   is_nullable =&gt; 1,
 };
 has_many albums =&gt; 'A::Schema::Result::Album', 'artist_id';
 1;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;DBIx::Class::Candy&quot; is a simple sugar layer for definition of DBIx::Class results. Note that it may later be expanded to add sugar for more &quot;DBIx::Class&quot; related things. By default &quot;DBIx::Class::Candy&quot;:</p>
<ul> <li>turns on strict and warnings</li> <li>sets your parent class</li> <li>exports a bunch of the package methods that you normally use to define your DBIx::Class results</li> <li>makes a few aliases to make some of the original method names shorter or more clear</li> <li>defines very few new subroutines that transform the arguments passed to them</li>
</ul>
<p>It assumes a DBIx::Class::Core-like API, but you can tailor it to suit your needs.</p> <h2>IMPORT OPTIONS</h2>
<p>See &quot;SETTING DEFAULT IMPORT OPTIONS&quot; for information on setting these schema wide.</p> <h3>-base</h3>
<pre> use DBIx::Class::Candy -base =&gt; 'MyApp::Schema::Result';
</pre>
<p>The first thing you can do to customize your usage of &quot;DBIx::Class::Candy&quot; is change the parent class. Do that by using the &quot;-base&quot; import option.</p> <h3>-autotable</h3>
<pre> use DBIx::Class::Candy -autotable =&gt; v1;
</pre>
<p>Don't waste your precious keystrokes typing &quot;table 'buildings'&quot;, let &quot;DBIx::Class::Candy&quot; do that for you! See &quot;AUTOTABLE VERSIONS&quot; for what the existing versions will generate for you.</p> <h3>-components</h3>
<pre> use DBIx::Class::Candy -components =&gt; ['FilterColumn'];
</pre>
<p>&quot;DBIx::Class::Candy&quot; allows you to set which components you are using at import time so that the components can define their own sugar to export as well. See DBIx::Class::Candy::Exports for details on how that works.</p> <h3>-perl5</h3>
<pre> use DBIx::Class::Candy -perl5 =&gt; v10;
</pre>
<p>I love the new features in Perl 5.10 and 5.12, so I felt that it would be nice to remove the boiler plate of doing &quot;use feature ':5.10'&quot; and add it to my sugar importer. Feel free not to use this.</p> <h3>-experimental</h3>
<pre> use DBIx::Class::Candy -experimental =&gt; ['signatures'];
</pre>
<p>I would like to use signatures and postfix dereferencing in all of my &quot;DBIx::Class&quot; classes. This makes that goal trivial.</p> <h2>IMPORTED SUBROUTINES</h2>
<p>Most of the imported subroutines are the same as what you get when you use the normal interface for result definition: they have the same names and take the same arguments. In general write the code the way you normally would, leaving out the &quot;__PACKAGE__-&gt;&quot; part. The following are methods that are exported with the same name and arguments:</p>

<pre> belongs_to
 has_many
 has_one
 inflate_column
 many_to_many
 might_have
 remove_column
 remove_columns
 resultset_attributes
 resultset_class
 sequence
 source_name
 table
</pre>
<p>There are some exceptions though, which brings us to:</p> <h2>IMPORTED ALIASES</h2>
<p>These are merely renamed versions of the functions you know and love. The idea is to make your result classes a tiny bit prettier by aliasing some methods. If you know your &quot;DBIx::Class&quot; API you noticed that in the &quot;SYNOPSIS&quot; I used &quot;column&quot; instead of &quot;add_columns&quot; and &quot;primary_key&quot; instead of &quot;set_primary_key&quot;. The old versions work, this is just nicer. A list of aliases are as follows:</p>

<pre> column            =&gt; 'add_columns',
 primary_key       =&gt; 'set_primary_key',
 unique_constraint =&gt; 'add_unique_constraint',
 relationship      =&gt; 'add_relationship',
</pre> <h2>SETTING DEFAULT IMPORT OPTIONS</h2>
<p>Eventually you will get tired of writing the following in every single one of your results:</p>

<pre> use DBIx::Class::Candy
   -base      =&gt; 'MyApp::Schema::Result',
   -perl5     =&gt; v12,
   -autotable =&gt; v1,
   -experimental =&gt; ['signatures'];
</pre>
<p>You can set all of these for your whole schema if you define your own &quot;Candy&quot; subclass as follows:</p>

<pre> package MyApp::Schema::Candy;
 use base 'DBIx::Class::Candy';
 sub base { $_[1] || 'MyApp::Schema::Result' }
 sub perl_version { 12 }
 sub autotable { 1 }
 sub experimental { ['signatures'] }
</pre>
<p>Note the &quot;$_[1] ||&quot; in &quot;base&quot;. All of these methods are passed the values passed in from the arguments to the subclass, so you can either throw them away, honor them, die on usage, or whatever. To be clear, if you define your subclass, and someone uses it as follows:</p>

<pre> use MyApp::Schema::Candy
    -base =&gt; 'MyApp::Schema::Result',
    -perl5 =&gt; v18,
    -autotable =&gt; v1,
    -experimental =&gt; ['postderef'];
</pre>
<p>Your &quot;base&quot; method will get &quot;MyApp::Schema::Result&quot;, your &quot;perl_version&quot; will get 18, your &quot;experimental&quot; will get &quot;['postderef']&quot;, and your &quot;autotable&quot; will get 1.</p> <h2>SECONDARY API</h2> <h3>has_column</h3>
<p>There is currently a single &quot;transformer&quot; for &quot;add_columns&quot;, so that people used to the Moose api will feel more at home. Note that this <b>may</b> go into a &quot;Candy Component&quot; at some point.</p>
<p>Example usage:</p>

<pre> has_column foo =&gt; (
   data_type =&gt; 'varchar',
   size =&gt; 25,
   is_nullable =&gt; 1,
 );
</pre> <h3>primary_column</h3>
<p>Another handy little feature that allows you to define a column and set it as the primary key in a single call:</p>

<pre> primary_column id =&gt; {
   data_type =&gt; 'int',
   is_auto_increment =&gt; 1,
 };
</pre>
<p>If your table has multiple columns in its primary key, merely call this method for each column:</p>

<pre> primary_column person_id =&gt; { data_type =&gt; 'int' };
 primary_column friend_id =&gt; { data_type =&gt; 'int' };
</pre> <h3>unique_column</h3>
<p>This allows you to define a column and set it as unique in a single call:</p>

<pre> unique_column name =&gt; {
   data_type =&gt; 'varchar',
   size =&gt; 30,
 };
</pre> <h2>AUTOTABLE VERSIONS</h2>
<p>Currently there are two versions:</p> <h3>&quot;v1&quot;</h3>
<p>It looks at your class name, grabs everything after &quot;::Schema::Result::&quot; (or &quot;::Result::&quot;), removes the &quot;::&quot;'s, converts it to underscores instead of camel-case, and pluralizes it. Here are some examples if that's not clear:</p>

<pre> MyApp::Schema::Result::Cat -&gt; cats
 MyApp::Schema::Result::Software::Building -&gt; software_buildings
 MyApp::Schema::Result::LonelyPerson -&gt; lonely_people
 MyApp::DB::Result::FriendlyPerson -&gt; friendly_people
 MyApp::DB::Result::Dog -&gt; dogs
</pre> <h3>'singular'</h3>
<p>It looks at your class name, grabs everything after &quot;::Schema::Result::&quot; (or &quot;::Result::&quot;), removes the &quot;::&quot;'s and converts it to underscores instead of camel-case. Here are some examples if that's not clear:</p>

<pre> MyApp::Schema::Result::Cat -&gt; cat
 MyApp::Schema::Result::Software::Building -&gt; software_building
 MyApp::Schema::Result::LonelyPerson -&gt; lonely_person
 MyApp::DB::Result::FriendlyPerson -&gt; friendly_person
 MyApp::DB::Result::Dog -&gt; dog
</pre>
<p>Also, if you just want to be different, you can easily set up your own naming scheme. Just add a &quot;gen_table&quot; method to your candy subclass. The method gets passed the class name and the autotable version, which of course you may ignore. For example, one might just do the following:</p>

<pre> sub gen_table {
   my ($self, $class) = @_;
   $class =~ s/::/_/g;
   lc $class;
 }
</pre>
<p>Which would transform &quot;MyApp::Schema::Result::Foo&quot; into &quot;myapp_schema_result_foo&quot;.</p>
<p>Or maybe instead of using the standard &quot;MyApp::Schema::Result&quot; namespace you decided to be different and do &quot;MyApp::DB::Table&quot; or something silly like that. You could pre-process your class name so that the default &quot;gen_table&quot; will still work:</p>

<pre> sub gen_table {
   my $self = shift;
   my $class = $_[0];
   $class =~ s/::DB::Table::/::Schema::Result::/;
   return $self-&gt;next::method(@_);
 }
</pre> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
