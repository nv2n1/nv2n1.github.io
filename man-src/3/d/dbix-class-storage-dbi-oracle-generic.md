---
title: "DBIx::Class::Storage::DBI::Oracle::Generic(3)"
name: "dbix-class-storage-dbi-oracle-generic"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-oracle-generic/"
description: "DBIx::Class::Storage::DBI::Oracle::Generic – Oracle Support for DBIx::Class"
---

<p>DBIx::Class::Storage::DBI::Oracle::Generic – Oracle Support for DBIx::Class</p> <h2>SYNOPSIS</h2>
<pre><code>  # In your result (table) classes
  use base 'DBIx::Class::Core';
  __PACKAGE__-&gt;add_columns({ id =&gt; { sequence =&gt; 'mysequence', auto_nextval =&gt; 1 } });
  __PACKAGE__-&gt;set_primary_key('id');
  # Somewhere in your Code
  # add some data to a table with a hierarchical relationship
  $schema-&gt;resultset('Person')-&gt;create ({
        firstname =&gt; 'foo',
        lastname =&gt; 'bar',
        children =&gt; [
            {
                firstname =&gt; 'child1',
                lastname =&gt; 'bar',
                children =&gt; [
                    {
                        firstname =&gt; 'grandchild',
                        lastname =&gt; 'bar',
                    }
                ],
            },
            {
                firstname =&gt; 'child2',
                lastname =&gt; 'bar',
            },
        ],
    });
  # select from the hierarchical relationship
  my $rs = $schema-&gt;resultset('Person')-&gt;search({},
    {
      'start_with' =&gt; { 'firstname' =&gt; 'foo', 'lastname' =&gt; 'bar' },
      'connect_by' =&gt; { 'parentid' =&gt; { '-prior' =&gt; { -ident =&gt; 'personid' } },
      'order_siblings_by' =&gt; { -asc =&gt; 'name' },
    };
  );
  # this will select the whole tree starting from person "foo bar", creating
  # following query:
  # SELECT
  #     me.persionid me.firstname, me.lastname, me.parentid
  # FROM
  #     person me
  # START WITH
  #     firstname = 'foo' and lastname = 'bar'
  # CONNECT BY
  #     parentid = prior personid
  # ORDER SIBLINGS BY
  #     firstname ASC</code></pre><h2>DESCRIPTION</h2>
<p>This class implements base Oracle support. The subclass DBIx::Class::Storage::DBI::Oracle::WhereJoins is for &quot;(+)&quot; joins in Oracle versions before 9.0.</p> <h2>METHODS</h2> <h3>get_autoinc_seq</h3>
<p>Returns the sequence name for an autoincrement column</p> <h3>datetime_parser_type</h3>
<p>This sets the proper DateTime::Format module for use with DBIx::Class::InflateColumn::DateTime.</p> <h3>connect_call_datetime_setup</h3>
<p>Used as:</p>

<pre>    on_connect_call =&gt; 'datetime_setup'
</pre>
<p>In connect_info to set the session nls date, and timestamp values for use with DBIx::Class::InflateColumn::DateTime and the necessary environment variables for DateTime::Format::Oracle, which is used by it.</p>
<p>Maximum allowable precision is used, unless the environment variables have already been set.</p>
<p>These are the defaults used:</p>

<pre>  $ENV{NLS_DATE_FORMAT}         ||= 'YYYY-MM-DD HH24:MI:SS';
  $ENV{NLS_TIMESTAMP_FORMAT}    ||= 'YYYY-MM-DD HH24:MI:SS.FF';
  $ENV{NLS_TIMESTAMP_TZ_FORMAT} ||= 'YYYY-MM-DD HH24:MI:SS.FF TZHTZM';
</pre>
<p>To get more than second precision with DBIx::Class::InflateColumn::DateTime for your timestamps, use something like this:</p>

<pre>  use Time::HiRes 'time';
  my $ts = DateTime-&gt;from_epoch(epoch =&gt; time);
</pre> <h3>relname_to_table_alias</h3>
<p>DBIx::Class uses DBIx::Class::Relationship names as table aliases in queries.</p>
<p>Unfortunately, Oracle doesn't support identifiers over 30 chars in length, so the DBIx::Class::Relationship name is shortened and appended with half of an MD5 hash.</p>
<p>See &quot;relname_to_table_alias&quot; in DBIx::Class::Storage::DBI.</p> <h3>with_deferred_fk_checks</h3>
<p>Runs a coderef between:</p>

<pre>  alter session set constraints = deferred
  ...
  alter session set constraints = immediate
</pre>
<p>to defer foreign key checks.</p>
<p>Constraints must be declared &quot;DEFERRABLE&quot; for this to work.</p> <h2>ATTRIBUTES</h2>
<p>Following additional attributes can be used in resultsets.</p> <h3>connect_by or connect_by_nocycle</h3>
<dl> 
<dt>Value: \%connect_by</dt> 

</dl>
<p>A hashref of conditions used to specify the relationship between parent rows and child rows of the hierarchy.</p>

<pre>  connect_by =&gt; { parentid =&gt; 'prior personid' }
  # adds a connect by statement to the query:
  # SELECT
  #     me.persionid me.firstname, me.lastname, me.parentid
  # FROM
  #     person me
  # CONNECT BY
  #     parentid = prior persionid
  connect_by_nocycle =&gt; { parentid =&gt; 'prior personid' }
  # adds a connect by statement to the query:
  # SELECT
  #     me.persionid me.firstname, me.lastname, me.parentid
  # FROM
  #     person me
  # CONNECT BY NOCYCLE
  #     parentid = prior persionid
</pre> <h3>start_with</h3>
<dl> 
<dt>Value: \%condition</dt> 

</dl>
<p>A hashref of conditions which specify the root row(s) of the hierarchy.</p>
<p>It uses the same syntax as &quot;search&quot; in DBIx::Class::ResultSet</p>

<pre>  start_with =&gt; { firstname =&gt; 'Foo', lastname =&gt; 'Bar' }
  # SELECT
  #     me.persionid me.firstname, me.lastname, me.parentid
  # FROM
  #     person me
  # START WITH
  #     firstname = 'foo' and lastname = 'bar'
  # CONNECT BY
  #     parentid = prior persionid
</pre> <h3>order_siblings_by</h3>
<dl> 
<dt>Value: ($order_siblings_by | \@order_siblings_by)</dt> 

</dl>
<p>Which column(s) to order the siblings by.</p>
<p>It uses the same syntax as &quot;order_by&quot; in DBIx::Class::ResultSet</p>

<pre>  'order_siblings_by' =&gt; 'firstname ASC'
  # SELECT
  #     me.persionid me.firstname, me.lastname, me.parentid
  # FROM
  #     person me
  # CONNECT BY
  #     parentid = prior persionid
  # ORDER SIBLINGS BY
  #     firstname ASC
</pre> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
