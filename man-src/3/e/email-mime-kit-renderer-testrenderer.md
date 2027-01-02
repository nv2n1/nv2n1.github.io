---
title: "Email::MIME::Kit::Renderer::TestRenderer(3)"
name: "email-mime-kit-renderer-testrenderer"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-mime-kit-renderer-testrenderer/"
description: "Email::MIME::Kit::Renderer::TestRenderer – extremely simple renderer for testing purposes only"
---

<p>Email::MIME::Kit::Renderer::TestRenderer – extremely simple renderer for testing purposes only</p> <h2>VERSION</h2>
<p>version 3.000008</p> <h2>DESCRIPTION</h2>
<p>The test renderer is like a version of Template Toolkit 2 that has had a crayon shoved up its nose and into its brain. It can only do a very few things, but it does them well enough to test simple kits.</p>
<p>Given the following template:</p>

<pre>  This will say &quot;I love pie&quot;: [% actor %] [% m_obj.verb() %] [% z_by(&quot;me&quot;) %]
</pre>
<p>...and the following set of variables:</p>

<pre>  {
    actor =&gt; 'I',
    m_obj =&gt; $object_whose_verb_method_returns_love,
    z_by  =&gt; sub { 'me' },
  }
</pre>
<p>..then it will be a true statement.</p>
<p>In method calls, the parens are <b>not</b> optional. Anything between them (or between the parens in a coderef call) is evaluated like perl code. For example, this will actually get the OS:</p>

<pre>  [% z_by($^O) %]
</pre> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>WARNING</h2>
<p>Seriously, this is horrible code. If you want, look at it. It's swell for testing simple things, but if you use this for real mkits, you're going to be upset by something horrible soon.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
