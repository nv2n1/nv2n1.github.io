---
title: "Jifty::DBI::SchemaGenerator(3)"
name: "jifty-dbi-schemagenerator"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-schemagenerator/"
description: "Jifty::DBI::SchemaGenerator – Generate a table schema from Jifty::DBI records"
---

<p>Jifty::DBI::SchemaGenerator – Generate a table schema from Jifty::DBI records</p> <h2>DESCRIPTION</h2>
<p>This module turns a Jifty::Record object into an SQL schema for your chosen database. At the moment, your choices are MySQL, SQLite, or PostgreSQL. Oracle might also work right, though it's untested.</p> <h2>SYNOPSIS</h2>
<h3>The Short Answer</h3><p>See below for where we get the $handle and $model variables.</p><pre><code>  use Jifty::DBI::SchemaGenerator;
  ...
  my $s_gen = Jifty::DBI::SchemaGenerator-&gt;new( $handle );
  $s_gen-&gt;add_model($model);
  my @statements = $s_gen-&gt;create_table_sql_statements;
  print join("\n", @statements, '');
  ...</code></pre><h3>The Long Version</h3><p>See Jifty::DBI for details about the first two parts.</p><dl> 
<dt>MyModel</dt> 
<dd> <pre>  package MyModel; 
  # lib/MyModel.pm
  use warnings;
  use strict;
  use base qw(Jifty::DBI::Record);
  # your custom code goes here.
  1;
    </pre> </dd> 
<dt>MyModel::Schema</dt> 
<dd> <pre>  package MyModel::Schema;
  # lib/MyModel/Schema.pm
  use warnings;
  use strict;
  use Jifty::DBI::Schema;
  column foo =&gt; type is 'text';
  column bar =&gt; type is 'text';
  1;
    </pre> </dd> 
<dt>myscript.pl</dt> 
<dd> <pre>  #!/usr/bin/env perl
  # myscript.pl
  use strict;
  use warnings;
  use Jifty::DBI::SchemaGenerator;
  use Jifty::DBI::Handle;
  use MyModel;
  use MyModel::Schema;
  my $handle = Jifty::DBI::Handle-&gt;new();
  $handle-&gt;connect(
    driver   =&gt; 'SQLite',
    database =&gt; 'testdb',
  );
  my $model = MyModel-&gt;new($handle);
  my $s_gen = Jifty::DBI::SchemaGenerator-&gt;new( $handle );
  $s_gen-&gt;add_model($model);
  # here's the basic point of this module:
  my @statements = $s_gen-&gt;create_table_sql_statements;
  print join(&quot;\n&quot;, @statements, '');
  # this part is directly from Jifty::Script::Schema::create_all_tables()
  $handle-&gt;begin_transaction;
  for my $statement (@statements) {
    my $ret = $handle-&gt;simple_query($statement);
    $ret or die &quot;error creating a table: &quot; . $ret-&gt;error_message;
  }
  $handle-&gt;commit;
    </pre> </dd>
</dl><h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>Class::Accessor::Fast</p>
<p>DBIx::DBSchema</p>
<p>Class::ReturnValue</p> <h2>METHODS</h2> <h3>new HANDLE</h3>
<p>Creates a new &quot;Jifty::DBI::SchemaGenerator&quot; object. The single required argument is a &quot;Jifty::DBI::Handle&quot;.</p> <h3>add_model MODEL</h3>
<p>Adds a new model class to the SchemaGenerator. Model should be an object which is an instance of &quot;Jifty::DBI::Record&quot; or a subclass thereof. It may also be a string which is the name of such a class/subclass; in the latter case, &quot;add_model&quot; will instantiate an object of the class.</p>
<p>The model must define the instance methods &quot;schema&quot; and &quot;table&quot;.</p>
<p>Returns true if the model was added successfully; returns a false &quot;Class::ReturnValue&quot; error otherwise.</p> <h3>column_definition_sql TABLENAME COLUMNNAME</h3>
<p>Given a table name and a column name, returns the SQL fragment describing that column for the current database.</p> <h3>create_table_sql_statements</h3>
<p>Returns a list of SQL statements (as strings) to create tables for all of the models added to the SchemaGenerator.</p> <h3>create_table_sql_text</h3>
<p>Returns a string containing a sequence of SQL statements to create tables for all of the models added to the SchemaGenerator.</p>
<p>This is just a trivial wrapper around &quot;create_table_sql_statements&quot;.</p> <h3>PRIVATE _db_schema_table_from_model MODEL</h3>
<p>Takes an object of a subclass of Jifty::DBI::Record; returns a new &quot;DBIx::DBSchema::Table&quot; object corresponding to the model.</p> <h3>PRIVATE _error STRING</h3>
<p>Takes in a string and returns it as a Class::ReturnValue error object.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-&lt;RT NAME&gt;@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David Glasser &quot;glasser@bestpractical.com&quot;</p>
<p>Some pod by Eric Wilhelm &lt;ewilhelm at cpan dot org&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005, Best Practical Solutions, LLC. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
