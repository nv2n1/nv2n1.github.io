---
title: "Template::Provider::Encoding(3)"
name: "template-provider-encoding"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-provider-encoding/"
description: "Template::Provider::Encoding – Explicitly declare encodings of your templates"
---

<p>Template::Provider::Encoding – Explicitly declare encodings of your templates</p> <h2>SYNOPSIS</h2>
<pre><code>  use Template::Provider::Encoding;
  use Template::Stash::ForceUTF8;
  use Template;
  my $tt = Template-&gt;new(
      LOAD_TEMPLATES =&gt; [ Template::Provider::Encoding-&gt;new ],
      STASH =&gt; Template::Stash::ForceUTF8-&gt;new,
  );
  # Everything should be Unicode
  # (but you can pass UTF-8 bytes as well, thanks to Template::Stash::ForceUTF8)
  my $author = "\x{5bae}\x{5ddd}";
  # this will emit Unicode flagged string to STDOUT. You might
  # probably want to binmode(STDOUT, ":encoding($enccoding)")
  # before process() call
  $tt-&gt;process($template, { author =&gt; $author });
  # in your templates
  [% USE encoding 'utf-8' -%]
  My name is [% author %]. { ... whatever UTF-8 bytes }</code></pre><h2>DESCRIPTION</h2>
<p>Template::Provider::Encoding is a Template Provider subclass to decode template using its declaration. You have to declare encoding of the template in the head (1st line) of template using (fake) encoding TT plugin. Otherwise the template is handled as utf-8.</p>

<pre>  [% USE encoding 'utf-8' %]
  Here comes utf-8 strings with [% variable %].
</pre> <h2>DIFFERNCE WITH OTHER WAYS</h2> <h3>UNICODE option and BOM</h3>
<p>Recent TT allows &quot;UNICODE&quot; option to Template::Provider and by adding it Provider scans BOM (byte-order mark) to detect UTF-8/UTF-16 encoded template files. This module does basically the same thing in a different way, but IMHO adding BOM to template files is a little painful especially for non-programmers.</p> <h3>Template::Provider::Encode</h3>
<p>Template::Provider::Encode provides a very similar way to detect Template file encodings and output the template into various encodings.</p>
<p>This module doesn't touch output encoding of the template and instead it emits valid Unicode flagged string. I think the output encoding conversion should be done by other piece of code, especially in the framework.</p>
<p>This module doesn't require you to specify encoding in the code, nor doesn't <i>guess</i> encodings. Instead it forces you to put &quot;[% USE encoding 'foo-bar' %]&quot; in the top of template files, which is explicit and, I think, is a good convention.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Stash::ForceUTF8, Template::Provider::Encode</p>
