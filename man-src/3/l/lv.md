---
title: "LV(3)"
name: "lv"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lv/"
description: "LV – LV ♥ lvalue"
---

<p>LV – LV ♥ lvalue</p> <h2>SYNOPSIS</h2>
<pre><code>   use LV qw( lvalue get set );
   
   my $xxx;
   sub xxx :lvalue {
      lvalue
         get { $xxx }
         set { $xxx = $_[0] }
   }
   
   xxx() = 42;
   say xxx();    # says 42</code></pre><h2>DESCRIPTION</h2>
<p>This module makes lvalue subroutines easy and practical to use. It's inspired by the lvalue module which is sadly problematic because of the existence of another module on CPAN called Lvalue. (They can get confused on file-systems that have case-insensitive file names.)</p>
<p>LV comes with three different implementations, based on Variable::Magic, Sentinel and &quot;tie&quot;; it will choose and use the best available one. You can force LV to pick a particular implementation using:</p>

<pre>   $ENV{PERL_LV_IMPLEMENTATION} = 'Magic'; # or 'Sentinel' or 'Tie'
</pre>
<p>The tie implementation is the slowest, but will work on Perl 5.6 with only core modules.</p> <h3>Functions</h3>
<dl> 
<dt>&quot;lvalue(%args)&quot;</dt> 
<dd>Creates the magic lvalue. This must be the last expression evaluated by the lvalue sub (and thus will be returned by the sub) but also must not be returned using an explicit &quot;return&quot; keyword (which would break its lvaluedness). <p>As a matter of style, you may like to omit the optional semicolon after calling this function, which will act as a reminder that no statement should follow this one.</p> <p>The arguments are &quot;get&quot; and &quot;set&quot;, which each take a coderef:</p>  <pre>   sub xxx :lvalue {
      lvalue(
         get =&gt; sub { $xxx },
         set =&gt; sub { $xxx = $_[0] },
      ); # semicolon
   }
    </pre> <p>Note that the &quot;set&quot; coderef gets passed the rvalue part as $_[0].</p> </dd> 
<dt>&quot;get { BLOCK }&quot;, &quot;set { BLOCK }&quot;</dt> 
<dd>Convenience functions for defining &quot;get&quot; and &quot;set&quot; arguments for &quot;lvalue&quot;:  <pre>   sub xxx :lvalue {
      lvalue
         get { $xxx }
         set { $xxx = $_[0] }
   }
    </pre> <p>As well as populating %args for &quot;lvalue&quot;, these functions also use Sub::Name (if it's installed) to ensure that the anonymous coderefs have sensible names for the purposes of stack traces, etc.</p> <p>These functions are not exported by default.</p> </dd> 
<dt>&quot;implementation()&quot;</dt> 
<dd>Can be used to determine the current backend. <p>Cannot be exported.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=LV&gt;.</p> <h2>SEE ALSO</h2>
<p>lvalue, Sentinel.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
