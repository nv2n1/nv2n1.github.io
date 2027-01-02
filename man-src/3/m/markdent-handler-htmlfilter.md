---
title: "Markdent::Handler::HTMLFilter(3)"
name: "markdent-handler-htmlfilter"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-handler-htmlfilter/"
description: "Markdent::Handler::HTMLFilter – Filters out HTML events from the event stream"
---

<p>Markdent::Handler::HTMLFilter – Filters out HTML events from the event stream</p> <h2>VERSION</h2>
<p>version 0.40</p> <h2>SYNOPSIS</h2>
<pre><code>  my $html = Markdent::Handler::HTMLStream-&gt;new( ... );
  my $filter = Markdent::Handler::HTMLFilter-&gt;new( handler =&gt; $html );
  my $parser = Markdent::Parser-&gt;new( handler =&gt; $filter ):
  $parser-&gt;parse( markdown =&gt; ... );</code></pre><h2>DESCRIPTION</h2>
<p>This class implements an event filter which drops all HTML events <i>except</i> for HTML entities.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>Markdent::Handler::HTMLFilter-&gt;new</h3>
<p>This method creates a new handler.</p> <h2>ROLES</h2>
<p>This class does the Markdent::Role::Handler role.</p> <h2>BUGS</h2>
<p>See Markdent for bug reporting details.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Markdent/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Markdent can be found at &lt;https://github.com/houseabsolute/Markdent&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
