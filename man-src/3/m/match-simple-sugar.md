---
title: "match::simple::sugar(3)"
name: "match-simple-sugar"
section: "3"
letter: "m"
url: "/docs/linux/man/3-match-simple-sugar/"
description: "match::simple::sugar – a few extras for match::simple"
---

<p>match::simple::sugar – a few extras for match::simple</p> <h2>SYNOPSIS</h2>
<p>This module provides a "given"/"when" substitute for match::simple.</p><pre><code>   use match::simple::sugar;
   
   for ( $var ) {
      when 'foo',        then { ... };
      when 'bar', 'baz', then { ... };
      ...;  # otherwise
   }</code></pre><p>It also provides a function for numeric matching (because match::simple always assumes you want stringy matching if the right-hand-side is a defined non-reference value).</p><pre><code>   use match::simple::sugar;
   
   for ( $var ) {
      when numeric 0, then { ... };
      when numeric 1, then { ... };
      ...;  # otherwise
   }</code></pre><h2>DESCRIPTION</h2>
<p>This module exports three functions &quot;when&quot;, &quot;then&quot;, and &quot;numeric&quot;, and also re-exports &quot;match&quot; from match::simple.</p> <h3>&quot;when&quot; and &quot;then&quot;</h3>
<p>The &quot;when&quot; and &quot;then&quot; functions are intended to be used together, inside a &quot;for ( SCALAR ) { ... }&quot; block. The block acts as a topicalizer (it sets $_) and also a control-flow mechanism (&quot;when&quot; can use &quot;next&quot; to jump out of it). Any other use of &quot;when&quot; and &quot;then&quot; is unsupported.</p>
<p><i>&quot;when( @values, $then )&quot;</i><i></i></p>
<p>The &quot;when&quot; function accepts a list of values, followed by a special $then argument.</p>
<p>If $_ matches (according to the definition in match::simple) any of the values, then the $then argument will be executed, and &quot;when&quot; will use the Perl built-in &quot;next&quot; keyword to jump out of the surrounding &quot;for&quot; block.</p>
<p><i>&quot;then { ... }&quot;</i><i></i></p>
<p>The &quot;then&quot; function takes a block of code and returns an object suitable for use as &quot;when&quot;'s $then argument.</p>
<p>In the current implementation, the block of code should not inspect @_ or &quot;wantarray&quot;, and should not use the &quot;return&quot;, &quot;next&quot;, &quot;last&quot;, or &quot;redo&quot; keywords. (If you set any of the &quot;PERL_STRICT&quot;, &quot;EXTENDED_TESTING&quot;, &quot;AUTHOR_TESTING&quot;, or &quot;RELEASE_TESTING&quot; environment variables to true, then match::simple::sugar will <i>try</i> to enforce this! This is intended to catch faulty &quot;then&quot; blocks when running your test suite.)</p> <h3>&quot;numeric&quot;</h3>
<p>The &quot;numeric&quot; function accepts a number and returns a blessed object which has a &quot;MATCH&quot; method. The &quot;MATCH&quot; method returns true if it is called with a single defined non-referece scalar that is numerically equal to the original number passed to &quot;numeric&quot;. Example:</p>

<pre>   numeric( '5.0' )-&gt;MATCH( '5.000' );    # true
</pre>
<p>This is intended for use in cases like:</p>

<pre>   if ( match $var, numeric 1 ) {
      ...;
   }
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-match-simple/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>match::simple.</p>
<p>This module uses Exporter::Tiny.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p>
<p>This module is inspired by a talk I gave to Boston.PM &lt;https://boston-pm.github.io/&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2023 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
