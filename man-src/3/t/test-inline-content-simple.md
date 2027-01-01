---
title: "Test::Inline::Content::Simple(3)"
name: "test-inline-content-simple"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-inline-content-simple/"
description: "Test::Inline::Content::Simple – Simple templating Content Handler"
---

<p>Test::Inline::Content::Simple – Simple templating Content Handler</p> <h2>VERSION</h2>
<p>version 2.214</p> <h2>SYNOPSIS</h2>
<pre><code>  In your inline2test.tpl
  ----------------------
  #!/usr/bin/perl -w
  
  use strict;
  use Test::More [% plan %];
  $| = 1;
  
  
  
  [% tests %]
  
  
  
  1;</code></pre><h2>DESCRIPTION</h2>
<p>It is relatively common to want to customise the contents of the generated test files to set up custom environment things on an all-scripts basis, rather than file by file (using =begin SETUP blocks).</p>
<p>&quot;Test::Inline::Content::Simple&quot; lets you use a very simple Template Toolkit style template to define this information.</p>
<p>It contains only two tags, &quot;plan&quot; and &quot;tests&quot;.</p>
<p>The &quot;plan&quot; tag will be inserted as either &quot;tests =&quot; 123&gt; or 'no_plan'.</p>
<p>The &quot;tests&quot; tag will be replaced by the actual testing code.</p> <h2>METHODS</h2> <h3>new $filename</h3>
<p>Manually create a new &quot;Test::Inline::Content::Simple&quot; object. Takes as parameter a single filename which should contain the template code.</p>
<p>Returns a new &quot;Test::Inline::Content::Simple&quot; object, or &quot;undef&quot; on error.</p> <h3>template</h3>
<p>The &quot;template&quot; accessor returns the template content for the object</p> <h3>process $Inline, $Script</h3>
<p>The &quot;process&quot; method is unchanged from &quot;Test::Inline::Content&quot;.</p> <h2>SUPPORT</h2>
<p>See the main SUPPORT section.</p>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Test-Inline&gt; (or bug-Test-Inline@rt.cpan.org &lt;mailto:bug-Test-Inline@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
