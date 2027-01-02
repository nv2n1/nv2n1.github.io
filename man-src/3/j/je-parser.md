---
title: "JE::Parser(3)"
name: "je-parser"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je-parser/"
description: "JE::Parser – Framework for customising JE's parser"
---

<p>JE::Parser – Framework for customising JE's parser</p> <h2>SYNOPSIS</h2>
<pre><code>  use JE;
  use JE::Parser;
  $je = new JE;
  $p = new JE::Parser $je; # or: $p = $je-&gt;new_parser
  $p-&gt;delete_statement('for', 'while', 'do'); # disable loops
  $p-&gt;add_statement(try =&gt; \&amp;parser); # replace existing 'try' statement</code></pre><h2>DESCRIPTION</h2>
<p>This allows one to change the list of statement types that the parser looks for. For instance, one could disable loops for a mini-JavaScript, or add extensions to the language, such as the 'catch-if' clause of a &quot;try&quot; statement.</p>
<p>As yet, &quot;delete_statement&quot; works, but I've not finished designing the API for &quot;add_statement&quot;.</p>
<p>I might provide an API for extending expressions, if I can resolve the complications caused by the 'new' operator. If anyone else wants to have a go at it, be my guest. :-)</p> <h2>METHODS</h2>
<dl> 
<dt>$p = new JE::Parser</dt> 
<dd>Creates a new parser object.</dd> 
<dt>$p-&gt;add_statement($name, \&amp;parser);</dt> 
<dd>This adds a new statement (source element, to be precise) type to the list of statements types the parser supports. If a statement type called $name already exists, it will be replaced. Otherwise, the new statement type will be added to the top of the list. <p>($name ought to be optional; it should only be necessary if one wants to delete it afterwards or rearrange the list.)</p> <p>If the name of a statement type begins with a hyphen, it is only allowed at the 'program' level, not within compound statements. Function declarations use this. Maybe this convention is too unintuitive.... (Does anyone think I should change it? What should I change it too?)</p> <p>&amp;parser will need to parse code contained in $_ starting at &quot;pos()&quot;, then either return an object, list or coderef (see below) and set &quot;pos()&quot; to the position of the next token[1], or, if it could not parse anything, return undef and reset &quot;pos()&quot; to its initial value if it changed.</p> <p>[1] I.e., it is expected to move &quot;pos&quot; past any trailing whitespace.</p> <p>The return value of &amp;parser can be one of the following:</p> </dd>
</dl> <dl> 
<dt>1)</dt> 
<dd>An object with an &quot;eval&quot; method, that will execute the statement, and/or an &quot;init&quot; method, which will be called before the code runs.</dd> 
<dt>2)</dt> 
<dd><b>(Not yet</b> <b>supported!)</b> A coderef, which will be called when the code is executed.</dd> 
<dt>3)</dt> 
<dd><b>(Not yet</b> <b>supported.)</b> A hash-style list, the two keys being &quot;eval&quot; and &quot;init&quot; (corresponding to the methods under item 1) and the values being coderefs; i.e.:  <pre>  ( init =&gt; \&amp;init_sub, eval =&gt; \&amp;eval_sub )
    </pre> </dd>
</dl> <p>Maybe we need support for a JavaScript function to be called to handnle the statement.</p> <dl> 
<dt>$p-&gt;delete_statement(@names);</dt> 
<dd>Deletes the given statement types and returns $p.</dd> 
<dt>$p-&gt;statement_list</dt> 
<dd><b>(Not yet implemented.)</b> <p>Returns an array ref of the names of the various statement types. You can rearrange this list, but it is up to you to make sure you do not add to it any statement types that have not been added via &quot;add_statement&quot; (or were not there by default). The statement types in the list will be tried in order, except that items beginning with a hyphen always come before other items.</p> <p>The default list is &quot;qw/-function block empty if while with for switch try labelled var do continue break return throw expr/&quot;</p> </dd> 
<dt>$p-&gt;parse($code)</dt> 
<dd>Parses the $code and returns a parse tree (JE::Code object).</dd> 
<dt>$p-&gt;eval($code)</dt> 
<dd>Shorthand for $p-&gt;parse($code)-&gt;execute;</dd>
</dl> <h2>EXPORTS</h2>
<p>None by default. You may choose to export the following:</p> <h3>Exported Variables</h3>
<p>... blah blah blah ...</p> <h3>Exported Functions</h3>
<p>These all have &quot;()&quot; for their prototype, except for &quot;expected&quot; which has &quot;($)&quot;.</p>
<p>... blah blah blah ...</p> <h2>SYNTAX ERRORS</h2>
<p>(To be written)</p>

<pre>  expected 'aaaa'; # will be changed to 'Expected aaaa but found....'
  die \\&quot;You can't put a doodad after a frombiggle!&quot;; # complete message
  die 'aoenstuhoeanthu'; # big no-no (the error is propagated)
</pre> <h2>EXAMPLES</h2> <h3>Mini JavaScript</h3>
<p>This is an example of a mini JavaScript that does not allow loops or the creation of functions.</p>

<pre>  use JE;
  $j = new JE;
  $p = $j-&gt;new_parser;
  $p-&gt;delete_statement('for','while','do','-function');
</pre>
<p>Since function expressions could still create functions, we need to remove the Function prototype object. Someone might then try to put it back with &quot;Function = parseInt.constructor&quot;, so we'll overwrite Function with an undeletable read-only undefined property.</p>

<pre>  $j-&gt;prop({ name     =&gt; 'Function',
             value    =&gt; undef,
             readonly =&gt; 1,
             dontdel  =&gt; 1 });
</pre>
<p>Then, after this, we call &quot;$p-&gt;eval('...')&quot; to run JS code.</p> <h3>Perl-style for(LIST) loop</h3>
<p>Well, after writing this example, it seems to me this API is not sufficient....</p>
<p>This example doesn't actually work yet.</p>

<pre>  use JE;
  use JE::Parser qw'$s ident expr statement expected';
  
  $j = new JE;
  $p = $j-&gt;new_parser;
  $p-&gt;add_statement('for-list',
      sub {
          /\Gfor$s/cog or return;
          my $loopvar = ident or return;
          /\G$s\($s/cog or return;
          my @expressions;
          do {
              # This line doesn't actually work properly because
              # 'expr' will gobble up all the commas
              @expressions == push @expressions, expr
                  and return; # If nothing gets pushed on  to  the
                              # list,  we need to give the default
                              # 'for' handler a chance, instead of
                              # throwing an error.
          } while /\G$s,$s/cog;
          my $statement = statement or expected 'statement';
          return bless {
              var =&gt; $loopvar,
              expressions =&gt; \@expressions,
              statement =&gt; $statement
          }, 'Local::JEx::ForList';
      }
  );
  
  package Local::JEx::ForList;
  
  sub eval {
      my $self = shift;
      local $JE::Code::scope =
          bless [@$JE::Code::scope], 'JE::Scope';
          # I've got to come up with a better interface than this.
      my $obj = $JE::Code::global-&gt;eval('new Object');
      push @$JE::Code::scope, $obj;
      for (@{$self-&gt;{expressions}}) {
          $obj-&gt;{ $self-&gt;{loopvar} } = $_-&gt;eval;
          $self-&gt;{statement}-&gt;execute;
      }
  }
</pre> <h2>SEE ALSO</h2>
<p>JE and JE::Code.</p>
