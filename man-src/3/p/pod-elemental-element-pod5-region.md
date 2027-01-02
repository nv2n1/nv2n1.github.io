---
title: "Pod::Elemental::Element::Pod5::Region(3)"
name: "pod-elemental-element-pod5-region"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-elemental-element-pod5-region/"
description: "Pod::Elemental::Element::Pod5::Region – a region of Pod (this role likely to be removed)"
---

<p>Pod::Elemental::Element::Pod5::Region – a region of Pod (this role likely to be removed)</p> <h2>VERSION</h2>
<p>version 0.103006</p> <h2>OVERVIEW</h2>
<p>A Pod5::Region element represents a region marked by a &quot;=for&quot; command or a pair of &quot;=begin&quot; and &quot;=end&quot; commands. It may have content of its own as well as child paragraphs.</p>
<p>Its &quot;as_pod_string&quot; method will emit either a &quot;=begin/=end&quot;-enclosed string or a &quot;=for&quot; command, based on whichever is permissible.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>format_name</h3>
<p>This is the format to which the region was targeted.</p>
<p><b>Note!</b> The format name should <i>not</i> include the leading colon to indicate a pod paragraph. For that, see &quot;is_pod&quot;.</p> <h3>is_pod</h3>
<p>If true, this region contains pod (ordinary or verbatim) paragraphs, as opposed to data paragraphs. This will generally result from the document originating in a &quot;=begin&quot; block with a colon-prefixed target identifier:</p>

<pre>  =begin :html
    This is still a verbatim paragraph.
  =end :html
</pre> <h2>WARNING</h2>
<p>This class is somewhat sketchy and may be refactored somewhat in the future, specifically to refactor its similarities to Pod::Elemental::Element::Nested.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
