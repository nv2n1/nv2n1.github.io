---
title: "Mason::Manual::Cookbook(3)"
name: "mason-manual-cookbook"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-manual-cookbook/"
description: "Mason::Manual::Cookbook – Recipes for common Mason tasks"
---

<p>Mason::Manual::Cookbook – Recipes for common Mason tasks</p> <h2>RECIPES</h2> <h3>HTML list formed from array</h3>
<pre>    &lt;ul&gt; 
    % foreach $item (@list) { 
      &lt;li&gt;&lt;% $item %&gt;&lt;/li&gt; 
    % } 
    &lt;/ul&gt;
</pre> <h3>HTML table formed from list of objects</h3>
<pre>    &lt;table&gt;
      &lt;tr&gt;&lt;th&gt;Foo&lt;/th&gt;&lt;th&gt;Bar&lt;/th&gt;&lt;th&gt;Baz&lt;/th&gt;&lt;/tr&gt;
    % foreach my $obj (@objects) {
      &lt;tr&gt;
        &lt;td&gt;&lt;% $obj-&gt;foo %&gt;&lt;/td&gt;
        &lt;td&gt;&lt;% $obj-&gt;bar %&gt;&lt;/td&gt;
        &lt;td&gt;&lt;% $obj-&gt;baz %&gt;&lt;/td&gt;
      &lt;/tr&gt;
    % }
    &lt;/table&gt;
</pre> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
