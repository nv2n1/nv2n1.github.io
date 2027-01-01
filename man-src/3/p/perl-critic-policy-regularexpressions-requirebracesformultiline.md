---
title: "Perl::Critic::Policy::RegularExpressions::RequireBracesForMultiline(3)"
name: "perl-critic-policy-regularexpressions-requirebracesformultiline"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-regularexpressions-requirebracesformultiline/"
description: "Perl::Critic::Policy::RegularExpressions::RequireBracesForMultiline – Use \"{\" and \"}\" to delimit multi-line regexps."
---

<p>Perl::Critic::Policy::RegularExpressions::RequireBracesForMultiline – Use &quot;{&quot; and &quot;}&quot; to delimit multi-line regexps.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Long regular expressions are hard to read. A good practice is to use the &quot;x&quot; modifier and break the regex into multiple lines with comments explaining the parts. But, with the usual &quot;//&quot; delimiters, the beginning and end can be hard to match, especially in a &quot;s///&quot; regexp. Instead, try using &quot;{}&quot; characters to delimit your expressions.</p>
<p>Compare these:</p>

<pre>    s/
       &lt;a \s+ href=&quot;([^&quot;]+)&quot;&gt;
        (.*?)
       &lt;/a&gt;
     /link=$1, text=$2/xms;
</pre>
<p>vs.</p>

<pre>    s{
       &lt;a \s+ href=&quot;([^&quot;]+)&quot;&gt;
        (.*?)
       &lt;/a&gt;
     }
     {link=$1, text=$2}xms;
</pre>
<p>Is that an improvement? Marginally, but yes. The curly braces lead the eye better.</p> <h2>CONFIGURATION</h2>
<p>There is one option for this policy, &quot;allow_all_brackets&quot;. If this is true, then, in addition to allowing &quot;{}&quot;, the other matched pairs of &quot;()&quot;, &quot;[]&quot;, and &quot;&lt;&gt;&quot; are allowed.</p> <h2>CREDITS</h2>
<p>Initial development of this policy was supported by a grant from the Perl Foundation.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2023 Chris Dolan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module</p>
