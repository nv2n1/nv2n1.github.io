---
title: "DBIx::Class::Manual::Troubleshooting(3)"
name: "dbix-class-manual-troubleshooting"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-manual-troubleshooting/"
description: "DBIx::Class::Manual::Troubleshooting – Got a problem? Shoot it."
---

<p>DBIx::Class::Manual::Troubleshooting – Got a problem? Shoot it.</p> <h3>&quot;Can't locate storage blabla&quot;</h3>
<p>You're trying to make a query on a non-connected schema. Make sure you got the current resultset from $schema-&gt;resultset('Artist') on a schema object you got back from <b>connect()</b>.</p> <h3>Tracing SQL</h3>
<p>The &quot;DBIC_TRACE&quot; environment variable controls SQL tracing, so to see what is happening try</p>

<pre>  export DBIC_TRACE=1
</pre>
<p>Alternatively use the &quot;storage-&gt;debug&quot; class method:-</p>

<pre>  $schema-&gt;storage-&gt;debug(1);
</pre>
<p>To send the output somewhere else set debugfh:-</p>

<pre>  $schema-&gt;storage-&gt;debugfh(IO::File-&gt;new('/tmp/trace.out', 'w'));
</pre>
<p>Alternatively you can do this with the environment variable, too:-</p>

<pre>  export DBIC_TRACE=&quot;1=/tmp/trace.out&quot;
</pre> <h3>Can't locate method result_source_instance</h3>
<p>For some reason the table class in question didn't load fully, so the ResultSource object for it hasn't been created. Debug this class in isolation, then try loading the full schema again.</p> <h3>Can't get last insert ID under Postgres with serial primary keys</h3>
<p>Older DBI and DBD::Pg versions do not handle &quot;last_insert_id&quot; correctly, causing code that uses auto-incrementing primary key columns to fail with a message such as:</p>

<pre>  Can't get last insert id at /.../DBIx/Class/Row.pm line 95
</pre>
<p>In particular the RHEL 4 and FC3 Linux distributions both ship with combinations of DBI and DBD::Pg modules that do not work correctly.</p>
<p>DBI version 1.50 and DBD::Pg 1.43 are known to work.</p> <h3>Can't locate object method &quot;source_name&quot; via package</h3>
<p>There's likely a syntax error in the table class referred to elsewhere in this error message. In particular make sure that the package declaration is correct. For example, for a schema &quot; MySchema &quot; you need to specify a fully qualified namespace: &quot; package MySchema::MyTable; &quot;.</p> <h3>syntax error at or near &quot;&lt;something&gt;&quot; ...</h3>
<p>This can happen if you have a relation whose name is a word reserved by your database, e.g. &quot;user&quot;:</p>

<pre>  package My::Schema::User;
  ...
  __PACKAGE__-&gt;table('users');
  __PACKAGE__-&gt;add_columns(qw/ id name /);
  __PACKAGE__-&gt;set_primary_key('id');
  ...
  1;
  package My::Schema::ACL;
  ...
  __PACKAGE__-&gt;table('acl');
  __PACKAGE__-&gt;add_columns(qw/ user_id /);
  __PACKAGE__-&gt;belongs_to( 'user' =&gt; 'My::Schema::User', 'user_id' );
  ...
  1;
  $schema-&gt;resultset('ACL')-&gt;search(
    {},
    {
      join =&gt; [qw/ user /],
      '+select' =&gt; [ 'user.name' ]
    }
  );
</pre>
<p>The SQL generated would resemble something like:</p>

<pre>  SELECT me.user_id, user.name FROM acl me
  JOIN users user ON me.user_id = user.id
</pre>
<p>If, as is likely, your database treats &quot;user&quot; as a reserved word, you'd end up with the following errors:</p>
<p>1) syntax error at or near &quot;.&quot; - due to &quot;user.name&quot; in the SELECT clause</p>
<p>2) syntax error at or near &quot;user&quot; - due to &quot;user&quot; in the JOIN clause</p>
<p>The solution is to enable quoting - see &quot;Setting quoting for the generated SQL&quot; in DBIx::Class::Manual::Cookbook for details.</p> <h3>column &quot;foo DESC&quot; does not exist ...</h3>
<p>This can happen if you are still using the obsolete order hack, and also happen to turn on SQL-quoting.</p>

<pre>  $rs-&gt;search( {}, { order_by =&gt; [ 'name DESC' ] } );
</pre>
<p>The above should be written as:</p>

<pre>  $rs-&gt;search( {}, { order_by =&gt; { -desc =&gt; 'name' } } );
</pre>
<p>For more ways to express order clauses refer to &quot;ORDER BY CLAUSES&quot; in SQL::Abstract::Classic</p> <h3>Perl Performance Issues on Red Hat Systems</h3>
<p>There is a problem with slow performance of certain DBIx::Class operations using the system perl on some Fedora and Red Hat Enterprise Linux system (as well as their derivative distributions such as Centos, White Box and Scientific Linux).</p>
<p>Distributions affected include Fedora 5 through to Fedora 8 and RHEL5 up to and including RHEL5 Update 2. Fedora 9 (which uses perl 5.10) has never been affected - this is purely a perl 5.8.8 issue.</p>
<p>As of September 2008 the following packages are known to be fixed and so free of this performance issue (this means all Fedora and RHEL5 systems with full current updates will not be subject to this problem):-</p>

<pre>  Fedora 8     - perl-5.8.8-41.fc8
  RHEL5        - perl-5.8.8-15.el5_2.1
</pre>
<p>This issue is due to perl doing an exhaustive search of blessed objects under certain circumstances. The problem shows up as performance degradation exponential to the number of DBIx::Class result objects in memory, so can be unnoticeable with certain data sets, but with huge performance impacts on other datasets.</p>
<p>A pair of tests for susceptibility to the issue and performance effects of the bless/overload problem can be found in the DBIx::Class test suite, in the &quot;t/99rh_perl_perf_bug.t&quot; file.</p>
<p>Further information on this issue can be found in &lt;https://bugzilla.redhat.com/show_bug.cgi?id=379791&gt;, &lt;https://bugzilla.redhat.com/show_bug.cgi?id=460308&gt; and &lt;http://rhn.redhat.com/errata/RHBA-2008-0876.html&gt;</p> <h3>Excessive Memory Allocation with TEXT/BLOB/etc. Columns and Large LongReadLen</h3>
<p>It has been observed, using DBD::ODBC, that creating a DBIx::Class::Row object which includes a column of data type TEXT/BLOB/etc. will allocate LongReadLen bytes. This allocation does not leak, but if LongReadLen is large in size, and many such result objects are created, e.g. as the output of a ResultSet query, the memory footprint of the Perl interpreter can grow very large.</p>
<p>The solution is to use the smallest practical value for LongReadLen.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
