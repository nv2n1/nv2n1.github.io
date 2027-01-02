---
title: "Config::MVP::Sequence(3)"
name: "config-mvp-sequence"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-mvp-sequence/"
description: "Config::MVP::Sequence – an ordered set of named configuration sections"
---

<p>Config::MVP::Sequence – an ordered set of named configuration sections</p> <h2>VERSION</h2>
<p>version 2.200013</p> <h2>DESCRIPTION</h2>
<p>A Config::MVP::Sequence is an ordered set of configuration sections, each of which has a name unique within the sequence.</p>
<p>For the most part, you can just consult Config::MVP to understand what this class is and how it's used.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>is_finalized</h3>
<p>This attribute is true if the sequence has been marked finalized, which will prevent any changes (via methods like &quot;add_section&quot; or &quot;delete_section&quot;). It can be set with the &quot;finalize&quot; method.</p> <h2>METHODS</h2> <h3>add_section</h3>
<pre>  $sequence-&gt;add_section($section);
</pre>
<p>This method adds the given section to the end of the sequence. If the sequence already contains a section with the same name as the new section, an exception will be raised.</p> <h3>delete_section</h3>
<pre>  my $deleted_section = $sequence-&gt;delete_section( $name );
</pre>
<p>This method removes a section from the sequence and returns the removed section. If no section existed, the method returns false.</p> <h3>section_named</h3>
<pre>  my $section = $sequence-&gt;section_named( $name );
</pre>
<p>This method returns the section with the given name, if one exists in the sequence. If no such section exists, the method returns false.</p> <h3>section_names</h3>
<pre>  my @names = $sequence-&gt;section_names;
</pre>
<p>This method returns a list of the names of the sections, in order.</p> <h3>sections</h3>
<pre>  my @sections = $sequence-&gt;sections;
</pre>
<p>This method returns the section objects, in order.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
