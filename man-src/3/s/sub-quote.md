---
title: "Sub::Quote(3)"
name: "sub-quote"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-quote/"
description: "Sub::Quote – Efficient generation of subroutines via string eval"
---

<p>Sub::Quote – Efficient generation of subroutines via string eval</p> <h2>SYNOPSIS</h2>
<pre><code> package Silly;
 use Sub::Quote qw(quote_sub unquote_sub quoted_from_sub);
 quote_sub 'Silly::kitty', q{ print "meow" };
 quote_sub 'Silly::doggy', q{ print "woof" };
 my $sound = 0;
 quote_sub 'Silly::dagron',
   q{ print ++$sound % 2 ? 'burninate' : 'roar' },
   { '$sound' =&gt; \$sound };</code></pre><p>And elsewhere:</p><pre><code> Silly-&gt;kitty;  # meow
 Silly-&gt;doggy;  # woof
 Silly-&gt;dagron; # burninate
 Silly-&gt;dagron; # roar
 Silly-&gt;dagron; # burninate</code></pre><h2>DESCRIPTION</h2>
<p>This package provides performant ways to generate subroutines from strings.</p> <h2>SUBROUTINES</h2> <h3>quote_sub</h3>
<pre> my $coderef = quote_sub 'Foo::bar', q{ print $x++ . &quot;\n&quot; }, { '$x' =&gt; \0 };
</pre>
<p>Arguments: ?$name, $code, ?\%captures, ?\%options</p>
<p>$name is the subroutine where the coderef will be installed.</p>
<p>$code is a string that will be turned into code.</p>
<p>&quot;\%captures&quot; is a hashref of variables that will be made available to the code. The keys should be the full name of the variable to be made available, including the sigil. The values should be references to the values. The variables will contain copies of the values. See the &quot;SYNOPSIS&quot;'s &quot;Silly::dagron&quot; for an example using captures.</p>
<p>Exported by default.</p>
<p><i>options</i></p>
<dl> 
<dt>&quot;no_install&quot;</dt> 
<dd><b>Boolean</b>. Set this option to not install the generated coderef into the passed subroutine name on undefer.</dd> 
<dt>&quot;no_defer&quot;</dt> 
<dd><b>Boolean</b>. Prevents a Sub::Defer wrapper from being generated for the quoted sub. If the sub will most likely be called at some point, setting this is a good idea. For a sub that will most likely be inlined, it is not recommended.</dd> 
<dt>&quot;package&quot;</dt> 
<dd>The package that the quoted sub will be evaluated in. If not specified, the package from sub calling &quot;quote_sub&quot; will be used.</dd> 
<dt>&quot;hints&quot;</dt> 
<dd>The value of $^H to use for the code being evaluated. This captures the settings of the strict pragma. If not specified, the value from the calling code will be used.</dd> 
<dt>&quot;warning_bits&quot;</dt> 
<dd>The value of &quot;${^WARNING_BITS}&quot; to use for the code being evaluated. This captures the warnings set. If not specified, the warnings from the calling code will be used.</dd> 
<dt>&quot;hintshash&quot;</dt> 
<dd>The value of &quot;%^H&quot; to use for the code being evaluated. This captures additional pragma settings. If not specified, the value from the calling code will be used if possible (on perl 5.10+).</dd> 
<dt>&quot;attributes&quot;</dt> 
<dd>The &quot;Subroutine Attributes&quot; in perlsub to apply to the sub generated. Should be specified as an array reference. The attributes will be applied to both the generated sub and the deferred wrapper, if one is used.</dd> 
<dt>&quot;file&quot;</dt> 
<dd>The apparent filename to use for the code being evaluated.</dd> 
<dt>&quot;line&quot;</dt> 
<dd>The apparent line number to use for the code being evaluated.</dd>
</dl> <h3>unquote_sub</h3>
<pre> my $coderef = unquote_sub $sub;
</pre>
<p>Forcibly replace subroutine with actual code.</p>
<p>If $sub is not a quoted sub, this is a no-op.</p>
<p>Exported by default.</p> <h3>quoted_from_sub</h3>
<pre> my $data = quoted_from_sub $sub;
 my ($name, $code, $captures, $compiled_sub) = @$data;
</pre>
<p>Returns original arguments to quote_sub, plus the compiled version if this sub has already been unquoted.</p>
<p>Note that $sub can be either the original quoted version or the compiled version for convenience.</p>
<p>Exported by default.</p> <h3>inlinify</h3>
<pre> my $prelude = capture_unroll '$captures', {
   '$x' =&gt; 1,
   '$y' =&gt; 2,
 }, 4;
 my $inlined_code = inlinify q{
   my ($x, $y) = @_;
   print $x + $y . &quot;\n&quot;;
 }, '$x, $y', $prelude;
</pre>
<p>Takes a string of code, a string of arguments, a string of code which acts as a &quot;prelude&quot;, and a <b>Boolean</b> representing whether or not to localize the arguments.</p> <h3>quotify</h3>
<pre> my $quoted_value = quotify $value;
</pre>
<p>Quotes a single (non-reference) scalar value for use in a code string. The result should reproduce the original value, including strings, undef, integers, and floating point numbers. The resulting floating point numbers (including infinites and not a number) should be precisely equal to the original, if possible. The exact format of the resulting number should not be relied on, as it may include hex floats or math expressions.</p> <h3>capture_unroll</h3>
<pre> my $prelude = capture_unroll '$captures', {
   '$x' =&gt; 1,
   '$y' =&gt; 2,
 }, 4;
</pre>
<p>Arguments: $from, \%captures, $indent</p>
<p>Generates a snippet of code which is suitable to be used as a prelude for &quot;inlinify&quot;. $from is a string will be used as a hashref in the resulting code. The keys of %captures are the names of the variables and the values are ignored. $indent is the number of spaces to indent the result by.</p> <h3>qsub</h3>
<pre> my $hash = {
  coderef =&gt; qsub q{ print &quot;hello&quot;; },
  other   =&gt; 5,
 };
</pre>
<p>Arguments: $code</p>
<p>Works exactly like &quot;quote_sub&quot;, but includes a prototype to only accept a single parameter. This makes it easier to include in hash structures or lists.</p>
<p>Exported by default.</p> <h3>sanitize_identifier</h3>
<pre> my $var_name = '$variable_for_' . sanitize_identifier('@name');
 quote_sub qq{ print \$${var_name} }, { $var_name =&gt; \$value };
</pre>
<p>Arguments: $identifier</p>
<p>Sanitizes a value so that it can be used in an identifier.</p> <h2>ENVIRONMENT</h2> <h3>SUB_QUOTE_DEBUG</h3>
<p>Causes code to be output to &quot;STDERR&quot; before being evaled. Several forms are supported:</p>
<dl> 
<dt>1</dt> 
<dd>All subs will be output.</dd> 
<dt>&quot;/foo/&quot;</dt> 
<dd>Subs will be output if their code matches the given regular expression.</dd> 
<dt>&quot;simple_identifier&quot;</dt> 
<dd>Any sub with the given name will be output.</dd> 
<dt>&quot;Full::identifier&quot;</dt> 
<dd>A sub matching the full name will be output.</dd> 
<dt>&quot;Package::Name::&quot;</dt> 
<dd>Any sub in the given package (including anonymous subs) will be output.</dd>
</dl> <h2>CAVEATS</h2>
<p>Much of this is just string-based code-generation, and as a result, a few caveats apply.</p> <h3>return</h3>
<p>Calling &quot;return&quot; from a quote_sub'ed sub will not likely do what you intend. Instead of returning from the code you defined in &quot;quote_sub&quot;, it will return from the overall function it is composited into.</p>
<p>So when you pass in:</p>

<pre>   quote_sub q{  return 1 if $condition; $morecode }
</pre>
<p>It might turn up in the intended context as follows:</p>

<pre>  sub foo {
    &lt;important code a&gt;
    do {
      return 1 if $condition;
      $morecode
    };
    &lt;important code b&gt;
  }
</pre>
<p>Which will obviously return from foo, when all you meant to do was return from the code context in quote_sub and proceed with running important code b.</p> <h3>pragmas</h3>
<p>&quot;Sub::Quote&quot; preserves the environment of the code creating the quoted subs. This includes the package, strict, warnings, and any other lexical pragmas. This is done by prefixing the code with a block that sets up a matching environment. When inlining &quot;Sub::Quote&quot; subs, care should be taken that user pragmas won't effect the rest of the code.</p> <h2>SUPPORT</h2>
<p>Users' IRC: #moose on irc.perl.org</p>
<p>Development and contribution IRC: #web-simple on irc.perl.org</p>
<p>Bugtracker: &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Sub-Quote&gt;</p>
<p>Git repository: &lt;git://github.com/moose/Sub-Quote.git&gt;</p>
<p>Git browser: &lt;https://github.com/moose/Sub-Quote&gt;</p> <h2>AUTHOR</h2>
<p>mst - Matt S. Trout (cpan:MSTROUT) &lt;mst@shadowcat.co.uk&gt;</p> <h2>CONTRIBUTORS</h2>
<p>frew - Arthur Axel &quot;fREW&quot; Schmidt (cpan:FREW) &lt;frioux@gmail.com&gt;</p>
<p>ribasushi - Peter Rabbitson (cpan:RIBASUSHI) &lt;ribasushi@cpan.org&gt;</p>
<p>Mithaldu - Christian Walde (cpan:MITHALDU) &lt;walde.christian@googlemail.com&gt;</p>
<p>tobyink - Toby Inkster (cpan:TOBYINK) &lt;tobyink@cpan.org&gt;</p>
<p>haarg - Graham Knop (cpan:HAARG) &lt;haarg@cpan.org&gt;</p>
<p>bluefeet - Aran Deltac (cpan:BLUEFEET) &lt;bluefeet@gmail.com&gt;</p>
<p>ether - Karen Etheridge (cpan:ETHER) &lt;ether@cpan.org&gt;</p>
<p>dolmen - Olivier Mengué (cpan:DOLMEN) &lt;dolmen@cpan.org&gt;</p>
<p>alexbio - Alessandro Ghedini (cpan:ALEXBIO) &lt;alexbio@cpan.org&gt;</p>
<p>getty - Torsten Raudssus (cpan:GETTY) &lt;torsten@raudss.us&gt;</p>
<p>arcanez - Justin Hunter (cpan:ARCANEZ) &lt;justin.d.hunter@gmail.com&gt;</p>
<p>kanashiro - Lucas Kanashiro (cpan:KANASHIRO) &lt;kanashiro.duarte@gmail.com&gt;</p>
<p>djerius - Diab Jerius (cpan:DJERIUS) &lt;djerius@cfa.harvard.edu&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2010-2016 the Sub::Quote &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This library is free software and may be distributed under the same terms as perl itself. See &lt;http://dev.perl.org/licenses/&gt;.</p>
