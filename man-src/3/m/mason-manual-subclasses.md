---
title: "Mason::Manual::Subclasses(3)"
name: "mason-manual-subclasses"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-manual-subclasses/"
description: "Mason::Manual::Subclasses – Creating custom subclasses of Mason's classes"
---

<p>Mason::Manual::Subclasses – Creating custom subclasses of Mason's classes</p> <h2>DESCRIPTION</h2>
<p>You can subclass the following Mason classes for your application:</p>

<pre>    Mason::CodeCache
    Mason::Compilation
    Mason::Component
    Mason::Component::ClassMeta
    Mason::Component::Import
    Mason::Component::Moose
    Mason::Interp
    Mason::Request
    Mason::Result
</pre>
<p>and arrange things so that Mason always uses your subclass instead of its default class.</p>
<p>Note: if you want to create a general purpose modification to Mason to use in multiple applications, you should probably create a plugin instead of a subclass.</p> <h2>CREATING A SUBCLASS</h2>
<p>A subclass should look something like this:</p>

<pre>    package My::Mason::Interp;
    use Moose;
    extends 'Mason::Interp';
    # put your modifications here
    1;
</pre> <h2>LETTING MASON KNOW ABOUT YOUR SUBCLASSES</h2>
<p>There are two ways to let Mason know about your subclasses: by naming convention, and by parameters to &quot;Mason-&gt;new&quot;.</p> <h3>By naming convention</h3>
<p>First, create a subclass of Mason itself:</p>

<pre>    package My::Mason;
    use Moose;
    extends 'Mason';
    1;
</pre>
<p>and use that in place of &quot;Mason&quot; in construction:</p>

<pre>    my $interp = My::Mason-&gt;new();
</pre>
<p>Now, you can place any subclasses under 'My::Mason' and they'll automatically be picked up. e.g.</p>

<pre>    My::Mason::Compilation
    My::Mason::Interp
    My::Mason::Request
</pre> <h2>By constructor parameter</h2>
<p>You can specify your subclasses via &quot;base_*&quot; parameters to &quot;Mason-&gt;new()&quot;. e.g.</p>

<pre>    my $interp = Mason-&gt;new(
         base_compilation_class =&gt; 'My::Mason::Compilation',
         base_interp_class =&gt; 'My::Mason::Interp'
         base_request_class =&gt; 'Some::Other::Mason::Request'
    );
</pre>
<p>See &quot;CUSTOM MASON CLASSES&quot; in Mason::Interp for a complete list.</p> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
