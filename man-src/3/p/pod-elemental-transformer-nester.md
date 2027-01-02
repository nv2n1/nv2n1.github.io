---
title: "Pod::Elemental::Transformer::Nester(3)"
name: "pod-elemental-transformer-nester"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-elemental-transformer-nester/"
description: "Pod::Elemental::Transformer::Nester – group the document into sections"
---

<p>Pod::Elemental::Transformer::Nester – group the document into sections</p> <h2>VERSION</h2>
<p>version 0.103006</p> <h2>OVERVIEW</h2>
<p>The Nester transformer is meant to find potential container elements and make them into actual containers. It works by being told what elements may be made into containers and what subsequent elements they should allow to be stuffed into them.</p>
<p>For example, given the following nester:</p>

<pre>  use Pod::Elemental::Selectors qw(s_command s_flat);
  my $nester = Pod::Elemental::Transformer::Nester-&gt;new({
    top_selector      =&gt; s_command('head1'),
    content_selectors =&gt; [
      s_command([ qw(head2 head3 head4) ]),
      s_flat,
    ],
  });
</pre>
<p>..then when we apply the transformation:</p>

<pre>  $nester-&gt;transform_node($document);
</pre>
<p>...the nester will find all &quot;=head1&quot; elements in the top-level of the document. It will ensure that they are represented by objects that perform the Pod::Elemental::Node role, and then it will move all subsequent elements matching the &quot;content_selectors&quot; into the container.</p>
<p>So, if we start with this input:</p>

<pre>  =head1 Header
  =head2 Subheader
  Pod5::Ordinary &lt;some content&gt;
  =head1 New Header
</pre>
<p>The nester will convert its structure to look like this:</p>

<pre>  =head1 Header
    =head2 Subheader
    Pod5::Ordinary &lt;some content&gt;
  =head1 New Header
</pre>
<p>Once an element is reached that does not pass the content selectors, the nesting ceases until the next potential container.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>top_selector</h3>
<p>This attribute must be a coderef (presumably made from Pod::Elemental::Selectors) that will test elements in the transformed node and return true if the element is a potential new container.</p> <h3>content_selectors</h3>
<p>This attribute must be an arrayref of coderefs (again presumably made from Pod::Elemental::Selectors) that will test whether paragraphs subsequent to the top-level container may be moved under the container.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
