---
title: "Perinci::Object::Metadata(3)"
name: "perinci-object-metadata"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perinci-object-metadata/"
description: "Perinci::Object::Metadata – Base class for Perinci::Object metadata classes"
---

<p>Perinci::Object::Metadata – Base class for Perinci::Object metadata classes</p> <h2>VERSION</h2>
<p>This document describes version 0.311 of Perinci::Object::Metadata (from Perl distribution Perinci-Object), released on 2020-01-02.</p> <h2>METHODS</h2> <h3>new =&gt; obj</h3>
<p>Constructor.</p> <h3>v =&gt; float</h3>
<p>Get version.</p> <h3>as_struct =&gt; hash</h3>
<p>Get underlying data structure.</p> <h3>type =&gt; str</h3>
<p>Return type (e.g. &quot;function&quot;, &quot;package&quot;).</p> <h3>langprop([ \%opts, ]$prop[, $new_value])</h3>
<p>Get or set property value in the specified language (i.e., either in &quot;prop&quot; or &quot;prop.alt.lang.XXX&quot; properties).</p>
<p>Known options:</p>
<ul> <li>lang =&gt; STR <p>Defaults to metadata's &quot;default_lang&quot; (which in turns default to &quot;en_US&quot; if unspecified).</p> </li> <li>mark_different_lang =&gt; BOOL (defaults to 1) <p>If set to true, text with different language than the language requested will be marked, e.g. &quot;I love you&quot; requested in Indonesian language where the value for that language is unavailable will result in &quot;{en_US I love you}&quot; being returned.</p> </li>
</ul> <h3>name([ $new_value ]) =&gt; $value</h3>
<p>Get or set &quot;name&quot; property. Will call &quot;langprop()&quot;.</p> <h3>summary([ $new_value ]) =&gt; $value</h3>
<p>Get or set &quot;summary&quot; property. Will call &quot;langprop()&quot;.</p> <h3>description([ $new_value ]) =&gt; $value</h3>
<p>Get or set &quot;description&quot; property. Will call &quot;langprop()&quot;.</p> <h3>caption([ $new_value ]) =&gt; $value</h3>
<p>Get or set &quot;caption&quot; property. Will call &quot;langprop()&quot;.</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Perinci-Object&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Perinci-Object&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/perlancar/perl-Perinci-Object/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021, 2017, 2016, 2015, 2014, 2013, 2012, 2011 by perlancar@cpan.org.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
