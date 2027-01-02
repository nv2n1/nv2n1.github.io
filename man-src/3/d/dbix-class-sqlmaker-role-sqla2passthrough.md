---
title: "DBIx::Class::SQLMaker::Role::SQLA2Passthrough(3)"
name: "dbix-class-sqlmaker-role-sqla2passthrough"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-sqlmaker-role-sqla2passthrough/"
description: "DBIx::Class::SQLMaker::Role::SQLA2Passthrough – A test of future possibilities"
---

<p>DBIx::Class::SQLMaker::Role::SQLA2Passthrough – A test of future possibilities</p> <h2>SYNOPSIS</h2>
<ul> <li>select and group_by options are processed using the richer SQLA2 code</li> <li>expand_join_condition is provided to more easily express rich joins</li>
</ul><p>See "examples/sqla2passthrough.pl" for a small amount of running code.</p><h2>SETUP</h2>
<pre>  (on_connect_call =&gt; sub {
     my ($storage) = @_;
     $storage-&gt;sql_maker
             -&gt;with::roles('DBIx::Class::SQLMaker::Role::SQLA2Passthrough');
  })
</pre> <h3>expand_join_condition</h3>
<pre>  __PACKAGE__-&gt;has_many(minions =&gt; 'Blah::Person' =&gt; sub {
    my ($args) = @_;
    $args-&gt;{self_resultsource}
         -&gt;schema-&gt;storage-&gt;sql_maker
         -&gt;expand_join_condition(
             $args
           );
  });
</pre> <h3>on</h3>
<pre>  __PACKAGE__-&gt;has_many(minions =&gt; 'Blah::Person' =&gt; on {
    { 'self.group_id' =&gt; 'foreign.group_id',
      'self.rank' =&gt; { '&gt;', 'foreign.rank' } }
  });
</pre>
<p>Or with ParameterizedJoinHack,</p>

<pre>  __PACKAGE__-&gt;parameterized_has_many(
      priority_tasks =&gt; 'MySchema::Result::Task',
      [['min_priority'] =&gt; sub {
          my $args = shift;
          return +{
              &quot;$args-&gt;{foreign_alias}.owner_id&quot; =&gt; {
                  -ident =&gt; &quot;$args-&gt;{self_alias}.id&quot;,
              },
              &quot;$args-&gt;{foreign_alias}.priority&quot; =&gt; {
                  '&gt;=' =&gt; $_{min_priority},
              },
          };
      }],
  );
</pre>
<p>becomes</p>

<pre>  __PACKAGE__-&gt;parameterized_has_many(
      priority_tasks =&gt; 'MySchema::Result::Task',
      [['min_priority'] =&gt; on {
        { 'foreign.owner_id' =&gt; 'self.id',
          'foreign.priority' =&gt; { '&gt;=', { -value =&gt; $_{min_priority} } } }
      }]
  );
</pre>
<p>Note that foreign/self can appear in such a condition on either side, BUT if you want DBIx::Class to be able to use a join-less version you must ensure that the LHS is all foreign columns, i.e.</p>

<pre>  on {
    +{
      'foreign.x' =&gt; 'self.x',
      'self.y' =&gt; { -between =&gt; [ 'foreign.y1', 'foreign.y2' ] }
    }
  }
</pre>
<p>is completely valid but DBIC will insist on doing a JOIN even if you have a fully populated row object to call &quot;search_related&quot; on - to avoid the spurious JOIN, you must specify it with explicit LHS foreign cols as:</p>

<pre>  on {
    +{
      'foreign.x' =&gt; 'self.x',
      'foreign.y1' =&gt; { '&lt;=', 'self.y' },
      'foreign.y2' =&gt; { '&gt;=', 'self.y' },
    }
  }
</pre>
