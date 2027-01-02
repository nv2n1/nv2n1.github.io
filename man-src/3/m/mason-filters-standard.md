---
title: "Mason::Filters::Standard(3)"
name: "mason-filters-standard"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-filters-standard/"
description: "Mason::Filters::Standard – Standard filters"
---

<p>Mason::Filters::Standard – Standard filters</p> <h2>DESCRIPTION</h2>
<p>These filters are automatically composed into Mason::Component.</p> <h2>FILTERS</h2>
<dl> 
<dt>Capture ($ref)</dt> 
<dd>Uses &quot;$m-&gt;capture&quot; to capture the content in <i></i><i>$ref</i><i></i> instead of outputting it.  <pre>    % $.Capture(\my $content) {{
      &lt;!-- this will end up in $content --&gt;
    % }}
    ... do something with $content
    </pre> </dd> 
<dt>CompCall ($path, @args...)</dt> 
<dd>Calls the component with <i>path</i> and <i></i><i>@args</i><i></i>, just as with &quot;$m-&gt;scomp&quot;, with an additional coderef argument &quot;yield&quot; that can be invoked to generate the content. Arguments passed to &quot;yield&quot; can be accessed inside the content via @_. This is the replacement for Mason 1's Components With Content &lt;http://search.cpan.org/perldoc?HTML::Mason::Devel#Component_Calls_with_Content&gt;.  <pre>  In index.mc:
    % $.CompCall ('list_items.mi', items =&gt; \@items) {{
    &lt;li&gt;&lt;% $_[0] %&gt;&lt;/li&gt;
    % }}
  In list_items.mi:
    &lt;%class&gt;
    has 'items';
    has 'yield';
    &lt;/%class&gt;
    % foreach my $item (@{$.items}) {
    &lt;% $.yield-&gt;($item) %&gt;
    % }
    </pre> </dd> 
<dt>NoBlankLines</dt> 
<dd>Remove lines with only whitespace from content. This  <pre>    % $.NoBlankLines {{
    hello
    world    
    % }}
    </pre> <p>yields</p>  <pre>    hello
    world
    </pre> </dd> 
<dt>Repeat ($count)</dt> 
<dd>Repeat the content block <i></i><i>$count</i><i></i> times. Note that the block is re-executed each time, which may result in different content.  <pre>    &lt;!-- Prints 1 to 5 --&gt;
    % my $i = 1;
    % $.Repeat(5) {{
       &lt;% $i++ %&gt;&lt;br&gt;
    % }}
    </pre> </dd> 
<dt>Tee ($ref)</dt> 
<dd>Uses &quot;$m-&gt;capture&quot; to capture the content in <i></i><i>$ref</i><i></i>, and also output it.  <pre>    % $.Tee(\my $content) {{
      &lt;!-- this will end up in $content and also be output --&gt;
    % }}
    ...
    &lt;!-- output content again down here --&gt;
    &lt;% $content %&gt;
    </pre> </dd> 
<dt>Trim</dt> 
<dd>Remove whitespace from the beginning and end of the content.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Mason::Manual::Filters, Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
