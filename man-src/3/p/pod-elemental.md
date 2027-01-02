---
title: "Pod::Elemental(3)"
name: "pod-elemental"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-elemental/"
description: "Pod::Elemental – work with nestable Pod elements"
---

<p>Pod::Elemental – work with nestable Pod elements</p> <h2>VERSION</h2>
<p>version 0.103006</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::Elemental;
  use Pod::Elemental::Transformer::Pod5;
  my $document = Pod::Elemental-&gt;read_file('lib/Pod/Elemental.pm');
  Pod::Elemental::Transformer::Pod5-&gt;new-&gt;transform_node($document);
  print $document-&gt;as_debug_string, "\n"; # quick overview of doc structure
  print $document-&gt;as_pod_string, "\n";   # reproduce the document in Pod</code></pre><h2>DESCRIPTION</h2>
<p>Pod::Elemental is a system for treating a Pod (plain old documentation) documents as trees of elements. This model may be familiar from many other document systems, especially the HTML DOM. Pod::Elemental's document object model is much less sophisticated than the HTML DOM, but still makes a lot of document transformations easy.</p>
<p>In general, you'll want to read in a Pod document and then perform a number of prepackaged transformations on it. The most common of these will be the Pod5 transformation, which assumes that the basic meaning of Pod commands described in the Perl 5 documentation hold: &quot;=begin&quot;, &quot;=end&quot;, and &quot;=for&quot; commands mark regions of the document, leading whitespace marks a verbatim paragraph, and so on. The Pod5 transformer also eliminates the need to track elements representing vertical whitespace.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>event_reader</h3>
<p>The event reader (by default a new instance of Pod::Eventual::Simple is used to convert input into an event stream. In general, it should provide &quot;read_*&quot; methods that behave like Pod::Eventual::Simple.</p> <h3>objectifier</h3>
<p>The objectifier (by default a new Pod::Elemental::Objectifier) must provide an &quot;objectify_events&quot; method that converts Pod events into Pod::Elemental::Element objects.</p> <h3>document_class</h3>
<p>This is the class for documents created by reading pod.</p> <h2>METHODS</h2> <h3>read_handle</h3> <h3>read_file</h3> <h3>read_string</h3>
<p>These methods read the given input and return a Pod::Elemental::Document.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Christian Walde &lt;walde.christian@googlemail.com&gt;</li> <li>Justin Cook &lt;jcook@cray.com&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Philippe Bruhat (BooK) &lt;book@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
