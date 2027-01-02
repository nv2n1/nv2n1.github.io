---
title: "SQL::Abstract::Reference(3)"
name: "sql-abstract-reference"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-abstract-reference/"
description: "SQL::Abstract::Reference – Reference documentation for SQL::Abstract"
---

<p>SQL::Abstract::Reference – Reference documentation for SQL::Abstract</p> <h2>TERMS</h2> <h3>Expression (expr)</h3>
<p>The DWIM structure that's passed to most methods by default is referred to as expression syntax. If you see a variable with &quot;expr&quot; in the name, or a comment before a code block saying &quot;# expr&quot;, this is what's being described.</p> <h3>Abstract Query Tree (aqt)</h3>
<p>The explicit structure that an expression is converted into before it's rendered into SQL is referred to as an abstract query tree. If you see a variable with &quot;aqt&quot; in the name, or a comment before a code block saying &quot;# aqt&quot;, this is what's being described.</p> <h3>SQL and Bind Values (query)</h3>
<p>The final result of SQL::Abstract rendering is generally an SQL statement plus bind values for passing to DBI, ala:</p>

<pre>  my ($sql, @bind) = $sqla-&gt;some_method(@args);
  my @hashes = @{$dbh-&gt;do($sql, { Slice =&gt; {} }, @bind)};
</pre>
<p>If you see a comment before a code block saying &quot;# query&quot;, the SQL + bind array is what's being described.</p> <h3>Expander</h3>
<p>An expander subroutine is written as:</p>

<pre>  sub {
    my ($sqla, $name, $value, $k) = @_;
    ...
    return $aqt;
  }
</pre>
<p>$name is the expr node type for node expanders, the op name for op expanders, and the clause name for clause expanders.</p>
<p>$value is the body of the thing being expanded</p>
<p>If an op expander is being called as the binary operator in a &quot;hashtriple&quot; expression, $k will be the hash key to be used as the left hand side identifier.</p>
<p>This can trivially be converted to an &quot;ident&quot; type AQT node with:</p>

<pre>  my $ident = $sqla-&gt;expand_expr({ -ident =&gt; $k });
</pre> <h3>Renderer</h3>
<p>A renderer subroutine looks like:</p>

<pre>  sub {
    my ($sqla, $type, $value) = @_;
    ...
    $sqla-&gt;join_query_parts($join, @parts);
  }
</pre>
<p>and can be registered on a per-type, per-op or per-clause basis.</p> <h2>AQT node types</h2>
<p>An AQT node consists of a hashref with a single key, whose name is &quot;-type&quot; where 'type' is the node type, and whose value is the data for the node.</p>
<p>The following is an explanation of the built-in AQT type renderers; additional renderers can be registered as part of the extension system.</p> <h3>literal</h3>
<pre>  # expr
  { -literal =&gt; [ 'SPANG(?, ?)', 1, 27 ] }
  # query
  SPANG(?, ?)
  [ 1, 27 ]
</pre> <h3>ident</h3>
<pre>  # expr
  { -ident =&gt; 'foo' }
  # query
  foo
  []
  # expr
  { -ident =&gt; [ 'foo', 'bar' ] }
  # query
  foo.bar
  []
</pre> <h3>bind</h3>
<pre>  # expr
  { -bind =&gt; [ 'colname', 'value' ] }
  # query
  ?
  [ 'value' ]
</pre> <h3>row</h3>
<pre>  # expr
  {
    -row =&gt; [ { -bind =&gt; [ 'r', 1 ] }, { -ident =&gt; [ 'clown', 'car' ] } ]
  }
  # query
  (?, clown.car)
  [ 1 ]
</pre> <h3>func</h3>
<pre>  # expr
  {
    -func =&gt; [ 'foo', { -ident =&gt; [ 'bar' ] }, { -bind =&gt; [ undef, 7 ] } ]
  }
  # query
  FOO(bar, ?)
  [ 7 ]
</pre> <h3>op</h3>
<p>Standard binop:</p>

<pre>  # expr
  { -op =&gt; [
      '=', { -ident =&gt; [ 'bomb', 'status' ] },
      { -value =&gt; 'unexploded' },
  ] }
  # query
  bomb.status = ?
  [ 'unexploded' ]
</pre>
<p>Prefix unop:</p>

<pre>  # expr
  { -op =&gt; [ '-', { -ident =&gt; 'foo' } ] }
  # query
  - foo
  []
</pre>
<p>Not as special case parenthesised unop:</p>

<pre>  # expr
  { -op =&gt; [ 'not', { -ident =&gt; 'explosive' } ] }
  # query
  (NOT explosive)
  []
</pre>
<p>Postfix unop: (is_null, is_not_null, asc, desc)</p>

<pre>  # expr
  { -op =&gt; [ 'is_null', { -ident =&gt; [ 'bobby' ] } ] }
  # query
  bobby IS NULL
  []
</pre>
<p>AND and OR:</p>

<pre>  # expr
  { -op =&gt;
      [ 'and', { -ident =&gt; 'x' }, { -ident =&gt; 'y' }, { -ident =&gt; 'z' } ]
  }
  # query
  ( x AND y AND z )
  []
</pre>
<p>IN (and NOT IN):</p>

<pre>  # expr
  { -op =&gt; [
      'in', { -ident =&gt; 'card' }, { -bind =&gt; [ 'card', 3 ] },
      { -bind =&gt; [ 'card', 'J' ] },
  ] }
  # query
  card IN ( ?, ? )
  [ 3, 'J' ]
</pre>
<p>BETWEEN (and NOT BETWEEN):</p>

<pre>  # expr
  { -op =&gt; [
      'between', { -ident =&gt; 'pints' }, { -bind =&gt; [ 'pints', 2 ] },
      { -bind =&gt; [ 'pints', 4 ] },
  ] }
  # query
  ( pints BETWEEN ? AND ? )
  [ 2, 4 ]
</pre>
<p>Comma (use -row for parens):</p>

<pre>  # expr
  { -op =&gt; [ ',', { -literal =&gt; [ 1 ] }, { -literal =&gt; [ 2 ] } ] }
  # query
  1, 2
  []
</pre> <h3>values</h3>
<pre>  # expr
  { -values =&gt;
      { -row =&gt; [ { -bind =&gt; [ undef, 1 ] }, { -bind =&gt; [ undef, 2 ] } ] }
  }
  # query
  VALUES (?, ?)
  [ 1, 2 ]
  # expr
  { -values =&gt; [
      { -row =&gt; [ { -literal =&gt; [ 1 ] }, { -literal =&gt; [ 2 ] } ] },
      { -row =&gt; [ { -literal =&gt; [ 3 ] }, { -literal =&gt; [ 4 ] } ] },
  ] }
  # query
  VALUES (1, 2), (3, 4)
  []
</pre> <h3>keyword</h3>
<pre>  # expr
  { -keyword =&gt; 'insert_into' }
  # query
  INSERT INTO
  []
</pre> <h3>statement types</h3>
<p>AQT node types are also provided for &quot;select&quot;, &quot;insert&quot;, &quot;update&quot; and &quot;delete&quot;. These types are handled by the clauses system as discussed later.</p> <h2>Expressions</h2> <h3>node expr</h3>
<p>The simplest expression is just an AQT node:</p>

<pre>  # expr
  { -ident =&gt; [ 'foo', 'bar' ] }
  # aqt
  { -ident =&gt; [ 'foo', 'bar' ] }
  # query
  foo.bar
  []
</pre>
<p>However, even in the case of an AQT node, the node value will be expanded if an expander has been registered for that node type:</p>

<pre>  # expr
  { -ident =&gt; 'foo.bar' }
  # aqt
  { -ident =&gt; [ 'foo', 'bar' ] }
  # query
  foo.bar
  []
</pre> <h3>identifier hashpair types</h3>
<p><i>hashtriple</i></p>

<pre>  # expr
  { id =&gt; { op =&gt; 'value' } }
  # aqt
  { -op =&gt;
      [ 'op', { -ident =&gt; [ 'id' ] }, { -bind =&gt; [ 'id', 'value' ] } ]
  }
  # query
  id OP ?
  [ 'value' ]
</pre>
<p>If the value is undef, attempts to convert equality and like ops to IS NULL, and inequality and not like to IS NOT NULL:</p>

<pre>  # expr
  { id =&gt; { '!=' =&gt; undef } }
  # aqt
  { -op =&gt; [ 'is_not_null', { -ident =&gt; [ 'id' ] } ] }
  # query
  id IS NOT NULL
  []
</pre>
<p><i>identifier hashpair w/simple value</i></p>
<p>Equivalent to a hashtriple with an op of '='.</p>

<pre>  # expr
  { id =&gt; 'value' }
  # aqt
  {
    -op =&gt; [ '=', { -ident =&gt; [ 'id' ] }, { -bind =&gt; [ 'id', 'value' ] } ]
  }
  # query
  id = ?
  [ 'value' ]
</pre>
<p>(an object value will also follow this code path)</p>
<p><i>identifier hashpair w/undef RHS</i></p>
<p>Converted to IS NULL :</p>

<pre>  # expr
  { id =&gt; undef }
  # aqt
  { -op =&gt; [ 'is_null', { -ident =&gt; [ 'id' ] } ] }
  # query
  id IS NULL
  []
</pre>
<p>(equivalent to the -is operator) :</p>

<pre>  # expr
  { id =&gt; { -is =&gt; undef } }
  # aqt
  { -op =&gt; [ 'is_null', { -ident =&gt; [ 'id' ] } ] }
  # query
  id IS NULL
  []
</pre>
<p><i>identifier hashpair w/literal RHS</i></p>
<p>Directly appended to the key, remember you need to provide an operator:</p>

<pre>  # expr
  { id =&gt; \&quot;= dont_try_this_at_home&quot; }
  # aqt
  { -literal =&gt; [ 'id = dont_try_this_at_home' ] }
  # query
  id = dont_try_this_at_home
  []
  # expr
  { id =&gt; \[
        &quot;= seriously(?, ?, ?, ?)&quot;,
        &quot;use&quot;,
        &quot;-ident&quot;,
        &quot;and&quot;,
        &quot;-func&quot;,
      ]
  }
  # aqt
  { -literal =&gt;
      [ 'id = seriously(?, ?, ?, ?)', 'use', -ident =&gt; 'and', '-func' ]
  }
  # query
  id = seriously(?, ?, ?, ?)
  [ 'use', -ident =&gt; 'and', '-func' ]
</pre>
<p>(you may absolutely use this when there's no built-in expression type for what you need and registering a custom one would be more hassle than it's worth, but, y'know, do try and avoid it)</p>
<p><i>identifier hashpair w/arrayref value</i></p>
<p>Becomes equivalent to a -or over an arrayref of hashrefs with the identifier as key and the member of the original arrayref as the value:</p>

<pre>  # expr
  { id =&gt; [ 3, 4, { '&gt;' =&gt; 12 } ] }
  # aqt
  { -op =&gt; [
      'or',
      { -op =&gt; [ '=', { -ident =&gt; [ 'id' ] }, { -bind =&gt; [ 'id', 3 ] } ] },
      { -op =&gt; [ '=', { -ident =&gt; [ 'id' ] }, { -bind =&gt; [ 'id', 4 ] } ] },
      {
        -op =&gt; [ '&gt;', { -ident =&gt; [ 'id' ] }, { -bind =&gt; [ 'id', 12 ] } ]
      },
  ] }
  # query
  ( id = ? OR id = ? OR id &gt; ? )
  [ 3, 4, 12 ]
  # expr
  { -or =&gt; [ { id =&gt; 3 }, { id =&gt; 4 }, { id =&gt; { '&gt;' =&gt; 12 } } ] }
  # aqt
  { -op =&gt; [
      'or',
      { -op =&gt; [ '=', { -ident =&gt; [ 'id' ] }, { -bind =&gt; [ 'id', 3 ] } ] },
      { -op =&gt; [ '=', { -ident =&gt; [ 'id' ] }, { -bind =&gt; [ 'id', 4 ] } ] },
      {
        -op =&gt; [ '&gt;', { -ident =&gt; [ 'id' ] }, { -bind =&gt; [ 'id', 12 ] } ]
      },
  ] }
  # query
  ( id = ? OR id = ? OR id &gt; ? )
  [ 3, 4, 12 ]
</pre>
<p>Special Case: If the first element of the arrayref is -or or -and, that's used as the top level logic op:</p>

<pre>  # expr
  { id =&gt; [ -and =&gt; { '&gt;' =&gt; 3 }, { '&lt;' =&gt; 6 } ] }
  # aqt
  { -op =&gt; [
      'and',
      { -op =&gt; [ '&gt;', { -ident =&gt; [ 'id' ] }, { -bind =&gt; [ 'id', 3 ] } ] },
      { -op =&gt; [ '&lt;', { -ident =&gt; [ 'id' ] }, { -bind =&gt; [ 'id', 6 ] } ] },
  ] }
  # query
  ( id &gt; ? AND id &lt; ? )
  [ 3, 6 ]
</pre>
<p><i>identifier hashpair w/hashref value</i></p>
<p>Becomes equivalent to a -and over an arrayref of hashtriples constructed with the identifier as the key and each key/value pair of the original hashref as the value:</p>

<pre>  # expr
  { id =&gt; { '&lt;' =&gt; 4, '&gt;' =&gt; 3 } }
  # aqt
  { -op =&gt; [
      'and',
      { -op =&gt; [ '&lt;', { -ident =&gt; [ 'id' ] }, { -bind =&gt; [ 'id', 4 ] } ] },
      { -op =&gt; [ '&gt;', { -ident =&gt; [ 'id' ] }, { -bind =&gt; [ 'id', 3 ] } ] },
  ] }
  # query
  ( id &lt; ? AND id &gt; ? )
  [ 4, 3 ]
</pre>
<p>is sugar for:</p>

<pre>  # expr
  { -and =&gt; [ { id =&gt; { '&lt;' =&gt; 4 } }, { id =&gt; { '&gt;' =&gt; 3 } } ] }
  # aqt
  { -op =&gt; [
      'and',
      { -op =&gt; [ '&lt;', { -ident =&gt; [ 'id' ] }, { -bind =&gt; [ 'id', 4 ] } ] },
      { -op =&gt; [ '&gt;', { -ident =&gt; [ 'id' ] }, { -bind =&gt; [ 'id', 3 ] } ] },
  ] }
  # query
  ( id &lt; ? AND id &gt; ? )
  [ 4, 3 ]
</pre> <h3>operator hashpair types</h3>
<p>A hashpair whose key begins with a -, or whose key consists entirely of nonword characters (thereby covering '=', '&gt;', pg json ops, etc.) is processed as an operator hashpair.</p>
<p><i>operator hashpair w/node type</i></p>
<p>If a node type expander is registered for the key, the hashpair is treated as a &quot;node expr&quot;.</p>
<p><i>operator hashpair w/registered op</i></p>
<p>If an expander is registered for the op name, that's run and the result returned:</p>

<pre>  # expr
  { -in =&gt; [ 'foo', 1, 2, 3 ] }
  # aqt
  { -op =&gt; [
      'in', { -ident =&gt; [ 'foo' ] }, { -bind =&gt; [ undef, 1 ] },
      { -bind =&gt; [ undef, 2 ] }, { -bind =&gt; [ undef, 3 ] },
  ] }
  # query
  foo IN ( ?, ?, ? )
  [ 1, 2, 3 ]
</pre>
<p><i>operator hashpair w/not prefix</i></p>
<p>If the op name starts -not_ this is stripped and turned into a -not wrapper around the result:</p>

<pre>  # expr
  { -not_ident =&gt; 'foo' }
  # aqt
  { -op =&gt; [ 'not', { -ident =&gt; [ 'foo' ] } ] }
  # query
  (NOT foo)
  []
</pre>
<p>is equivalent to:</p>

<pre>  # expr
  { -not =&gt; { -ident =&gt; 'foo' } }
  # aqt
  { -op =&gt; [ 'not', { -ident =&gt; [ 'foo' ] } ] }
  # query
  (NOT foo)
  []
</pre>
<p><i>operator hashpair with unknown op</i></p>
<p>If the &quot;unknown_unop_always_func&quot; option is set (which is recommended but defaults to off for backwards compatibility reasons), an unknown op expands into a &quot;-func&quot; node:</p>

<pre>  # expr
  { -count =&gt; { -ident =&gt; '*' } }
  # aqt
  { -func =&gt; [ 'count', { -ident =&gt; [ '*' ] } ] }
  # query
  COUNT(*)
  []
</pre>
<p>If not, an unknown op will expand into a &quot;-op&quot; node.</p> <h3>hashref expr</h3>
<p>A hashref with more than one pair becomes a &quot;-and&quot; over its hashpairs, i.e.</p>

<pre>  # expr
  { x =&gt; 1, y =&gt; 2 }
  # aqt
  { -op =&gt; [
      'and',
      { -op =&gt; [ '=', { -ident =&gt; [ 'x' ] }, { -bind =&gt; [ 'x', 1 ] } ] },
      { -op =&gt; [ '=', { -ident =&gt; [ 'y' ] }, { -bind =&gt; [ 'y', 2 ] } ] },
  ] }
  # query
  ( x = ? AND y = ? )
  [ 1, 2 ]
</pre>
<p>is short hand for:</p>

<pre>  # expr
  { -and =&gt; [ { x =&gt; 1 }, { y =&gt; 2 } ] }
  # aqt
  { -op =&gt; [
      'and',
      { -op =&gt; [ '=', { -ident =&gt; [ 'x' ] }, { -bind =&gt; [ 'x', 1 ] } ] },
      { -op =&gt; [ '=', { -ident =&gt; [ 'y' ] }, { -bind =&gt; [ 'y', 2 ] } ] },
  ] }
  # query
  ( x = ? AND y = ? )
  [ 1, 2 ]
</pre> <h3>arrayref expr</h3>
<p>An arrayref becomes a &quot;-or&quot; over its contents. Arrayrefs, hashrefs and literals are all expanded and added to the clauses of the &quot;-or&quot;. If the arrayref contains a scalar it's treated as the key of a hashpair and the next element as the value.</p>

<pre>  # expr
  [ { x =&gt; 1 }, [ { y =&gt; 2 }, { z =&gt; 3 } ], 'key', 'value', \&quot;lit()&quot; ]
  # aqt
  { -op =&gt; [
      'or',
      { -op =&gt; [ '=', { -ident =&gt; [ 'x' ] }, { -bind =&gt; [ 'x', 1 ] } ] },
      { -op =&gt; [
          'or', {
            -op =&gt; [ '=', { -ident =&gt; [ 'y' ] }, { -bind =&gt; [ 'y', 2 ] } ]
          }, {
            -op =&gt; [ '=', { -ident =&gt; [ 'z' ] }, { -bind =&gt; [ 'z', 3 ] } ]
          },
      ] }, { -op =&gt;
          [
            '=', { -ident =&gt; [ 'key' ] },
            { -bind =&gt; [ 'key', 'value' ] },
          ]
      },
      { -literal =&gt; [ 'lit()' ] },
  ] }
  # query
  ( x = ? OR ( y = ? OR z = ? ) OR key = ? OR lit() )
  [ 1, 2, 3, 'value' ]
</pre> <h2>Default Expanders</h2> <h3>bool</h3>
<p>Turns the old -bool syntax into the value expression, i.e.</p>

<pre>  # expr
  { -bool =&gt; { -ident =&gt; 'foo' } }
  # aqt
  { -ident =&gt; [ 'foo' ] }
  # query
  foo
  []
</pre>
<p>behaves the same way as the now-directly-supported</p>

<pre>  # expr
  { -ident =&gt; 'foo' }
  # aqt
  { -ident =&gt; [ 'foo' ] }
  # query
  foo
  []
</pre> <h3>row</h3>
<p>Expands the elements of the value arrayref:</p>

<pre>  # expr
  { -row =&gt; [ 1, { -ident =&gt; 'foo' }, 2, 3 ] }
  # aqt
  { -row =&gt; [
      { -bind =&gt; [ undef, 1 ] }, { -ident =&gt; [ 'foo' ] },
      { -bind =&gt; [ undef, 2 ] }, { -bind =&gt; [ undef, 3 ] },
  ] }
  # query
  (?, foo, ?, ?)
  [ 1, 2, 3 ]
</pre> <h3>op</h3>
<p>If an expander is registered for the op name, delegates to the expander; if not, expands the argument values:</p>

<pre>  # expr
  { -op =&gt; [ 'ident', 'foo.bar' ] }
  # aqt
  { -ident =&gt; [ 'foo', 'bar' ] }
  # query
  foo.bar
  []
  # expr
  { -op =&gt; [ '=', { -ident =&gt; 'foo' }, 3 ] }
  # aqt
  { -op =&gt; [ '=', { -ident =&gt; [ 'foo' ] }, { -bind =&gt; [ undef, 3 ] } ] }
  # query
  foo = ?
  [ 3 ]
</pre> <h3>func</h3>
<p>Expands the argument values:</p>

<pre>  # expr
  { -func =&gt; [ 'coalesce', { -ident =&gt; 'thing' }, 'fallback' ] }
  # aqt
  { -func =&gt; [
      'coalesce', { -ident =&gt; [ 'thing' ] },
      { -bind =&gt; [ undef, 'fallback' ] },
  ] }
  # query
  COALESCE(thing, ?)
  [ 'fallback' ]
</pre> <h3>values</h3>
<p>A hashref value is expanded as an expression:</p>

<pre>  # expr
  { -values =&gt; { -row =&gt; [ 1, 2 ] } }
  # aqt
  { -values =&gt; [
      { -row =&gt; [ { -bind =&gt; [ undef, 1 ] }, { -bind =&gt; [ undef, 2 ] } ] }
  ] }
  # query
  VALUES (?, ?)
  [ 1, 2 ]
</pre>
<p>An arrayref value's elements are either expressions or arrayrefs to be treated as rows:</p>

<pre>  # expr
  { -values =&gt; [ { -row =&gt; [ 1, 2 ] }, [ 3, 4 ] ] }
  # aqt
  { -values =&gt; [
      { -row =&gt; [ { -bind =&gt; [ undef, 1 ] }, { -bind =&gt; [ undef, 2 ] } ] },
      { -row =&gt; [ { -bind =&gt; [ undef, 3 ] }, { -bind =&gt; [ undef, 4 ] } ] },
  ] }
  # query
  VALUES (?, ?), (?, ?)
  [ 1, 2, 3, 4 ]
</pre> <h3>list</h3>
<p>Expects a value or an arrayref of values, expands them, and returns just the expanded aqt for a single entry or a comma operator for multiple:</p>

<pre>  # expr
  { -list =&gt; [ { -ident =&gt; 'foo' } ] }
  # aqt
  { -op =&gt; [ ',', { -ident =&gt; [ 'foo' ] } ] }
  # query
  foo
  []
  # expr
  { -list =&gt; [ { -ident =&gt; 'foo' }, { -ident =&gt; 'bar' } ] }
  # aqt
  { -op =&gt; [ ',', { -ident =&gt; [ 'foo' ] }, { -ident =&gt; [ 'bar' ] } ] }
  # query
  foo, bar
  []
</pre> <h3>between op</h3>
<p>The RHS of between must either be a pair of exprs/plain values, or a single literal expr:</p>

<pre>  # expr
  { -between =&gt; [ 'size', 3, { -ident =&gt; 'max_size' } ] }
  # aqt
  { -op =&gt; [
      'between', { -ident =&gt; [ 'size' ] }, { -bind =&gt; [ undef, 3 ] },
      { -ident =&gt; [ 'max_size' ] },
  ] }
  # query
  ( size BETWEEN ? AND max_size )
  [ 3 ]
  # expr
  { size =&gt; { -between =&gt; [ 3, { -ident =&gt; 'max_size' } ] } }
  # aqt
  { -op =&gt; [
      'between', { -ident =&gt; [ 'size' ] }, { -bind =&gt; [ 'size', 3 ] },
      { -ident =&gt; [ 'max_size' ] },
  ] }
  # query
  ( size BETWEEN ? AND max_size )
  [ 3 ]
  # expr
  { size =&gt; { -between =&gt; \&quot;3 AND 7&quot; } }
  # aqt
  { -op =&gt;
      [
        'between', { -ident =&gt; [ 'size' ] },
        { -literal =&gt; [ '3 AND 7' ] },
      ]
  }
  # query
  ( size BETWEEN 3 AND 7 )
  []
</pre>
<p>not_between is also expanded:</p>

<pre>  # expr
  { size =&gt; { -not_between =&gt; [ 3, 7 ] } }
  # aqt
  { -op =&gt; [
      'not_between', { -ident =&gt; [ 'size' ] },
      { -bind =&gt; [ 'size', 3 ] }, { -bind =&gt; [ 'size', 7 ] },
  ] }
  # query
  ( size NOT BETWEEN ? AND ? )
  [ 3, 7 ]
</pre> <h3>in op</h3>
<p>The RHS of in/not_in is either an expr/value or an arrayref of exprs/values:</p>

<pre>  # expr
  { foo =&gt; { -in =&gt; [ 1, 2 ] } }
  # aqt
  { -op =&gt; [
      'in', { -ident =&gt; [ 'foo' ] }, { -bind =&gt; [ 'foo', 1 ] },
      { -bind =&gt; [ 'foo', 2 ] },
  ] }
  # query
  foo IN ( ?, ? )
  [ 1, 2 ]
  # expr
  { bar =&gt; { -not_in =&gt; \&quot;(1, 2)&quot; } }
  # aqt
  { -op =&gt;
      [ 'not_in', { -ident =&gt; [ 'bar' ] }, { -literal =&gt; [ '1, 2' ] } ]
  }
  # query
  bar NOT IN ( 1, 2 )
  []
</pre>
<p>A non-trivial LHS is expanded with ident as the default rather than value:</p>

<pre>  # expr
  { -in =&gt; [
      { -row =&gt; [ 'x', 'y' ] }, { -row =&gt; [ 1, 2 ] },
      { -row =&gt; [ 3, 4 ] },
  ] }
  # aqt
  { -op =&gt; [
      'in', { -row =&gt; [ { -ident =&gt; [ 'x' ] }, { -ident =&gt; [ 'y' ] } ] },
      { -row =&gt; [ { -bind =&gt; [ undef, 1 ] }, { -bind =&gt; [ undef, 2 ] } ] },
      { -row =&gt; [ { -bind =&gt; [ undef, 3 ] }, { -bind =&gt; [ undef, 4 ] } ] },
  ] }
  # query
  (x, y) IN ( (?, ?), (?, ?) )
  [ 1, 2, 3, 4 ]
</pre> <h3>and/or ops</h3>
<p>expands the same way as a plain arrayref/hashref expression but with the logic type set to the op name.</p> <h3>is op</h3>
<p>Expands is and is_not to null checks, RHS value must be undef:</p>

<pre>  # expr
  { -is =&gt; [ 'foo', undef ] }
  # aqt
  { -op =&gt; [ 'is_null', { -ident =&gt; [ 'foo' ] } ] }
  # query
  foo IS NULL
  []
  # expr
  { bar =&gt; { -is_not =&gt; undef } }
  # aqt
  { -op =&gt; [ 'is_not_null', { -ident =&gt; [ 'bar' ] } ] }
  # query
  bar IS NOT NULL
  []
</pre> <h3>ident op</h3>
<p>Expands a string ident to an arrayref by splitting on the configured separator, almost always '.':</p>

<pre>  # expr
  { -ident =&gt; 'foo.bar' }
  # aqt
  { -ident =&gt; [ 'foo', 'bar' ] }
  # query
  foo.bar
  []
</pre> <h3>value op</h3>
<p>Expands to a bind node with the currently applicable column name if known:</p>

<pre>  # expr
  { foo =&gt; { '=' =&gt; { -value =&gt; 3 } } }
  # aqt
  { -op =&gt; [ '=', { -ident =&gt; [ 'foo' ] }, { -bind =&gt; [ 'foo', 3 ] } ] }
  # query
  foo = ?
  [ 3 ]
</pre> <h2>Query Types</h2> <h3>select</h3>
<p>A select node accepts select, from, where and order_by clauses.</p>
<p>The select clause is expanded as a list expression with a -ident default:</p>

<pre>  # expr
  { -select =&gt; { _ =&gt; [ 'foo', 'bar', { -count =&gt; 'baz' } ] } }
  # aqt
  { -select =&gt; { select =&gt; { -op =&gt; [
          ',', { -ident =&gt; [ 'foo' ] }, { -ident =&gt; [ 'bar' ] },
          { -func =&gt; [ 'count', { -ident =&gt; [ 'baz' ] } ] },
  ] } } }
  # query
  SELECT foo, bar, COUNT(baz)
  []
</pre>
<p>The from clause is expanded as a list expression with a -ident default:</p>

<pre>  # expr
  { -select =&gt; {
      from =&gt; [ 'schema1.table1', { -ident =&gt; [ 'schema2', 'table2' ] } ]
  } }
  # aqt
  { -select =&gt; { from =&gt; { -from_list =&gt; [
          { -ident =&gt; [ 'schema1', 'table1' ] },
          { -ident =&gt; [ 'schema2', 'table2' ] },
  ] } } }
  # query
  FROM schema1.table1, schema2.table2
  []
</pre>
<p>The where clause is expanded as a plain expression:</p>

<pre>  # expr
  { -select =&gt; { where =&gt; { foo =&gt; 3 } } }
  # aqt
  { -select =&gt; { where =&gt; {
        -op =&gt; [ '=', { -ident =&gt; [ 'foo' ] }, { -bind =&gt; [ 'foo', 3 ] } ]
  } } }
  # query
  WHERE foo = ?
  [ 3 ]
</pre>
<p>The order_by clause expands as a list expression at top level, but a hashref element may be either an expr or a hashpair with key -asc or -desc to indicate an order by direction:</p>

<pre>  # expr
  { -select =&gt;
      { order_by =&gt; [ 'foo', { -desc =&gt; 'bar' }, { -max =&gt; 'baz' } ] }
  }
  # aqt
  { -select =&gt; { order_by =&gt; { -op =&gt; [
          ',', { -ident =&gt; [ 'foo' ] }, {
            -op =&gt; [ ',', { -op =&gt; [ 'desc', { -ident =&gt; [ 'bar' ] } ] } ]
          }, { -func =&gt; [ 'max', { -ident =&gt; [ 'baz' ] } ] },
  ] } } }
  # query
  ORDER BY foo, bar DESC, MAX(baz)
  []
</pre> <h3></h3>
<p>An insert node accepts an into/target clause, a fields clause, a values/from clause, and a returning clause.</p>
<p>The target clause is expanded with an ident default.</p>
<p>The fields clause is expanded as a list expression if an arrayref, and otherwise passed through.</p>
<p>The from clause may either be an expr, a literal, an arrayref of column values, or a hashref mapping colum names to values.</p>
<p>The returning clause is expanded as a list expr with an ident default.</p>

<pre>  # expr
  { -insert =&gt; {
      into =&gt; 'foo',
      returning =&gt; 'id',
      values =&gt; { bar =&gt; 'yay', baz =&gt; 'argh' },
  } }
  # aqt
  { -insert =&gt; {
      fields =&gt;
        { -row =&gt; [ { -ident =&gt; [ 'bar' ] }, { -ident =&gt; [ 'baz' ] } ] },
      from =&gt; { -values =&gt; [ { -row =&gt; [
              { -bind =&gt; [ 'bar', 'yay' ] },
              { -bind =&gt; [ 'baz', 'argh' ] },
      ] } ] },
      returning =&gt; { -op =&gt; [ ',', { -ident =&gt; [ 'id' ] } ] },
      target =&gt; { -ident =&gt; [ 'foo' ] },
  } }
  # query
  INSERT INTO foo (bar, baz) VALUES (?, ?) RETURNING id
  [ 'yay', 'argh' ]
  # expr
  { -insert =&gt; {
      fields =&gt; [ 'bar', 'baz' ],
      from =&gt; { -select =&gt; { _ =&gt; [ 'bar', 'baz' ], from =&gt; 'other' } },
      into =&gt; 'foo',
  } }
  # aqt
  { -insert =&gt; {
      fields =&gt; { -row =&gt; [ { -op =&gt;
              [ ',', { -ident =&gt; [ 'bar' ] }, { -ident =&gt; [ 'baz' ] } ]
      } ] },
      from =&gt; { -select =&gt; {
          from =&gt; { -ident =&gt; [ 'other' ] },
          select =&gt; { -op =&gt;
              [ ',', { -ident =&gt; [ 'bar' ] }, { -ident =&gt; [ 'baz' ] } ]
          },
      } },
      target =&gt; { -ident =&gt; [ 'foo' ] },
  } }
  # query
  INSERT INTO foo (bar, baz) SELECT bar, baz FROM other
  []
</pre> <h3>update</h3>
<p>An update node accepts update/target (either may be used at expansion time), set, where, and returning clauses.</p>
<p>The target clause is expanded with an ident default.</p>
<p>The set clause (if not already a list expr) is expanded as a hashref where the keys are identifiers to be set and the values are exprs/values.</p>
<p>The where clauses is expanded as a normal expr.</p>
<p>The returning clause is expanded as a list expr with an ident default.</p>

<pre>  # expr
  { -update =&gt; {
      _ =&gt; 'foo',
      returning =&gt; [ 'id', 'baz' ],
      set =&gt; { bar =&gt; 3, baz =&gt; { baz =&gt; { '+' =&gt; 1 } } },
      where =&gt; { -not =&gt; { -ident =&gt; 'quux' } },
  } }
  # aqt
  { -update =&gt; {
      returning =&gt;
        {
          -op =&gt; [ ',', { -ident =&gt; [ 'id' ] }, { -ident =&gt; [ 'baz' ] } ]
        },
      set =&gt; { -op =&gt; [
          ',', { -op =&gt;
              [ '=', { -ident =&gt; [ 'bar' ] }, { -bind =&gt; [ 'bar', 3 ] } ]
          }, { -op =&gt; [
              '=', { -ident =&gt; [ 'baz' ] }, { -op =&gt; [
                  '+', { -ident =&gt; [ 'baz' ] },
                  { -bind =&gt; [ 'baz', 1 ] },
              ] },
          ] },
      ] },
      target =&gt; { -ident =&gt; [ 'foo' ] },
      where =&gt; { -op =&gt; [ 'not', { -ident =&gt; [ 'quux' ] } ] },
  } }
  # query
  UPDATE foo SET bar = ?, baz = baz + ? WHERE (NOT quux) RETURNING id, baz
  [ 3, 1 ]
</pre> <h3>delete</h3>
<p>delete accepts from/target, where, and returning clauses.</p>
<p>The target clause is expanded with an ident default.</p>
<p>The where clauses is expanded as a normal expr.</p>
<p>The returning clause is expanded as a list expr with an ident default.</p>

<pre>  # expr
  { -delete =&gt; {
      from =&gt; 'foo',
      returning =&gt; 'id',
      where =&gt; { bar =&gt; { '&lt;' =&gt; 10 } },
  } }
  # aqt
  { -delete =&gt; {
      returning =&gt; { -op =&gt; [ ',', { -ident =&gt; [ 'id' ] } ] },
      target =&gt; { -op =&gt; [ ',', { -ident =&gt; [ 'foo' ] } ] },
      where =&gt; { -op =&gt;
          [ '&lt;', { -ident =&gt; [ 'bar' ] }, { -bind =&gt; [ 'bar', 10 ] } ]
      },
  } }
  # query
  DELETE FROM foo WHERE bar &lt; ? RETURNING id
  [ 10 ]
</pre>
