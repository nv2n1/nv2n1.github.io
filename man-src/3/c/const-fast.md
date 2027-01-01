---
title: "Const::Fast(3)"
name: "const-fast"
section: "3"
letter: "c"
url: "/docs/linux/man/3-const-fast/"
description: "Const::Fast – Facility for creating read-only scalars, arrays, and hashes"
---

<p>Const::Fast – Facility for creating read-only scalars, arrays, and hashes</p> <h2>VERSION</h2>
<p>version 0.014</p> <h2>SYNOPSIS</h2>
<pre><code> use Const::Fast;
 const my $foo =&gt; 'a scalar value';
 const my @bar =&gt; qw/a list value/;
 const my %buz =&gt; (a =&gt; 'hash', of =&gt; 'something');</code></pre><h2>SUBROUTINES/METHODS</h2> <h3>const $var, $value</h3> <h3>const @var, @value...</h3> <h3>const %var, %value...</h3>
<p>This the only function of this module and it is exported by default. It takes a scalar, array or hash lvalue as first argument, and a list of one or more values depending on the type of the first argument as the value for the variable. It will set the variable to that value and subsequently make it readonly. Arrays and hashes will be made deeply readonly.</p>
<p>Exporting is done using Sub::Exporter::Progressive. You may need to depend on Sub::Exporter explicitly if you need the latter's flexibility.</p> <h2>RATIONALE</h2>
<p>This module was written because I stumbled on some serious issues of Readonly that aren't easily fixable without breaking backwards compatibility in subtle ways. In particular Readonly's use of ties is a source of subtle bugs and bad performance. Instead, this module uses the builtin readonly feature of perl, making access to the variables just as fast as any normal variable without the weird side-effects of ties. Readonly can do the same for scalars when Readonly::XS is installed, but chooses not to do so in the most common case. This may change in the future if someone takes up maintenance of Readonly, and the two modules may be convergence if that happens.</p> <h2>CAVEATS</h2>
<p>Perl doesn't distinguish between restricted hashes and readonly hashes. This means that:</p>

<pre> use Const::Fast;
 const my %a =&gt; (foo =&gt; 1, bar =&gt; 2);
 say 1 unless $a{baz}
</pre>
<p>Will give the error &quot;Attempt to access disallowed key 'baz' in a restricted hash&quot;. You have to use &quot;exists $a{baz}&quot; instead. This is a limitation of perl that can hopefully be solved in the future.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The interface for this module was inspired by Eric Roode's Readonly. The implementation is inspired by doing everything the opposite way Readonly does it.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
