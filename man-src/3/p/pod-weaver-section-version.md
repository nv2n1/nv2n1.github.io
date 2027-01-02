---
title: "Pod::Weaver::Section::Version(3)"
name: "pod-weaver-section-version"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-weaver-section-version/"
description: "Pod::Weaver::Section::Version – add a VERSION pod section"
---

<p>Pod::Weaver::Section::Version – add a VERSION pod section</p> <h2>VERSION</h2>
<p>version 4.020</p> <h2>OVERVIEW</h2>
<p>This section plugin will produce a hunk of Pod meant to indicate the version of the document being viewed, like this:</p>

<pre>  =head1 VERSION
  version 1.234
</pre>
<p>It will do nothing if there is no &quot;version&quot; entry in the input.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>header</h3>
<p>The title of the header to be added. (default: &quot;VERSION&quot;)</p> <h3>format</h3>
<p>The string to use when generating the version string.</p>
<p>Default: version %v</p>
<p>The following variables are available:</p>
<ul> <li>v - the version</li> <li>V - the version, suffixed by &quot;-TRIAL&quot; if a trial release</li> <li>d - the CLDR format for DateTime</li> <li>n - a newline</li> <li>t - a tab</li> <li>s - a space</li> <li>r - the name of the dist, present only if you use Dist::Zilla to generate the POD!</li> <li>m - the name of the module, present only if PPI parsed the document and it contained a package declaration!</li> <li>T - special: at the beginning of the line, followed by any amount of whitespace, indicates that the line should only be included in trial releases; otherwise, results in a fatal error</li>
</ul>
<p>If multiple strings are supplied as an array ref, a line of POD is produced for each string. Each line will be separated by a newline. This is useful for splitting longer text across multiple lines in a &quot;weaver.ini&quot; file, for example:</p>

<pre>  ; weaver.ini
  [Version]
  format = version %v
  format =
  format = This module's version numbers follow the conventions described at
  format = L&lt;semver.org|http://semver.org/&gt;.
  format = %T
  format = %T This is a trial release!
</pre> <h3>is_verbatim</h3>
<p>A boolean value specifying whether the version paragraph should be verbatim or not.</p>
<p>Default: false</p> <h3>time_zone</h3>
<p>The timezone to use when using DateTime for the format.</p>
<p>Default: local</p> <h2>METHODS</h2> <h3>build_content</h3>
<pre>  my @pod_elements = $section-&gt;build_content(\%input);
</pre>
<p>This method is passed the same &quot;\%input&quot; that goes to the &quot;weave_section&quot; method, and should return a list of pod elements to insert.</p>
<p>In almost all cases, this method is used internally, but could be usefully overridden in a subclass.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
