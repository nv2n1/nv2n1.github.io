---
title: "Test::Inline::Content::Legacy(3)"
name: "test-inline-content-legacy"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-inline-content-legacy/"
description: "Test::Inline::Content::Legacy – Test::Inline 2 Content Handler for legacy functions"
---

<p>Test::Inline::Content::Legacy – Test::Inline 2 Content Handler for legacy functions</p> <h2>VERSION</h2>
<p>version 2.214</p> <h2>SYNOPSIS</h2>
<p>Custom script content generation using Test::Inline 2.000+ with a custom generator functions</p><pre><code>  my $header = "....";
  my $function = sub {
        my $Object = shift;
        my $Script = shift;
        return $header . $Script-&gt;merged_content;
  };
  
  my $Inline = Test::Inline-&gt;new(
        ...
        file_content =&gt; $function,
        );</code></pre><p>Migrating this same code to Test::Inline 2.100+ ContentHandler objects</p><pre><code>  my $header = "....";
  my $function = sub {
        my $Object = shift;
        my $Script = shift;
        return $header . $Script-&gt;merged_content;
  };
  
  my $ContentHandler = Test::Inline::Content::Legacy-&gt;new( $function );
  
  my $Inline = Test::Inline-&gt;new(
        ...
        ContentHandler =&gt; $ContentHandler,
        );</code></pre><h2>DESCRIPTION</h2>
<p>This class exists to provide a migration path for anyone using the custom script generators in Test::Inline via the &quot;file_content&quot; param.</p>
<p>The synopsis above pretty much says all you need to know.</p> <h2>METHODS</h2> <h3>new $CODE_ref</h3>
<p>The &quot;new&quot; constructor for &quot;Test::Inline::Content::Legacy&quot; takes a single parameter of a &quot;CODE&quot; reference, as you would have previously provided directly to &quot;file_content&quot;.</p>
<p>Returns a new &quot;Test::Inline::Content::Legacy&quot; object, or &quot;undef&quot; if not passed a &quot;CODE&quot; reference.</p> <h3>coderef</h3>
<p>The &quot;coderef&quot; accessor returns the &quot;CODE&quot; reference for the object</p> <h3>process $Inline $Script</h3>
<p>The &quot;process&quot; method works with the legacy function by passing the Test::Inline and Test::Inline::Script arguments straight through to the legacy function, and returning it's result as the return value.</p> <h2>SUPPORT</h2>
<p>See the main SUPPORT section.</p>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Test-Inline&gt; (or bug-Test-Inline@rt.cpan.org &lt;mailto:bug-Test-Inline@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
