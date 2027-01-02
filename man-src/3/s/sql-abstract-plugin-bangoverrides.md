---
title: "SQL::Abstract::Plugin::BangOverrides(3)"
name: "sql-abstract-plugin-bangoverrides"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-abstract-plugin-bangoverrides/"
description: "SQL::Abstract::Plugin::BangOverrides"
---

<p>SQL::Abstract::Plugin::BangOverrides</p> <h3>SYNOPSIS</h3>
<pre>  $sqla-&gt;plugin('+BangOverrides');
  ...
  profit();
</pre> <h2>METHODS</h2> <h3>register_extensions</h3>
<p>Wraps all currently existing clause based statements such that when a clause of '!name' is encountered, if its value is a coderef, it's called with the original value of the 'name' clause and expected to return a replacement, and if not, it's simply used as a direct replacement.</p>
<p>This allows for passing data through existing systems that attempt to have their own handling for thing but whose capabilities are now superceded by SQL::Abstract, and is primarily useful to provide access to experimental feature bundles such as SQL::Abstract::Plugin::ExtraClauses.</p>
<p>As an example of such a thing, given an appropriate DBIC setup (see &quot;examples/bangdbic.pl&quot;):</p>

<pre>  $s-&gt;storage-&gt;sqlmaker-&gt;plugin('+ExtraClauses')-&gt;plugin('+BangOverrides');
  my $rs2 = $s-&gt;resultset('Foo')-&gt;search({
    -op =&gt; [ '=', { -ident =&gt; 'outer.y' }, { -ident =&gt; 'me.x' } ]
  });
  # (SELECT me.x, me.y, me.z FROM foo me WHERE ( outer.y = me.x ))
  my $rs3 = $rs2-&gt;search({}, {
    '!from' =&gt; sub { my ($sqla, $from) = @_;
      my $base = $sqla-&gt;expand_expr({ -old_from =&gt; $from });
      return [ $base, -join =&gt; [ 'wub', on =&gt; [ 'me.z' =&gt; 'wub.z' ] ] ];
    }
  });
  # (SELECT me.x, me.y, me.z FROM foo me JOIN wub ON me.z = wub.z WHERE ( outer.y = me.x ))
  my $rs4 = $rs3-&gt;search({}, {
    '!with' =&gt; [ [ qw(wub x y z) ], $s-&gt;resultset('Bar')-&gt;as_query ],
  });
  # (WITH wub(x, y, z) AS (SELECT me.a, me.b, me.c FROM bar me) SELECT me.x, me.y, me.z FROM foo me JOIN wub ON me.z = wub.z WHERE ( outer.y = me.x ))
  my $rs5 = $rs-&gt;search({}, { select =&gt; [ { -coalesce =&gt; [ { -ident =&gt; 'x' }, { -value =&gt; 7 } ] } ] });
  # (SELECT -COALESCE( -IDENT( x ), -VALUE( 7 ) ) FROM foo me WHERE ( z = ? ))
  my $rs6 = $rs-&gt;search({}, { '!select' =&gt; [ { -coalesce =&gt; [ { -ident =&gt; 'x' }, { -value =&gt; 7 } ] } ] });
  # (SELECT COALESCE(x, ?) FROM foo me WHERE ( z = ? ))
</pre>
