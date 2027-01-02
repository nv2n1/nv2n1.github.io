---
title: "XML::TreePuller::CookBook::Patterns(3)"
name: "xml-treepuller-cookbook-patterns"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-treepuller-cookbook-patterns/"
description: "XML::TreePuller::CookBook::Patterns – Recipes for dealing with XML patterns"
---

<p>XML::TreePuller::CookBook::Patterns – Recipes for dealing with XML patterns</p> <h2>LISTS</h2>
<pre>  #!/usr/bin/env perl
  
  use strict;
  use warnings;
  use Data::Dumper;
  
  use XML::TreePuller;
  
  my $xml = &lt;&lt;EOF;
  &lt;array&gt;
        &lt;element&gt;zero&lt;/element&gt;
        &lt;element&gt;one&lt;/element&gt;
        &lt;element&gt;two&lt;/element&gt;  
  &lt;/array&gt;
  
  EOF
  
  my $root = XML::TreePuller-&gt;parse(string =&gt; $xml);
  my @array;
  
  map({ push(@array, $_-&gt;text) } $root-&gt;get_elements('element'));
  
  print join(' ', @array), &quot;\n&quot;;
</pre> <h2>HASHES</h2> <h3>With attributes</h3>
<pre>  #!/usr/bin/env perl
  
  use strict;
  use warnings;
  
  use XML::TreePuller;
  
  my $xml = &lt;&lt;EOF;
  &lt;hash&gt;
        &lt;entry key=&quot;0&quot;&gt;zero&lt;/entry&gt;
        &lt;entry key=&quot;1&quot;&gt;one&lt;/entry&gt;
        &lt;entry key=&quot;2&quot;&gt;two&lt;/entry&gt;
  &lt;/hash&gt;
  
  EOF
  
  my $root = XML::TreePuller-&gt;parse(string =&gt; $xml);
  my %hash;
  
  map({ $hash{$_-&gt;attribute('key')} = $_-&gt;text; } $root-&gt;get_elements('entry'));
  
  foreach (0..2) {
        print $hash{$_}, &quot;\n&quot;;  
  }
</pre> <h3>Without attributes</h3>
<pre>  #!/usr/bin/env perl
  
  use strict;
  use warnings;
  use Data::Dumper;
  
  use XML::TreePuller;
  
  my $xml = &lt;&lt;EOF;
  &lt;hash&gt;
    &lt;key&gt;0&lt;/key&gt;
    &lt;value&gt;zero&lt;/value&gt;
    &lt;key&gt;1&lt;/key&gt;
    &lt;value&gt;one&lt;/value&gt;
    &lt;key&gt;2&lt;/key&gt;
    &lt;value&gt;two&lt;/value&gt;
  &lt;/hash&gt;
  
  EOF
  
  my $root = XML::TreePuller-&gt;parse(string =&gt; $xml);
  my %hash;
  
  my @keys = $root-&gt;get_elements('key/');
  my @values = $root-&gt;get_elements('value/');
  
  map({ $hash{$_-&gt;text} = shift(@values)-&gt;text } @keys);
  
  foreach (0..2) {
        print $hash{$_}, &quot;\n&quot;;  
  }
</pre> <h2>COPYRIGHT</h2>
<p>All content is copyright Tyler Riddle; see the README for licensing terms.</p>
