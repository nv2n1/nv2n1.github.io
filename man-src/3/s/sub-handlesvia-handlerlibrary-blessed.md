---
title: "Sub::HandlesVia::HandlerLibrary::Blessed(3)"
name: "sub-handlesvia-handlerlibrary-blessed"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia-handlerlibrary-blessed/"
description: "Sub::HandlesVia::HandlerLibrary::Blessed – library of object-related methods"
---

<p>Sub::HandlesVia::HandlerLibrary::Blessed – library of object-related methods</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Class {
    use Moo;
    use Sub::HandlesVia;
    use Types::Standard 'Object';
    use HTTP::Tiny;
    has http_ua =&gt; (
      is =&gt; 'rwp',
      isa =&gt; Object,
      handles_via =&gt; 'Blessed',
      handles =&gt; {
        'http_get'  =&gt; 'get',
        'http_post' =&gt; 'post',
      },
      default =&gt; sub { HTTP::Tiny-&gt;new },
    );
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a library of methods for Sub::HandlesVia.</p> <h2>DELEGATABLE METHODS</h2>
<p>Unlike the other libraries supplied by Sub::HandlesVia, this library allows you to delegate to <i>any</i> method name.</p>
<p>It assumes that the attribute value is a blessed object, and calls the correspondingly named method on it.</p>
<p>Moo, Moose, Mouse, and Mite all have this kind of delegation built-in anyway, but this module allows you to perform the delegation using Sub::HandlesVia. This may be useful for Object::Pad and Class::Tiny, which don't have a built-in delegation feature.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-sub-handlesvia/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Sub::HandlesVia.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
