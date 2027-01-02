---
title: "Throwable(3)"
name: "throwable"
section: "3"
letter: "t"
url: "/docs/linux/man/3-throwable/"
description: "Throwable – a role for classes that can be thrown"
---

<p>Throwable – a role for classes that can be thrown</p> <h2>VERSION</h2>
<p>version 1.001</p> <h2>SYNOPSIS</h2>
<pre><code>  package Redirect;
  # NOTE: Moo can also be used here instead of Moose
  use Moose;
  with 'Throwable';
  has url =&gt; (is =&gt; 'ro');</code></pre><p>...then later...</p><pre><code>  Redirect-&gt;throw({ url =&gt; $url });</code></pre><h2>DESCRIPTION</h2>
<p>Throwable is a role for classes that are meant to be thrown as exceptions to standard program flow. It is very simple and does only two things: saves any previous value for $@ and calls &quot;die $self&quot;.</p>
<p>Throwable is implemented with Moo, so you can stick to Moo or use Moose, as you prefer.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>previous_exception</h3>
<p>This attribute is created automatically, and stores the value of $@ when the Throwable object is created. This is done on a <i>best effort basis</i>. $@ is subject to lots of spooky action-at-a-distance. For now, there are clearly ways that the previous exception could be lost.</p> <h2>METHODS</h2> <h3>throw</h3>
<pre>  Something::Throwable-&gt;throw({ attr =&gt; $value });
</pre>
<p>This method will call new, passing all arguments along to new, and will then use the created object as the only argument to &quot;die&quot;.</p>
<p>If called on an object that does Throwable, the object will be rethrown.</p> <h3>new_with_previous</h3>
<pre>  die Something::Throwable-&gt;new_with_previous({ attr =&gt; $value });
</pre>
<p>Constructs an exception object and return it, while trying to make sure that any values in $@ are safely stored in &quot;previous_exception&quot; without being stomped by evals in the construction process.</p>
<p>This is more reliable than calling &quot;new&quot; directly, but doesn't include the forced &quot;die&quot; in &quot;throw&quot;.</p> <h2>AUTHORS</h2>
<ul> <li>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Arthur Axel 'fREW' Schmidt &lt;frioux@gmail.com&gt;</li> <li>Brian Manning &lt;brian@xaoc.org&gt;</li> <li>Brian Manning &lt;xaoc@cpan.org&gt;</li> <li>Christian Walde &lt;walde.christian@googlemail.com&gt;</li> <li>Dagfinn Ilmari Mannsåker &lt;ilmari@ilmari.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>David E. Wheeler &lt;david@justatheory.com&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</li> <li>Justin Hunter &lt;justin.d.hunter@gmail.com&gt;</li> <li>Matt S Trout &lt;mst@shadowcat.co.uk&gt;</li> <li>Olaf Alders &lt;olaf@wundersolutions.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Toby Inkster &lt;mail@tobyinkster.co.uk&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
