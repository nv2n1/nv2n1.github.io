---
title: "Net::Trac(3)"
name: "net-trac"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-trac/"
description: "Net::Trac – Interact with a remote Trac instance"
---

<p>Net::Trac – Interact with a remote Trac instance</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Trac;
    my $trac = Net::Trac::Connection-&gt;new(
        url      =&gt; 'http://trac.someproject.org',
        user     =&gt; 'hiro',
        password =&gt; 'yatta'
    );
    my $ticket = Net::Trac::Ticket-&gt;new( connection =&gt; $trac );
    my $id = $ticket-&gt;create(summary =&gt; 'This product has only a moose, not a pony');
    my $other_ticket = Net::Trac::Ticket-&gt;new( connection =&gt; $trac );
    $other_ticket-&gt;load($id);
    print $other_ticket-&gt;summary, "\n";
    $ticket-&gt;update( summary =&gt; 'This project has no pony' );</code></pre><h2>DESCRIPTION</h2>
<p>Net::Trac is simple client library for a remote Trac instance. Because Trac doesn't provide a web services API, this module currently &quot;fakes&quot; an RPC interface around Trac's webforms and the feeds it exports. Because of this, it's somewhat more brittle than a true RPC client would be.</p>
<p>As of now, this module has been tested against Trac 10.4 and Trac 11.0.</p>
<p>The author's needs for this module are somewhat modest and its current featureset reflects this. Right now, only basic read/write functionality for Trac's tickets is provided. Patches would be gratefully appreciated.</p> <h2>BUGS</h2>
<p>This module currently only deals with Trac's bug tracking system.</p>
<p>This module is woefully incomplete.</p>
<p>This module's error handling isn't what it should be.</p>
<p>There are more.</p>
<p>Please send bug reports and patches to bug-net-trac@rt.cpan.org</p> <h2>AUTHOR</h2>
<p>Jesse Vincent &lt;jesse@bestpractical.com&gt;, Thomas Sibley &lt;trs@bestpractical.com&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2008-2009 Best Practical Solutions.</p>
<p>This package is licensed under the same terms as Perl 5.8.8.</p>
