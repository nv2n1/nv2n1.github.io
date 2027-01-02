---
title: "HTML::Widget::Manual::Developer(3)"
name: "html-widget-manual-developer"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-manual-developer/"
description: "HTML::Widget::Manual::Developer – information for developers"
---

<p>HTML::Widget::Manual::Developer – information for developers</p> <h2>perltidy</h2>
<p>Suggested &quot;&quot;perltidyrc&gt; settings, derived from Perl Best Practises.</p>

<pre>    -l=80   # Max line width
    -i=4    # Indent level is 4 cols
    -ci=4   # Continuation indent is 4 cols
    -vt=2   # Maximal vertical tightness
    -cti=0  # No extra indentation for closing brackets
    -pt=1   # Medium parenthesis tightness
    -bt=1   # Medium brace tightness
    -sbt=1  # Medium square bracket tightness
    -bbt=1  # Medium block brace tightness
    -nsfs   # No space before semicolons
    -nolq   # Don't outdent long quoted strings
    -wbb=&quot;% + - * / x != == &gt;= &lt;= =~ !~ &lt; &gt; | &amp; &gt;= &lt; = **= += *= &amp;= &lt;&lt;= &amp;&amp;= -= /= |= &gt;&gt;= ||= .= %= ^= x=&quot;
            # Break before all operators
    -sot    # Stack opening tokens
    -sct    # Stack closing tokens
</pre> <h2>AUTHOR</h2>
<p>Carl Franks &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
