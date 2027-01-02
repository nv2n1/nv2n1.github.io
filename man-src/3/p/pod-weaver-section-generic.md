---
title: "Pod::Weaver::Section::Generic(3)"
name: "pod-weaver-section-generic"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-weaver-section-generic/"
description: "Pod::Weaver::Section::Generic – a generic section, found by lifting sections"
---

<p>Pod::Weaver::Section::Generic – a generic section, found by lifting sections</p> <h2>VERSION</h2>
<p>version 4.020</p> <h2>OVERVIEW</h2>
<p>This section will find and include a located hunk of Pod. In general, it will find a &quot;=head1&quot; command with a content of the plugin's name.</p>
<p>In other words, if your configuration include:</p>

<pre>  [Generic]
  header = OVERVIEW
</pre>
<p>...then this weaver will look for &quot;=head1 OVERVIEW&quot; and include it at the appropriate location in your output.</p>
<p>Since you'll probably want to use Generic several times, and that will require giving each use a unique name, you can omit &quot;header&quot; if you provide a plugin name, and it will default to the plugin name. In other words, the configuration above could be specified just as:</p>

<pre>  [Generic / OVERVIEW]
</pre>
<p>If the &quot;required&quot; attribute is given, and true, then an exception will be raised if this section can't be found.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>required</h3>
<p>A boolean value specifying whether this section is required to be present or not. Defaults to false.</p>
<p>If it's enabled and the section can't be found an exception will be raised.</p> <h3>header</h3>
<p>The name of this section. Defaults to the plugin name.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
