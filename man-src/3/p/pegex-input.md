---
title: "Pegex::Input(3)"
name: "pegex-input"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pegex-input/"
description: "Pegex::Input – Pegex Parser Input Abstraction"
---

<p>Pegex::Input – Pegex Parser Input Abstraction</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pegex;
    use Pegex::Input;
    my $ast = pegex($foo_grammar)-&gt;parse(Pegex::Input-&gt;new(string =&gt; $foo_input));</code></pre><h2>DESCRIPTION</h2>
<p>Pegex::Parser parses input. The input can be a string, a string reference, a file path, or an open file handle. Pegex::Input is an abstraction over any type of input. It provides a uniform interface to the parser.</p> <h2>USAGE</h2>
<p>You call <b>new()</b> with two arguments, where the first argument is the input type:</p>

<pre>    Pegex::Input-&gt;new(file =&gt; 'file.txt')
</pre>
<p>The following input types are available:</p>
<dl> 
<dt>string</dt> 
<dd>Input is a string.</dd> 
<dt>stringref</dt> 
<dd>Input is a string reference. This may be desirable for really long strings.</dd> 
<dt>file</dt> 
<dd>Input is a file path name to be opened and read.</dd> 
<dt>handle</dt> 
<dd>Input is from a opened file handle, to be read.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010-2020. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
