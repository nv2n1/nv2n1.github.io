---
title: "Metabase::Fact::String(3)"
name: "metabase-fact-string"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metabase-fact-string/"
description: "Metabase::Fact::String – fact subtype for simple strings"
---

<p>Metabase::Fact::String – fact subtype for simple strings</p> <h2>VERSION</h2>
<p>version 0.025</p> <h2>SYNOPSIS</h2>
<pre><code>  # defining the fact class
  package MyFact;
  use Metabase::Fact::String;
  our @ISA = qw/Metabase::Fact::String/;
  sub content_metadata {
    my $self = shift;
    return {
      'size' =&gt; [ '//num' =&gt; length $self-&gt;content ],
    };
  }
  sub validate_content {
    my $self = shift;
    $self-&gt;SUPER::validate_content;
    die __PACKAGE__ . " content length must be greater than zero\n"
      if length $self-&gt;content &lt; 0;
  }</code></pre><p>...and then...</p><pre><code>  # using the fact class
  my $fact = MyFact-&gt;new(
    resource =&gt; 'RJBS/Metabase-Fact-0.001.tar.gz',
    content  =&gt; "Hello World",
  );
  $client-&gt;send_fact($fact);</code></pre><h2>DESCRIPTION</h2>
<p>Base class for facts that are just strings of text. Strings must be characters, not bytes.</p>
<p>You may wish to implement a &quot;content_metadata&quot; method to generate metadata about the hash contents.</p>
<p>You should also implement a &quot;validate_content&quot; method to validate the structure of the hash you're given.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature using the CPAN Request Tracker. Bugs can be submitted through the web interface at &lt;http://rt.cpan.org/Dist/Display.html?Queue=Metabase-Fact&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>H.Merijn Brand &lt;hmbrand@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
