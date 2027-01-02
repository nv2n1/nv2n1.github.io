---
title: "DBIx::Class::Candy::ResultSet(3)"
name: "dbix-class-candy-resultset"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-candy-resultset/"
description: "DBIx::Class::Candy::ResultSet – Sugar for your resultsets"
---

<p>DBIx::Class::Candy::ResultSet – Sugar for your resultsets</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema::ResultSet::Artist;
 use DBIx::Class::Candy::ResultSet
   -components =&gt; ['Helper::ResultSet::Me'];
 use experimental 'signatures';
 sub by_name ($self, $name) { $self-&gt;search({ $self-&gt;me . 'name' =&gt; $name }) }
 1;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;DBIx::Class::Candy::ResultSet&quot; is an initial sugar layer in the spirit of DBIx::Class::Candy. Unlike the original it does not define a DSL, though I do have plans for that in the future. For now all it does is set some imports:</p>
<ul> <li>turns on strict and warnings</li> <li>sets your parent class</li> <li>sets your mro to &quot;c3&quot;</li>
</ul> <h2>IMPORT OPTIONS</h2>
<p>See &quot;SETTING DEFAULT IMPORT OPTIONS&quot; for information on setting these schema wide.</p> <h3>-base</h3>
<pre> use DBIx::Class::Candy::ResultSet -base =&gt; 'MyApp::Schema::ResultSet';
</pre>
<p>The first thing you can do to customize your usage of &quot;DBIx::Class::Candy::ResultSet&quot; is change the parent class. Do that by using the &quot;-base&quot; import option.</p> <h3>-components</h3>
<pre> use DBIx::Class::Candy::ResultSet -components =&gt; ['Helper::ResultSet::Me'];
</pre>
<p>&quot;DBIx::Class::Candy::ResultSet&quot; allows you to set which components you are using at import time.</p> <h3>-perl5</h3>
<pre> use DBIx::Class::Candy::ResultSet -perl5 =&gt; v20;
</pre>
<p>I love the new features in Perl 5.20, so I felt that it would be nice to remove the boiler plate of doing &quot;use feature ':5.20'&quot; and add it to my sugar importer. Feel free not to use this.</p> <h2>SETTING DEFAULT IMPORT OPTIONS</h2>
<p>Eventually you will get tired of writing the following in every single one of your resultsets:</p>

<pre> use DBIx::Class::Candy::ResultSet
   -base      =&gt; 'MyApp::Schema::ResultSet',
   -perl5     =&gt; v20,
   -experimental =&gt; ['signatures'];
</pre>
<p>You can set all of these for your whole schema if you define your own &quot;Candy::ResultSet&quot; subclass as follows:</p>

<pre> package MyApp::Schema::Candy::ResultSet;
 use base 'DBIx::Class::Candy::ResultSet';
 sub base { $_[1] || 'MyApp::Schema::ResultSEt' }
 sub perl_version { 20 }
 sub experimental { ['signatures'] }
</pre>
<p>Note the &quot;$_[1] ||&quot; in &quot;base&quot;. All of these methods are passed the values passed in from the arguments to the subclass, so you can either throw them away, honor them, die on usage, or whatever. To be clear, if you define your subclass, and someone uses it as follows:</p>

<pre> use MyApp::Schema::Candy::ResultSet
    -base =&gt; 'MyApp::Schema::ResultSet',
    -perl5 =&gt; v18,
   -experimental =&gt; ['postderef'];
</pre>
<p>Your &quot;base&quot; method will get &quot;MyApp::Schema::ResultSet&quot;, your &quot;experimental&quot; will get &quot;['postderef']&quot;, and your &quot;perl_version&quot; will get 18.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
