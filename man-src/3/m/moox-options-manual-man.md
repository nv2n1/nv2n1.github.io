---
title: "MooX::Options::Manual::Man(3)"
name: "moox-options-manual-man"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-options-manual-man/"
description: "MooX::Options::Manual::Man – More documentation for the man option"
---

<p>MooX::Options::Manual::Man – More documentation for the man option</p> <h2>DESCRIPTION</h2>
<p>You can add more documentation for the man option. This is the long option.</p> <h2>SYNOPSIS</h2>
<pre><code>  myTool --man</code></pre><h2>PARAMETERS</h2> <h3>description</h3>
<p>The description of your tool.</p>

<pre>  use MooX::Options description =&gt; 'Description of your tools'
</pre> <h3>authors</h3>
<p>The list of authors of your tool.</p>

<pre>  use MooX::Options authors =&gt; 'Celogeek &lt;me@celogeek.com&gt;'
  use MooX::Options authors =&gt; ['Celogeek &lt;me@celogeek.com', 'Jens Rehsack']
</pre> <h3>synopsis</h3>
<p>You can define a full example in pod format. This will be placed in the synopsis section</p>

<pre>  use MooX::Options synopsis =&gt; '
    A example of my tools
      myTool --run
  '
</pre>
<p>This should not be very easy to do it this way, but you can also extract it from your own script :</p>

<pre>  use Moo;
  use Pod::POM;
  my $synopsis = &quot;&quot;;
  BEGIN {
      my $parser = Pod::POM-&gt;new;
      my $pom = $parser-&gt;parse(__FILE__) or die $parser-&gt;error();
      for my $head1 ($pom-&gt;head1) {
          if ($head1-&gt;title eq 'SYNOPSIS') {
              $synopsis = $head1-&gt;content;
              last;
          }
      }
  }
  use MooX::Options synopsis =&gt; $synopsis;
</pre> <h2>OPTIONS</h2> <h3>long_doc</h3>
<p>If a 'long_doc' parameter is present, it will replace the 'doc' or 'documentation' to generate a long doc for the man page.</p>

<pre>  option 'foo' =&gt; (
    is =&gt; 'ro',
    doc =&gt; 'bar',
    long_doc =&gt; 'this is a bar example that will appear in my man page',
  );
</pre>
<p>The 'long_doc' will be write in place of the pod documentation. All the rules of pod, is applied. For instance, to add a new paragraph, you need to let a empty line.</p>

<pre>  option 'foo' =&gt; (
    is =&gt; 'ro',
    doc =&gt; 'bar',
    long_doc =&gt; join(&quot;\n\n&quot;, &quot;first paragraph&quot;, &quot;second paragraph&quot;),
  );
</pre>
<p>See the perlpod for more explanation.</p> <h2>SEE ALSO</h2>
<p>MooX::Options</p> <h2>AUTHOR</h2>
<p>celogeek &lt;me@celogeek.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by celogeek &lt;me@celogeek.com&gt;.</p>
<p>This software is copyright (c) 2017 by Jens Rehsack.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
