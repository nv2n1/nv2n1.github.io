---
title: "Template::Stash::ForceUTF8(3)"
name: "template-stash-forceutf8"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-stash-forceutf8/"
description: "Template::Stash::ForceUTF8 – Force UTF-8 (Unicode) flag on stash variables"
---

<p>Template::Stash::ForceUTF8 – Force UTF-8 (Unicode) flag on stash variables</p> <h2>SYNOPSIS</h2>
<pre><code>  use Template::Stash::ForceUTF8;
  use Template;
  my $tt = Template-&gt;new(
      LOAD_TEMPLATES =&gt; [ Template::Provider::Encoding-&gt;new ],
      STASH =&gt; Template::Stash::ForceUTF8-&gt;new,
  );
  my $vars;
  $vars-&gt;{foo} = "\x{5bae}\x{5ddd}";         # Unicode flagged
  $vars-&gt;{bar} = "\xe5\xae\xae\xe5\xb7\x9d"; # UTF-8 bytes
  $tt-&gt;process($template, $vars); # this DWIMs</code></pre><h2>DESCRIPTION</h2>
<p>Template::Stash::ForceUTF8 is a Template::Stash that forces Unicode flag on stash variables. Best used with Template::Provider::Encoding.</p> <h2>SEE ALSO</h2>
<p>Template::Provider::Encoding</p>
