---
title: "Class::DBI::Loader(3)"
name: "class-dbi-loader"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-dbi-loader/"
description: "Class::DBI::Loader – Dynamic definition of Class::DBI sub classes."
---

<p>Class::DBI::Loader – Dynamic definition of Class::DBI sub classes.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Class::DBI::Loader;
  my $loader = Class::DBI::Loader-&gt;new(
    dsn                     =&gt; "dbi:mysql:dbname",
    user                    =&gt; "root",
    password                =&gt; "",
    options                 =&gt; { RaiseError =&gt; 1, AutoCommit =&gt; 0 },
    namespace               =&gt; "Data",
    additional_classes      =&gt; qw/Class::DBI::AbstractSearch/, # or arrayref
    additional_base_classes =&gt; qw/My::Stuff/, # or arrayref
    left_base_classes       =&gt; qw/Class::DBI::Sweet/, # or arrayref
    constraint              =&gt; '^foo.*',
    relationships           =&gt; 1,
    options                 =&gt; { AutoCommit =&gt; 1 }, 
    inflect                 =&gt; { child =&gt; 'children' },
    require                 =&gt; 1
  );
  my $class = $loader-&gt;find_class('film'); # $class =&gt; Data::Film
  my $obj = $class-&gt;retrieve(1);</code></pre><p>use with mod_perl</p><p>in your startup.pl</p><pre><code>  # load all tables
  use Class::DBI::Loader;
  my $loader = Class::DBI::Loader-&gt;new(
    dsn       =&gt; "dbi:mysql:dbname",
    user      =&gt; "root",
    password  =&gt; "",
    namespace =&gt; "Data",
  );</code></pre><p>in your web application.</p><pre><code>  use strict;
  # you can use Data::Film directly
  my $film = Data::Film-&gt;retrieve($id);</code></pre><h2>DESCRIPTION</h2>
<p>Class::DBI::Loader automate the definition of Class::DBI sub-classes. scan table schemas and setup columns, primary key.</p>
<p>class names are defined by table names and namespace option.</p>

<pre> +-----------+-----------+-----------+
 |   table   | namespace | class     |
 +-----------+-----------+-----------+
 |   foo     | Data      | Data::Foo |
 |   foo_bar |           | FooBar    |
 +-----------+-----------+-----------+
</pre>
<p>Class::DBI::Loader supports MySQL, Postgres and SQLite.</p>
<p>See Class::DBI::Loader::Generic.</p> <h2>METHODS</h2> <h3>new %args</h3>
<dl> 
<dt>additional_base_classes</dt> 
<dd>List of additional base classes your table classes will use.</dd> 
<dt>left_base_classes</dt> 
<dd>List of additional base classes, that need to be leftmost, for example Class::DBI::Sweet (former Catalyst::Model::CDBI::Sweet).</dd> 
<dt>additional_classes</dt> 
<dd>List of additional classes which your table classes will use.</dd> 
<dt>constraint</dt> 
<dd>Only load tables matching regex.</dd> 
<dt>exclude</dt> 
<dd>Exclude tables matching regex.</dd> 
<dt>debug</dt> 
<dd>Enable debug messages.</dd> 
<dt>dsn</dt> 
<dd>DBI Data Source Name.</dd> 
<dt>namespace</dt> 
<dd>Namespace under which your table classes will be initialized.</dd> 
<dt>password</dt> 
<dd>Password.</dd> 
<dt>options</dt> 
<dd>Optional hashref to specify DBI connect options</dd> 
<dt>relationships</dt> 
<dd>Try to automatically detect/setup has_a and has_many relationships.</dd> 
<dt>inflect</dt> 
<dd>An hashref, which contains exceptions to <b>Lingua::EN::Inflect::PL()</b>. Useful for foreign language column names.</dd> 
<dt>user</dt> 
<dd>Username.</dd> 
<dt>require</dt> 
<dd>Attempt to require the dynamically defined module, so that extensions defined in files. By default errors from imported modules are suppressed. When you want to debug, use require_warn.</dd> 
<dt>require_warn</dt> 
<dd>Warn of import errors when requiring modules.</dd>
</dl> <h2>AUTHOR</h2>
<p>Daisuke Maki &quot;dmaki@cpan.org&quot;</p> <h2>AUTHOR EMERITUS</h2>
<p>Sebastian Riedel, &quot;sri@oook.de&quot; IKEBE Tomohiro, &quot;ikebe@edge.co.jp&quot;</p> <h2>THANK YOU</h2>
<p>Adam Anderson, Andy Grundman, Autrijus Tang, Dan Kubb, David Naughton, Randal Schwartz, Simon Flack and all the others who've helped.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Class::DBI, Class::DBI::mysql, Class::DBI::Pg, Class::DBI::SQLite, Class::DBI::Loader::Generic, Class::DBI::Loader::mysql, Class::DBI::Loader::Pg, Class::DBI::Loader::SQLite</p>
