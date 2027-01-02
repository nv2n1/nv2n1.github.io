---
title: "Pod::Elemental::Objectifier(3)"
name: "pod-elemental-objectifier"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-elemental-objectifier/"
description: "Pod::Elemental::Objectifier – it turns a Pod::Eventual event stream into objects"
---

<p>Pod::Elemental::Objectifier – it turns a Pod::Eventual event stream into objects</p> <h2>VERSION</h2>
<p>version 0.103006</p> <h2>OVERVIEW</h2>
<p>An objectifier is responsible for taking the events produced by Pod::Eventual and converting them into objects that perform the Pod::Elemental::Paragraph role.</p>
<p>In general, it does this by producing a sequence of element objects in the Pod::Elemental::Element::Generic namespace.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>objectify_events</h3>
<pre>  my $elements = $objectifier-&gt;objectify_events(\@events);
</pre>
<p>Given an arrayref of Pod events, this method returns an arrayref of objects formed from the event stream.</p> <h3>element_class_for_event</h3>
<p>This method returns the name of the class to be used for the given event.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
