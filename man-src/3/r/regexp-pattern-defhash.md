---
title: "Regexp::Pattern::DefHash(3)"
name: "regexp-pattern-defhash"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-pattern-defhash/"
description: "Regexp::Pattern::DefHash – Regexp patterns related to DefHash"
---

<p>Regexp::Pattern::DefHash – Regexp patterns related to DefHash</p> <h2>VERSION</h2>
<p>This document describes version 0.001 of Regexp::Pattern::DefHash (from Perl distribution Regexp-Pattern-DefHash), released on 2021-07-22.</p> <h2>SYNOPSIS</h2>
<pre><code> use Regexp::Pattern; # exports re()
 my $re = re("DefHash::attr");</code></pre><h2>DESCRIPTION</h2>
<p>Regexp::Pattern is a convention for organizing reusable regex patterns.</p> <h2>REGEXP PATTERNS</h2>
<ul> <li>attr <p>Tags: anchored, capturing</p> <p>Attribute key.</p> <p>Examples:</p> <p>Example #1.</p>  <pre> &quot;.attr&quot; =~ re(&quot;DefHash::attr&quot;);  # matches
    </pre> <p>Example #2.</p>  <pre> &quot;._attr&quot; =~ re(&quot;DefHash::attr&quot;);  # matches
    </pre> <p>Example #3.</p>  <pre> &quot;.attr1.subattr2&quot; =~ re(&quot;DefHash::attr&quot;);  # matches
    </pre> <p>Example #4.</p>  <pre> &quot;prop.attr1&quot; =~ re(&quot;DefHash::attr&quot;);  # matches
    </pre> <p>Example #5.</p>  <pre> &quot;_prop._attr1&quot; =~ re(&quot;DefHash::attr&quot;);  # matches
    </pre> <p>Example #6.</p>  <pre> &quot;Prop.attr1.subattr2.Subattr3&quot; =~ re(&quot;DefHash::attr&quot;);  # matches
    </pre> <p>Example #7.</p>  <pre> &quot;_prop.attr1&quot; =~ re(&quot;DefHash::attr&quot;);  # matches
    </pre> <p>Cannot start with digit (1).</p>  <pre> &quot;.0attr&quot; =~ re(&quot;DefHash::attr&quot;);  # DOESN'T MATCH
    </pre> <p>Cannot start with digit (2).</p>  <pre> &quot;prop.0attr&quot; =~ re(&quot;DefHash::attr&quot;);  # DOESN'T MATCH
    </pre> <p>Cannot start with digit (3).</p>  <pre> &quot;prop.attr.0subattr&quot; =~ re(&quot;DefHash::attr&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: dash (1).</p>  <pre> &quot;.attr-ibute&quot; =~ re(&quot;DefHash::attr&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: dash (2).</p>  <pre> &quot;prop-erty.attribute&quot; =~ re(&quot;DefHash::attr&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: dash (3).</p>  <pre> &quot;prop.attr-ibute&quot; =~ re(&quot;DefHash::attr&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: whitespace (1).</p>  <pre> &quot;property .attr&quot; =~ re(&quot;DefHash::attr&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: whitespace (2).</p>  <pre> &quot;property.attr &quot; =~ re(&quot;DefHash::attr&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: whitespace (3).</p>  <pre> &quot;.attr &quot; =~ re(&quot;DefHash::attr&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid syntax: dot only.</p>  <pre> &quot;.&quot; =~ re(&quot;DefHash::attr&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid syntax: double dot.</p>  <pre> &quot;..attr&quot; =~ re(&quot;DefHash::attr&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid syntax: dot without attr.</p>  <pre> &quot;attr.&quot; =~ re(&quot;DefHash::attr&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid syntax: dot without attr (2).</p>  <pre> &quot;attr..&quot; =~ re(&quot;DefHash::attr&quot;);  # DOESN'T MATCH
    </pre> <p>Empty.</p>  <pre> &quot;&quot; =~ re(&quot;DefHash::attr&quot;);  # DOESN'T MATCH
    </pre> <p>Property, not attribute.</p>  <pre> &quot;p&quot; =~ re(&quot;DefHash::attr&quot;);  # DOESN'T MATCH
    </pre> <p>Property, not attribute.</p>  <pre> &quot;_&quot; =~ re(&quot;DefHash::attr&quot;);  # DOESN'T MATCH
    </pre> </li> <li>attr_part <p>Tags: anchored</p> <p>Attribute part in attribute key.</p> <p>Examples:</p> <p>Empty.</p>  <pre> &quot;&quot; =~ re(&quot;DefHash::attr_part&quot;);  # DOESN'T MATCH
    </pre> <p>Example #2.</p>  <pre> &quot;p&quot; =~ re(&quot;DefHash::attr_part&quot;);  # matches
    </pre> <p>Example #3.</p>  <pre> &quot;p.q&quot; =~ re(&quot;DefHash::attr_part&quot;);  # matches
    </pre> <p>Dot prefix must not be included.</p>  <pre> &quot;.p&quot; =~ re(&quot;DefHash::attr_part&quot;);  # DOESN'T MATCH
    </pre> </li> <li>key <p>Tags: anchored, capturing</p> <p>Attribute key or property key.</p> <p>All keys in defhash must match this pattern.</p> <p>Examples:</p> <p>Example #1.</p>  <pre> &quot;p&quot; =~ re(&quot;DefHash::key&quot;);  # matches
    </pre> <p>Example #2.</p>  <pre> &quot;_&quot; =~ re(&quot;DefHash::key&quot;);  # matches
    </pre> <p>Example #3.</p>  <pre> &quot;prop&quot; =~ re(&quot;DefHash::key&quot;);  # matches
    </pre> <p>Example #4.</p>  <pre> &quot;Prop2&quot; =~ re(&quot;DefHash::key&quot;);  # matches
    </pre> <p>Example #5.</p>  <pre> &quot;prop_&quot; =~ re(&quot;DefHash::key&quot;);  # matches
    </pre> <p>Cannot start with digit.</p>  <pre> &quot;0prop&quot; =~ re(&quot;DefHash::key&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: dash.</p>  <pre> &quot;prop-erty&quot; =~ re(&quot;DefHash::key&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: whitespace.</p>  <pre> &quot;property &quot; =~ re(&quot;DefHash::key&quot;);  # DOESN'T MATCH
    </pre> <p>Example #9.</p>  <pre> &quot;.attr&quot; =~ re(&quot;DefHash::key&quot;);  # matches
    </pre> <p>Example #10.</p>  <pre> &quot;._attr&quot; =~ re(&quot;DefHash::key&quot;);  # matches
    </pre> <p>Example #11.</p>  <pre> &quot;.attr1.subattr2&quot; =~ re(&quot;DefHash::key&quot;);  # matches
    </pre> <p>Example #12.</p>  <pre> &quot;prop.attr1&quot; =~ re(&quot;DefHash::key&quot;);  # matches
    </pre> <p>Example #13.</p>  <pre> &quot;_prop._attr1&quot; =~ re(&quot;DefHash::key&quot;);  # matches
    </pre> <p>Example #14.</p>  <pre> &quot;Prop.attr1.subattr2.Subattr3&quot; =~ re(&quot;DefHash::key&quot;);  # matches
    </pre> <p>Example #15.</p>  <pre> &quot;_prop.attr1&quot; =~ re(&quot;DefHash::key&quot;);  # matches
    </pre> <p>Cannot start with digit (1).</p>  <pre> &quot;.0attr&quot; =~ re(&quot;DefHash::key&quot;);  # DOESN'T MATCH
    </pre> <p>Cannot start with digit (2).</p>  <pre> &quot;prop.0attr&quot; =~ re(&quot;DefHash::key&quot;);  # DOESN'T MATCH
    </pre> <p>Cannot start with digit (3).</p>  <pre> &quot;prop.attr.0subattr&quot; =~ re(&quot;DefHash::key&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: dash (1).</p>  <pre> &quot;.attr-ibute&quot; =~ re(&quot;DefHash::key&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: dash (2).</p>  <pre> &quot;prop-erty.attribute&quot; =~ re(&quot;DefHash::key&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: dash (3).</p>  <pre> &quot;prop.attr-ibute&quot; =~ re(&quot;DefHash::key&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: whitespace (1).</p>  <pre> &quot;property .attr&quot; =~ re(&quot;DefHash::key&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: whitespace (2).</p>  <pre> &quot;property.attr &quot; =~ re(&quot;DefHash::key&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: whitespace (3).</p>  <pre> &quot;.attr &quot; =~ re(&quot;DefHash::key&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid syntax: dot only.</p>  <pre> &quot;.&quot; =~ re(&quot;DefHash::key&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid syntax: double dot.</p>  <pre> &quot;..attr&quot; =~ re(&quot;DefHash::key&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid syntax: dot without attr.</p>  <pre> &quot;attr.&quot; =~ re(&quot;DefHash::key&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid syntax: dot without attr (2).</p>  <pre> &quot;attr..&quot; =~ re(&quot;DefHash::key&quot;);  # DOESN'T MATCH
    </pre> <p>Empty.</p>  <pre> &quot;&quot; =~ re(&quot;DefHash::key&quot;);  # DOESN'T MATCH
    </pre> </li> <li>prop <p>Tags: anchored</p> <p>Property key.</p> <p>Examples:</p> <p>Example #1.</p>  <pre> &quot;p&quot; =~ re(&quot;DefHash::prop&quot;);  # matches
    </pre> <p>Example #2.</p>  <pre> &quot;_&quot; =~ re(&quot;DefHash::prop&quot;);  # matches
    </pre> <p>Example #3.</p>  <pre> &quot;prop&quot; =~ re(&quot;DefHash::prop&quot;);  # matches
    </pre> <p>Example #4.</p>  <pre> &quot;Prop2&quot; =~ re(&quot;DefHash::prop&quot;);  # matches
    </pre> <p>Example #5.</p>  <pre> &quot;prop_&quot; =~ re(&quot;DefHash::prop&quot;);  # matches
    </pre> <p>Cannot start with digit.</p>  <pre> &quot;0prop&quot; =~ re(&quot;DefHash::prop&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: dash.</p>  <pre> &quot;prop-erty&quot; =~ re(&quot;DefHash::prop&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: whitespace.</p>  <pre> &quot;property &quot; =~ re(&quot;DefHash::prop&quot;);  # DOESN'T MATCH
    </pre> <p>Empty.</p>  <pre> &quot;&quot; =~ re(&quot;DefHash::prop&quot;);  # DOESN'T MATCH
    </pre> <p>Attribute, not property.</p>  <pre> &quot;prop.attr&quot; =~ re(&quot;DefHash::prop&quot;);  # DOESN'T MATCH
    </pre> <p>Attribute, not property.</p>  <pre> &quot;.attr&quot; =~ re(&quot;DefHash::prop&quot;);  # DOESN'T MATCH
    </pre> </li> <li>prop_or_attr <p>Tags: anchored, capturing</p> <p>Attribute key or property key.</p> <p>All keys in defhash must match this pattern.</p> <p>Examples:</p> <p>Example #1.</p>  <pre> &quot;p&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # matches
    </pre> <p>Example #2.</p>  <pre> &quot;_&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # matches
    </pre> <p>Example #3.</p>  <pre> &quot;prop&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # matches
    </pre> <p>Example #4.</p>  <pre> &quot;Prop2&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # matches
    </pre> <p>Example #5.</p>  <pre> &quot;prop_&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # matches
    </pre> <p>Cannot start with digit.</p>  <pre> &quot;0prop&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: dash.</p>  <pre> &quot;prop-erty&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: whitespace.</p>  <pre> &quot;property &quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # DOESN'T MATCH
    </pre> <p>Example #9.</p>  <pre> &quot;.attr&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # matches
    </pre> <p>Example #10.</p>  <pre> &quot;._attr&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # matches
    </pre> <p>Example #11.</p>  <pre> &quot;.attr1.subattr2&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # matches
    </pre> <p>Example #12.</p>  <pre> &quot;prop.attr1&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # matches
    </pre> <p>Example #13.</p>  <pre> &quot;_prop._attr1&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # matches
    </pre> <p>Example #14.</p>  <pre> &quot;Prop.attr1.subattr2.Subattr3&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # matches
    </pre> <p>Example #15.</p>  <pre> &quot;_prop.attr1&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # matches
    </pre> <p>Cannot start with digit (1).</p>  <pre> &quot;.0attr&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # DOESN'T MATCH
    </pre> <p>Cannot start with digit (2).</p>  <pre> &quot;prop.0attr&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # DOESN'T MATCH
    </pre> <p>Cannot start with digit (3).</p>  <pre> &quot;prop.attr.0subattr&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: dash (1).</p>  <pre> &quot;.attr-ibute&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: dash (2).</p>  <pre> &quot;prop-erty.attribute&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: dash (3).</p>  <pre> &quot;prop.attr-ibute&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: whitespace (1).</p>  <pre> &quot;property .attr&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: whitespace (2).</p>  <pre> &quot;property.attr &quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid character: whitespace (3).</p>  <pre> &quot;.attr &quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid syntax: dot only.</p>  <pre> &quot;.&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid syntax: double dot.</p>  <pre> &quot;..attr&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid syntax: dot without attr.</p>  <pre> &quot;attr.&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # DOESN'T MATCH
    </pre> <p>Invalid syntax: dot without attr (2).</p>  <pre> &quot;attr..&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # DOESN'T MATCH
    </pre> <p>Empty.</p>  <pre> &quot;&quot; =~ re(&quot;DefHash::prop_or_attr&quot;);  # DOESN'T MATCH
    </pre> </li>
</ul> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Regexp-Pattern-DefHash&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Regexp-Pattern-DefHash&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Regexp-Pattern-DefHash&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>SEE ALSO</h2>
<p>DefHash specification.</p>
<p>Regexp::Pattern</p>
<p>Some utilities related to Regexp::Pattern: App::RegexpPatternUtils, rpgrep from App::rpgrep.</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by perlancar@cpan.org.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
