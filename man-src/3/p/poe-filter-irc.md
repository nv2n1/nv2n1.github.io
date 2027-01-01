---
title: "POE::Filter::IRC(3)"
name: "poe-filter-irc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-filter-irc/"
description: "POE::Filter::IRC – A POE-based parser for the IRC protocol"
---

<p>POE::Filter::IRC -- A POE-based parser for the IRC protocol</p> <h2>SYNOPSIS</h2>
<pre><code> my $filter = POE::Filter::IRC-&gt;new();
 my @events = @{ $filter-&gt;get( [ @lines ] ) };</code></pre><h2>DESCRIPTION</h2>
<p>POE::Filter::IRC takes lines of raw IRC input and turns them into weird little data structures, suitable for feeding to POE::Component::IRC. They look like this:</p>

<pre> { name =&gt; 'event name', args =&gt; [ some info about the event ] }
</pre>
<p>This module was long deprecated in POE::Component::IRC. It now uses the same mechanism that that uses to parse IRC text.</p> <h2>CONSTRUCTOR</h2> <h3>&quot;new&quot;</h3>
<p>Returns a new POE::Filter::Stackable object containing a POE::Filter::IRCD object and a POE::Filter::IRC::Compat object. This does the same job that POE::Filter::IRC used to do.</p> <h2>METHODS</h2>
<p>See the documentation for POE::Filter::IRCD and POE::Filter::IRC::Compat.</p> <h2>AUTHOR</h2>
<p>Dennis &quot;fimmtiu&quot; Taylor</p>
<p>Refactoring by Chris &quot;BinGOs&quot; Williams &lt;chris@bingosnet.co.uk&gt;</p> <h2>SEE ALSO</h2>
<p>The documentation for POE and POE::Component::IRC.</p>
<p>POE::Filter::Stackable</p>
<p>POE::Filter::IRCD</p>
<p>POE::Filter::IRC::Compat</p>
