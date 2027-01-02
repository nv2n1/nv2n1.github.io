---
title: "Pod::Elemental::Transformer::Gatherer(3)"
name: "pod-elemental-transformer-gatherer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-elemental-transformer-gatherer/"
description: "Pod::Elemental::Transformer::Gatherer – gather related paragraphs under a shared header"
---

<p>Pod::Elemental::Transformer::Gatherer – gather related paragraphs under a shared header</p> <h2>VERSION</h2>
<p>version 0.103006</p> <h2>OVERVIEW</h2>
<p>Like the Nester transformer, this Gatherer produces structure and containment in a Pod document. Unlike that Nester, it does not find top-level elements, but instead produces them.</p>
<p>It looks for all elements matching the &quot;gather_selector&quot;. They are removed from the node. In the place of the first found element, the &quot;container&quot; node is placed into the transformed node, and all the gathered elements are made children of the container.</p>
<p>So, given this document:</p>

<pre>  Document
    =head1 Foo
    =over 4
    =item * xyzzy
    =item * abcdef
    =back
    =head1 Bar
    =over 4
    =item * 1234
    =item * 8765
    =back
</pre>
<p>...and this nester...</p>

<pre>  my $gatherer = Pod::Elemental::Transformer::Gatherer-&gt;new({
    gather_selector =&gt; s_command( [ qw(over item back) ] ),
    container       =&gt; Pod::Elemental::Element::Pod5::Command-&gt;new({
      command =&gt; 'head1',
      content =&gt; &quot;LISTS\n&quot;,
    }),
  });
</pre>
<p>Then this:</p>

<pre>  $nester-&gt;transform_node($document);
</pre>
<p>Will result in this document:</p>

<pre>  Document
    =head1 Foo
    =head1 LISTS
      =over 4
      =item * xyzzy
      =item * abcdef
      =back
      =over 4
      =item * 1234
      =item * 8765
      =back
    =head1 Bar
</pre> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>gather_selector</h3>
<p>This is a coderef (a predicate) used to find the paragraphs to gather up.</p> <h3>container</h3>
<p>This is a Pod::Elemental::Node that will be inserted into the node, containing all gathered elements.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
