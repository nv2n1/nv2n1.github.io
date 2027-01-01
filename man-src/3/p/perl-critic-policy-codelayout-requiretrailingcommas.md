---
title: "Perl::Critic::Policy::CodeLayout::RequireTrailingCommas(3)"
name: "perl-critic-policy-codelayout-requiretrailingcommas"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-codelayout-requiretrailingcommas/"
description: "Perl::Critic::Policy::CodeLayout::RequireTrailingCommas – Put a comma at the end of every multi-line list declaration, including the last one."
---

<p>Perl::Critic::Policy::CodeLayout::RequireTrailingCommas – Put a comma at the end of every multi-line list declaration, including the last one.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Conway suggests that all elements in a multi-line list should be separated by commas, including the last element. This makes it a little easier to re-order the list by cutting and pasting.</p>

<pre>    my @list = ($foo,
                $bar,
                $baz);  #not ok
    my @list = ($foo,
                $bar,
                $baz,); #ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>NOTES</h2>
<p>In the PPI parlance, a &quot;list&quot; is almost anything with parentheses. I've tried to make this Policy smart by targeting only &quot;lists&quot; that have at least one element and are being assigned to something. However, there may be some edge cases that I haven't covered. If you find one, send me a note.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
