---
title: "Metabase::Fact::Hash(3)"
name: "metabase-fact-hash"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metabase-fact-hash/"
description: "Metabase::Fact::Hash – fact subtype for simple hashes"
---

<p>Metabase::Fact::Hash – fact subtype for simple hashes</p> <h2>VERSION</h2>
<p>version 0.025</p> <h2>SYNOPSIS</h2>
<pre><code>  # defining the fact class
  package MyComment;
  use Metabase::Fact::Hash;
  our @ISA = qw/Metabase::Fact::Hash/;
  sub required_keys { qw/poster/ }
  sub optional_keys { qw/comment/ }
  sub content_metadata {
    my $self = shift;
    return {
      poster =&gt; [ '//str' =&gt; $self-&gt;content-&gt;{poster} ],
    };
  }
  sub validate_content {
    my $self = shift;
    $self-&gt;SUPER::validate_content; # required and optional keys
    # other analysis of values
  }</code></pre><p>...and then...</p><pre><code>  # using the fact class
  my $fact = MyFact-&gt;new(
    resource =&gt; 'RJBS/Metabase-Fact-0.001.tar.gz',
    content =&gt; {
      poster  =&gt; 'larry',
      comment =&gt; 'Metabase rocks!',
    }
  );
  $client-&gt;send_fact($fact);</code></pre><h2>DESCRIPTION</h2>
<p>Many (if not most) facts to be stored in a Metabase are just hashes of simple data. Metabase::Fact::Hash is a subclass of Metabase::Fact with most of the required Fact methods already implemented. If you write your class as a subclass of Metabase::Fact::Hash, you can store simple hashes in it.</p>
<p>You should implement &quot;required_keys&quot; and/or &quot;optional_keys&quot; as shown in the SYNOPSIS. The superclass &quot;valiate_content&quot; will ensure that required keys exist and that only required an optional keys exist. You may wish to subclass &quot;validate_content&quot; to validate the specific content of the hash given to the constructor.</p>
<p>You may wish to implement a &quot;content_metadata&quot; method to generate metadata about the hash contents.</p> <h2>ATTRIBUTES</h2> <h3>Arguments provided to new</h3>
<p><i>resource</i></p>
<p><b>required</b></p>
<p>The canonical resource (URI) the Fact relates to. For CPAN distributions, this would be a &quot;cpan:///distfile/&quot; URL. (See URI::cpan.)</p>
<p><i>content</i></p>
<p><b>required</b></p>
<p>A reference to the actual information associated with the fact. The exact form of the content is up to each Fact class to determine.</p> <h2>METHODS</h2>
<p>For information on the methods provided by this class, see Metabase::Fact.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature using the CPAN Request Tracker. Bugs can be submitted through the web interface at &lt;http://rt.cpan.org/Dist/Display.html?Queue=Metabase-Fact&gt;</p>
<p>When submitting a bug or request, please include a test file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>H.Merijn Brand &lt;hmbrand@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
