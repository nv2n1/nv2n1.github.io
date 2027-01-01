---
title: "Eval::Closure(3)"
name: "eval-closure"
section: "3"
letter: "e"
url: "/docs/linux/man/3-eval-closure/"
description: "Eval::Closure – safely and cleanly create closures via string eval"
---

<p>Eval::Closure – safely and cleanly create closures via string eval</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  use Eval::Closure;
  my $code = eval_closure(
      source      =&gt; 'sub { $foo++ }',
      environment =&gt; {
          '$foo' =&gt; \1,
      },
  );
  warn $code-&gt;(); # 1
  warn $code-&gt;(); # 2
  my $code2 = eval_closure(
      source =&gt; 'sub { $code-&gt;() }',
  ); # dies, $code isn't in scope</code></pre><h2>DESCRIPTION</h2>
<p>String eval is often used for dynamic code generation. For instance, &quot;Moose&quot; uses it heavily, to generate inlined versions of accessors and constructors, which speeds code up at runtime by a significant amount. String eval is not without its issues however - it's difficult to control the scope it's used in (which determines which variables are in scope inside the eval), and it's easy to miss compilation errors, since eval catches them and sticks them in $@ instead.</p>
<p>This module attempts to solve these problems. It provides an &quot;eval_closure&quot; function, which evals a string in a clean environment, other than a fixed list of specified variables. Compilation errors are rethrown automatically.</p> <h2>FUNCTIONS</h2> <h3>eval_closure(%args)</h3>
<p>This function provides the main functionality of this module. It is exported by default. It takes a hash of parameters, with these keys being valid:</p>
<dl> 
<dt>source</dt> 
<dd>The string to be evaled. It should end by returning a code reference. It can access any variable declared in the &quot;environment&quot; parameter (and only those variables). It can be either a string, or an arrayref of lines (which will be joined with newlines to produce the string).</dd> 
<dt>environment</dt> 
<dd>The environment to provide to the eval. This should be a hashref, mapping variable names (including sigils) to references of the appropriate type. For instance, a valid value for environment would be &quot;{ '@foo' =&gt; [] }&quot; (which would allow the generated function to use an array named @foo). Generally, this is used to allow the generated function to access externally defined variables (so you would pass in a reference to a variable that already exists). <p>In perl 5.18 and greater, the environment hash can contain variables with a sigil of &quot;&amp;&quot;. This will create a lexical sub in the evaluated code (see &quot;The 'lexical_subs' feature&quot; in feature). Using a &quot;&amp;&quot; sigil on perl versions before lexical subs were available will throw an error.</p> </dd> 
<dt>alias</dt> 
<dd>If set to true, the coderef returned closes over the variables referenced in the environment hashref. (This feature requires Devel::LexAlias.) If set to false, the coderef closes over a <i>shallow copy</i> of the variables. <p>If this argument is omitted, Eval::Closure will currently assume false, but this assumption may change in a future version.</p> </dd> 
<dt>description</dt> 
<dd>This lets you provide a bit more information in backtraces. Normally, when a function that was generated through string eval is called, that stack frame will show up as &quot;(eval n)&quot;, where 'n' is a sequential identifier for every string eval that has happened so far in the program. Passing a &quot;description&quot; parameter lets you override that to something more useful (for instance, Moose overrides the description for accessors to something like &quot;accessor foo at MyClass.pm, line 123&quot;).</dd> 
<dt>line</dt> 
<dd>This lets you override the particular line number that appears in backtraces, much like the &quot;description&quot; option. The default is 1.</dd> 
<dt>terse_error</dt> 
<dd>Normally, this function appends the source code that failed to compile, and prepends some explanatory text. Setting this option to true suppresses that behavior so you get only the compilation error that Perl actually reported.</dd>
</dl> <h2>BUGS</h2>
<p>No known bugs.</p>
<p>Please report any bugs to GitHub Issues at &lt;https://github.com/doy/eval-closure/issues&gt;.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Class::MOP::Method::Accessor <p>This module is a factoring out of code that used to live here</p> </dd>
</dl> <h2>SUPPORT</h2>
<p>You can find this documentation for this module with the perldoc command.</p>

<pre>    perldoc Eval::Closure
</pre>
<p>You can also look for information at:</p>
<ul> <li>MetaCPAN <p>&lt;https://metacpan.org/release/Eval-Closure&gt;</p> </li> <li>Github <p>&lt;https://github.com/doy/eval-closure&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Eval-Closure&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Eval-Closure&gt;</p> </li>
</ul> <h2>NOTES</h2>
<p>Based on code from Class::MOP::Method::Accessor, by Stevan Little and the Moose Cabal.</p> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Jesse Luehrs.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
