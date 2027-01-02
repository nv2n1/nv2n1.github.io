---
title: "SQL::Abstract::Tree(3)"
name: "sql-abstract-tree"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-abstract-tree/"
description: "SQL::Abstract::Tree – Represent SQL as an AST"
---

<p>SQL::Abstract::Tree – Represent SQL as an AST</p> <h2>SYNOPSIS</h2>
<pre><code> my $sqla_tree = SQL::Abstract::Tree-&gt;new({ profile =&gt; 'console' });
 print $sqla_tree-&gt;format('SELECT * FROM foo WHERE foo.a &gt; 2');
 # SELECT *
 #   FROM foo
 #   WHERE foo.a &gt; 2</code></pre><h2>METHODS</h2> <h3>new</h3>
<pre> my $sqla_tree = SQL::Abstract::Tree-&gt;new({ profile =&gt; 'console' });
 $args = {
   profile =&gt; 'console',      # predefined profile to use (default: 'none')
   fill_in_placeholders =&gt; 1, # true for placeholder population
   placeholder_surround =&gt;    # The strings that will be wrapped around
              [GREEN, RESET], # populated placeholders if the above is set
   indent_string =&gt; ' ',      # the string used when indenting
   indent_amount =&gt; 2,        # how many of above string to use for a single
                              # indent level
   newline       =&gt; &quot;\n&quot;,     # string for newline
   colormap      =&gt; {
     select =&gt; [RED, RESET], # a pair of strings defining what to surround
                             # the keyword with for colorization
     # ...
   },
   indentmap     =&gt; {
     select        =&gt; 0,     # A zero means that the keyword will start on
                             # a new line
     from          =&gt; 1,     # Any other positive integer means that after
     on            =&gt; 2,     # said newline it will get that many indents
     # ...
   },
 }
</pre>
<p>Returns a new SQL::Abstract::Tree object. All arguments are optional.</p>
<p><i>profiles</i></p>
<p>There are four predefined profiles, &quot;none&quot;, &quot;console&quot;, &quot;console_monochrome&quot;, and &quot;html&quot;. Typically a user will probably just use &quot;console&quot; or &quot;console_monochrome&quot;, but if something about a profile bothers you, merely use the profile and override the parts that you don't like.</p> <h3>format</h3>
<pre> $sqlat-&gt;format('SELECT * FROM bar WHERE x = ?', [1])
</pre>
<p>Takes $sql and &quot;\@bindargs&quot;.</p>
<p>Returns a formatting string based on the string passed in</p> <h3>parse</h3>
<pre> $sqlat-&gt;parse('SELECT * FROM bar WHERE x = ?')
</pre>
<p>Returns a &quot;tree&quot; representing passed in SQL. Please do not depend on the structure of the returned tree. It may be stable at some point, but not yet.</p> <h3>unparse</h3>
<pre> $sqlat-&gt;unparse($tree_structure, \@bindargs)
</pre>
<p>Transform &quot;tree&quot; into SQL, applying various transforms on the way.</p> <h3>format_keyword</h3>
<pre> $sqlat-&gt;format_keyword('SELECT')
</pre>
<p>Currently this just takes a keyword and puts the &quot;colormap&quot; stuff around it. Later on it may do more and allow for coderef based transforms.</p> <h3>pad_keyword</h3>
<pre> my ($before, $after) = @{$sqlat-&gt;pad_keyword('SELECT')};
</pre>
<p>Returns whitespace to be inserted around a keyword.</p> <h3>fill_in_placeholder</h3>
<pre> my $value = $sqlat-&gt;fill_in_placeholder(\@bindargs)
</pre>
<p>Removes last arg from passed arrayref and returns it, surrounded with the values in placeholder_surround, and then surrounded with single quotes.</p> <h3>indent</h3>
<p>Returns as many indent strings as indent amounts times the first argument.</p> <h2>ACCESSORS</h2> <h3>colormap</h3>
<p>See &quot;new&quot;</p> <h3>fill_in_placeholders</h3>
<p>See &quot;new&quot;</p> <h3>indent_amount</h3>
<p>See &quot;new&quot;</p> <h3>indent_string</h3>
<p>See &quot;new&quot;</p> <h3>indentmap</h3>
<p>See &quot;new&quot;</p> <h3>newline</h3>
<p>See &quot;new&quot;</p> <h3>placeholder_surround</h3>
<p>See &quot;new&quot;</p>
