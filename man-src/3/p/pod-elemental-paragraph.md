---
title: "Pod::Elemental::Paragraph(3)"
name: "pod-elemental-paragraph"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-elemental-paragraph/"
description: "Pod::Elemental::Paragraph – a paragraph in a Pod document"
---

<p>Pod::Elemental::Paragraph – a paragraph in a Pod document</p> <h2>VERSION</h2>
<p>version 0.103006</p> <h2>OVERVIEW</h2>
<p>This is probably the most important role in the Pod-Elemental distribution. Classes including this role represent paragraphs in a Pod document. The paragraph is the fundamental unit of dividing up Pod documents, so this is a often-included role.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>content</h3>
<p>This is the textual content of the element, as in a Pod::Eventual event. In other words, this Pod:</p>

<pre>  =head2 content
</pre>
<p>has a content of &quot;content\n&quot;</p> <h3>start_line</h3>
<p>This attribute, which may or may not be set, indicates the line in the source document where the element began.</p> <h2>METHODS</h2> <h3>as_pod_string</h3>
<p>This returns the element as a string, suitable for turning elements back into a document. Some elements, like a &quot;=over&quot; command, will stringify to include extra content like a &quot;=back&quot; command. In the case of elements with children, this method will include the stringified children as well.</p> <h3>as_debug_string</h3>
<p>This method returns a string, like &quot;as_string&quot;, but is meant for getting an overview of the document structure, and is not suitable for reproducing a document. Its exact output is likely to change over time.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
