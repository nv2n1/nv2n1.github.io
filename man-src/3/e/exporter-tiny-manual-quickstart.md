---
title: "Exporter::Tiny::Manual::QuickStart(3)"
name: "exporter-tiny-manual-quickstart"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exporter-tiny-manual-quickstart/"
description: "Exporter::Tiny::Manual::QuickStart – the quickest way to get up and running with Exporter::Tiny"
---

<p>Exporter::Tiny::Manual::QuickStart – the quickest way to get up and running with Exporter::Tiny</p> <h2>SYNOPSIS</h2>
<pre><code>   package MyUtils;
   
   use Exporter::Shiny qw( frobnicate );
   
   sub frobnicate {
      ...;   # your code here
   }
   
   1;</code></pre><p>Now people can use your module like this:</p><pre><code>   use MyUtils "frobnicate";
   
   frobnicate(42);</code></pre><p>Or like this:</p><pre><code>   use MyUtils "frobnicate" =&gt; { -as =&gt; "frob" };
   
   frob(42);</code></pre><h2>DESCRIPTION</h2>
<p>See the synopsis. Yes, it's that simple.</p> <h3>Next steps</h3>
<p><i>Default exports</i></p>
<p>Note that the module in the synopsis doesn't export anything by default. If people load &quot;MyUtils&quot; like this:</p>

<pre>   use MyUtils;
</pre>
<p>Then they haven't imported any functions. You can specify a default set of functions to be exported like this:</p>

<pre>   package MyUtils;
   
   use Exporter::Shiny qw( frobnicate );
   
   our @EXPORT = qw( frobnicate );
   
   sub frobnicate { ... }
   
   1;
</pre>
<p>Or, if you want to be a superstar rock god:</p>

<pre>   package MyUtils;
   
   use Exporter::Shiny our @EXPORT = qw( frobnicate );
   
   sub frobnicate { ... }
   
   1;
</pre>
<p><i>Tags</i></p>
<p>You can provide tags for people to use:</p>

<pre>   package MyUtils;
   
   use Exporter::Shiny qw( frobnicate red green blue );
   
   our %EXPORT_TAGS = (
      utils   =&gt; [qw/ frobnicate /],
      colours =&gt; [qw/ red green blue /],
   );
   
   sub frobnicate { ... }
   sub red        { ... }
   sub green      { ... }
   sub blue       { ... }
   
   1;
</pre>
<p>And people can now import your functions like this:</p>

<pre>   use MyUtils &quot;:colours&quot;;
</pre>
<p>Or this:</p>

<pre>   use MyUtils &quot;-colours&quot;;
</pre>
<p>Or take advantage of the fact that Perl magically quotes barewords preceded by a hyphen:</p>

<pre>   use MyUtils -colours;
</pre>
<p>Two tags are automatically defined for you: &quot;-default&quot; (which is just the same as @EXPORT) and &quot;-all&quot; (which is the union of @EXPORT and @EXPORT_OK). If you don't like them, then you can override them:</p>

<pre>   our %EXPORT_TAGS = (
      default =&gt; \@some_other_stuff,
      all     =&gt; \@more_stuff,
   );
</pre>
<p><i>Generators</i></p>
<p>Exporting normally just works by copying a sub from your package into your caller's package. But sometimes it's useful instead to generate a <i>custom</i> sub to insert into your caller's package. This is pretty easy to do.</p>

<pre>   package MyUtils;
   
   use Exporter::Shiny qw( frobnicate );
   
   sub _generate_frobnicate {
      my ( $me, $name, $args, $globals ) = @_;
      my $caller = $globals-&gt;{into};
      
      return sub {
          ...;  # your code here
      };
   }
   
   1;
</pre>
<p>The parameter $me here is a string containing the package name which is being imported from; $caller is the destination package; $name is the name of the sub (in this case &quot;frobnicate&quot;); and $args is a custom argument for this function. (By convention, $args is normally a hashref.)</p>

<pre>   # The hashref { foo =&gt; 42 } is $args above.
   #
   use MyUtils &quot;frobnicate&quot; =&gt; { foo =&gt; 42 };
</pre> <h3>Avoiding Exporter::Shiny</h3>
<p>Exporter::Shiny is a tiny shim around Exporter::Tiny. It should mostly do what you want, but you may sometimes prefer to use Exporter::Tiny directly.</p>
<p>The example in the synopsis could have been written as:</p>

<pre>   package MyUtils;
   
   use parent &quot;Exporter::Tiny&quot;;
   our @EXPORT_OK = qw( frobnicate );
   
   sub frobnicate {
      ...;   # your code here
   }
   
   1;
</pre>
<p>What Exporter::Shiny does is mostly just to set @EXPORT_OK for you and set up inheritance from the base class (Exporter::Tiny).</p>
<p>Exporter::Shiny also sets $INC{'MyUtils.pm'} for you, which in usually makes little difference, but is useful in some edge cases.</p> <h2>SEE ALSO</h2>
<p>&lt;https://exportertiny.github.io/&gt;.</p>
<p>Exporter::Shiny, Exporter::Tiny.</p>
<p>For more advanced information, see Exporter::Tiny::Manual::Exporting.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017, 2022-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
