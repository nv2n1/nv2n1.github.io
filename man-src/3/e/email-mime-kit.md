---
title: "Email::MIME::Kit(3)"
name: "email-mime-kit"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-mime-kit/"
description: "Email::MIME::Kit – build messages from templates"
---

<p>Email::MIME::Kit – build messages from templates</p> <h2>VERSION</h2>
<p>version 3.000008</p> <h2>SYNOPSIS</h2>
<pre><code>  use Email::MIME::Kit;
  my $kit = Email::MIME::Kit-&gt;new({ source =&gt; 'mkits/sample.mkit' });
  my $email = $kit-&gt;assemble({
    account           =&gt; $new_signup,
    verification_code =&gt; $token,
    ... and any other template vars ...
  });
  $transport-&gt;send($email, { ... });</code></pre><h2>DESCRIPTION</h2>
<p>Email::MIME::Kit is a templating system for email messages. Instead of trying to be yet another templating system for chunks of text, it makes it easy to build complete email messages.</p>
<p>It handles the construction of multipart messages, text and HTML alternatives, attachments, interpart linking, string encoding, and parameter validation.</p>
<p>Although nearly every part of Email::MIME::Kit is a replaceable component, the stock configuration is probably enough for most use. A message kit will be stored as a directory that might look like this:</p>

<pre>  sample.mkit/
    manifest.json
    body.txt
    body.html
    logo.jpg
</pre>
<p>The manifest file tells Email::MIME::Kit how to put it all together, and might look something like this:</p>

<pre>  {
    &quot;renderer&quot;: &quot;TT&quot;,
    &quot;header&quot;: [
      { &quot;From&quot;: &quot;WY Corp &lt;noreplies@wy.example.com&gt;&quot; },
      { &quot;Subject&quot;: &quot;Welcome aboard, [% recruit.name %]!&quot; }
    ],
    &quot;alternatives&quot;: [
      { &quot;type&quot;: &quot;text/plain&quot;, &quot;path&quot;: &quot;body.txt&quot; },
      {
        &quot;type&quot;: &quot;text/html&quot;,
        &quot;path&quot;: &quot;body.html&quot;,
        &quot;container_type&quot;: &quot;multipart/related&quot;,
        &quot;attachments&quot;: [ { &quot;type&quot;: &quot;image/jpeg&quot;, &quot;path&quot;: &quot;logo.jpg&quot; } ]
      }
    ]
  }
</pre>
<p><b>Inline images</b> may be accessed with the function &quot;cid_for&quot;, for example to include the above logo.jpg:</p>

<pre>    &lt;img style=&quot;margin: 0 auto&quot; src=&quot;cid:[% cid_for(&quot;logo.jpg&quot;) %]&quot;&gt;
</pre>
<p><b>Please note:</b> the assembly of HTML documents as multipart/related bodies may be simplified with an alternate assembler in the future.</p>
<p>The above manifest would build a multipart alternative message. GUI mail clients would see a rendered HTML document with the logo graphic visible from the attachment. Text mail clients would see the plaintext.</p>
<p>Both the HTML and text parts would be rendered using the named renderer, which here is Template-Toolkit.</p>
<p>The message would be assembled and returned as an Email::MIME object, just as easily as suggested in the &quot;SYNOPSIS&quot; above.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ENCODING ISSUES</h2>
<p>In general, &quot;it should all just work&quot; ... starting in version v3.</p>
<p>Email::MIME::Kit assumes that any file read for the purpose of becoming a &quot;text/*&quot;-type part is encoded in UTF-8. It will decode them and work with their contents as text strings. Renderers will be passed text strings to render, and so on. This, further, means that strings passed to the &quot;assemble&quot; method for use in rendering should also be text strings.</p>
<p>In older versions of Email::MIME::Kit, files read from disk were read in raw mode and then handled as octet strings. Meanwhile, the manifest's contents (and, thus, any templates stored as strings in the manifest) were decoded into text strings. This could lead to serious problems. For example: the <i>manifest.json</i> file might contain:</p>

<pre>  &quot;header&quot;: [
    { &quot;Subject&quot;: &quot;Message for [% customer_name %]&quot; },
    ...
  ]
</pre>
<p>...while a template on disk might contain:</p>

<pre>  Dear [% customer_name %],
  ...
</pre>
<p>If the customer's name isn't ASCII, there was no right way to pass it in. The template on disk would expect UTF-8, but the template in the manifest would expect Unicode text. Users prior to v3 may have taken strange steps to get around this problem, understanding that some templates were treated differently than others. This means that some review of kits is in order when upgrading from earlier versions of Email::MIME::Kit.</p> <h2>AUTHOR</h2>
<p>This code was written in 2009 by Ricardo SIGNES. It was based on a previous implementation by Hans Dieter Pearcey written in 2006.</p>
<p>The development of this code was sponsored by Pobox.com. Thanks, Pobox!</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Charlie Garrison &lt;garrison@zeta.org.au&gt;</li> <li>fREW Schmidt &lt;frioux@gmail.com&gt;</li> <li>hdp &lt;hdp@1bcdbe44-fcfd-0310-b51b-975661d93aa0&gt;</li> <li>Kaitlyn Parkhurst &lt;symkat@symkat.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
