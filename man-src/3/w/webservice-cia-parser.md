---
title: "WebService::CIA::Parser(3)"
name: "webservice-cia-parser"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-cia-parser/"
description: "WebService::CIA::Parser – Parse pages from the CIA World Factbook"
---

<p>WebService::CIA::Parser – Parse pages from the CIA World Factbook</p> <h2>SYNOPSIS</h2>
<pre><code>  use WebService::CIA::Parser;
  my $parser = WebService::CIA::Parser-&gt;new;
  my $data = $parser-&gt;parse($string);</code></pre><h2>DESCRIPTION</h2>
<p>WebService::CIA::Parser takes a string of HTML and parses it. It will only give sensible output if the string is the HTML for a page whose URL matches &quot;https://www.cia.gov/library/publications/the-world-factbook/print/[a-z]{2}\.html&quot;</p>
<p>This parsing is somewhat fragile, since it assumes a certain page structure. It'll work just as long as the CIA don't choose to alter their pages.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Creates a new WebService::CIA::Parser object. It takes no arguments.</dd> 
<dt>&quot;parse($html)&quot;</dt> 
<dd>Parses a string of HTML take from the CIA World Factbook. It takes a single string as its argument and returns a hashref of fields and values. <p>The values are stripped of all HTML. &quot;&lt;br&gt;&quot; tags are replaced by newlines.</p> <p>It also creates four extra fields: &quot;URL&quot;, &quot;URL - Print&quot;, &quot;URL - Flag&quot;, and &quot;URL - Map&quot; which are the URLs of the country's Factbook page, the printable version of that page, a GIF map of the country, and a GIF flag of the country respectively.</p> </dd>
</dl> <h2>EXAMPLE</h2>
<pre>  use WebService::CIA::Parser;
  use LWP::Simple qw(get);
  $html = get(
    &quot;https://www.cia.gov/library/publications/the-world-factbook/print/uk.html&quot;
  );
  $parser = WebService::CIA::Parser-&gt;new;
  $data = $parser-&gt;parse($html);
  print $data-&gt;{&quot;Population&quot;};
</pre> <h2>AUTHOR</h2>
<p>Ian Malpass (ian-cpan@indecorous.com)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2007, Ian Malpass</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The CIA World Factbook's copyright information page (&lt;https://www.cia.gov/library/publications/the-world-factbook/docs/contributor_copyright.html&gt;) states:</p>

<pre>  The Factbook is in the public domain. Accordingly, it may be copied
  freely without permission of the Central Intelligence Agency (CIA).
</pre> <h2>SEE ALSO</h2>
<p>WebService::CIA</p>
