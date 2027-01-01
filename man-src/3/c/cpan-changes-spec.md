---
title: "CPAN::Changes::Spec(3)"
name: "cpan-changes-spec"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-changes-spec/"
description: "CPAN::Changes::Spec – Specification for CPAN Changes files"
---

<p>CPAN::Changes::Spec – Specification for CPAN Changes files</p> <h2>VERSION</h2>
<p>version 0.500005</p> <h2>SYNOPSIS</h2>
<pre><code>    Revision history for perl module Foo::Bar
    0.02 2009-07-17
     - Added more foo() tests
    0.01 2009-07-16
     - Initial release</code></pre><h2>DESCRIPTION</h2>
<p>It is intended as a guide for module authors to encourage them to write meaningful changelogs as well as provide a programmatic interface to reliably read and write Changes files.</p> <h2>DATA TYPES</h2> <h3>Version</h3>
<p>Versions should be formatted as described in &quot;Version-Formats&quot; in CPAN::Meta::Spec.</p> <h3>Date</h3>
<p>A date/time in the format specified by &lt;http://www.w3.org/TR/NOTE-datetime&gt; aka W3CDTF. <b>Note:</b> The &quot;T&quot; marker before the time portion is optional.</p>
<p>In order to satisfy release events not made to the public, or dates that are historically unknown, the following strings are also available:</p>
<ul> <li>Unknown Release Date</li> <li>Unknown</li> <li>Not Released</li> <li>Development Release</li> <li>Development</li> <li>Developer Release</li>
</ul> <h2>STRUCTURE</h2> <h3>Required Elements</h3>
<p>In its simplest form, the only required elements are a &quot;Version&quot;, a &quot;Date&quot; and the noted changes. Blank lines between the &quot;Version&quot; line and the first &quot;Change&quot; line are optional. Blank lines between &quot;Change&quot; lines are also optional.</p>

<pre>    &lt;Version&gt;(whitespace/non-&quot;word&quot; characters)&lt;Date&gt;
    (whitespace)&lt;Change&gt;
</pre>
<p><b>NOTE:</b> The characters between a &quot;Version&quot; and a &quot;Date&quot; must start with whitespace, but may subsequently contain any combination of whitespace and non-&quot;word&quot; characters. Example:</p>

<pre>    0.01 - 2013-12-11
</pre>
<p>&quot;Change&quot; lines have no specific format. Commonly, authors will use a dash &quot;-&quot; followed by a space to start a new change, and indent subsequent lines for multi-line changes. Example</p>

<pre>    - Simple Change
    - This is a very very very long
      change line
</pre>
<p>Although there is no limit on line length, authors generally wrap each line at 78 columns.</p> <h3>Optional Elements</h3>
<p><i>Release Note</i></p>
<p>Any text following the &quot;Date&quot; portion of the &quot;Version&quot; line will be considered the &quot;Release Note&quot;. Example:</p>

<pre>    0.01 2013-04-01 Codename: April Fool
      - First Release
</pre> <h3>Preamble</h3>
<p>Any amount of text before the first &quot;Version&quot; line will be considered part of the preamble. Most existing distributions include something along the lines of:</p>

<pre>    Revision history for perl module My::Module
</pre>
<p>Or</p>

<pre>    Revision history for perl distribution My-Distribution
</pre> <h3>Groups</h3>
<p>Changelog entries may be grouped under headings. Heading lines begin with an opening square bracket (&quot;[&quot;), and end with a matching square bracket (&quot;]&quot;). When parsing group headings, leading and trailing whitespace inside the brackets should be discarded.</p>

<pre>    (whitespace)[Grouping Name]
    (whitespace)&lt;Change&gt;
</pre>
<p>Since empty lines hold no special meaning, all &quot;Change&quot; lines will fall under the current group until a new group heading is found. Example:</p>

<pre>    [ First Group ]
    - First Change
    - Second Change; in first group
    [ Second Group ]
    - First Change; in second group
</pre> <h2>EXAMPLES</h2> <h3>Basic Example</h3>
<pre>    0.01 2009-07-16
     - Initial release
</pre> <h3>Example with a preamble</h3>
<pre>    Revision history for perl module Foo::Bar
    0.02 2009-07-17
     - Added more foo() tests
    0.01 2009-07-16
     - Initial release
</pre> <h3>Example with groups</h3>
<pre>    Revision history for perl module Foo::Bar
    0.03 2009-07-18
     [Important Security Information]
     - This release fixes critical bug RT #1234
     [Other Changes]
     - Added some feature
    0.02 2009-07-17
     - Added more foo() tests
    0.01 2009-07-16T19:20:30+01:00
     - Initial release
</pre> <h2>SEE ALSO</h2>
<ul> <li>CPAN::Changes</li> <li>Test::CPAN::Changes</li>
</ul> <h2>AUTHOR</h2>
<p>Brian Cassidy &lt;bricas@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2011-2013 by Brian Cassidy</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
