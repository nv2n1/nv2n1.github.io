---
title: "POE::Filter::IRC::Compat(3)"
name: "poe-filter-irc-compat"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-filter-irc-compat/"
description: "POE::Filter::IRC::Compat – A filter which converts POE::Filter::IRCD output into POE::Component::IRC events"
---

<p>POE::Filter::IRC::Compat – A filter which converts POE::Filter::IRCD output into POE::Component::IRC events</p> <h2>SYNOPSIS</h2>
<pre><code> my $filter = POE::Filter::IRC::Compat-&gt;new();
 my @events = @{ $filter-&gt;get( [ @lines ] ) };
 my @msgs = @{ $filter-&gt;put( [ @messages ] ) };</code></pre><h2>DESCRIPTION</h2>
<p>POE::Filter::IRC::Compat is a POE::Filter that converts POE::Filter::IRCD output into the POE::Component::IRC compatible event references. Basically a hack, so I could replace POE::Filter::IRC with something that was more generic.</p>
<p>Among other things, it converts normal text into thoroughly CTCP-quoted messages, and transmogrifies CTCP-quoted messages into their normal, sane components. Rather what you'd expect a filter to do.</p>
<p>A note: the CTCP protocol sucks bollocks. If I ever meet the fellow who came up with it, I'll shave their head and tattoo obscenities on it. Just read the &quot;specification&quot; (<i>docs/ctcpspec.html</i> in this distribution) and you'll hopefully see what I mean. Quote this, quote that, quote this again, all in different and weird ways... and who the hell needs to send mixed CTCP and text messages? WTF? It looks like it's practically complexity for complexity's sake -- and don't even get me started on the design of the DCC protocol! Anyhow, enough ranting. Onto the rest of the docs...</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Returns a POE::Filter::IRC::Compat object. Takes no arguments.</p> <h3>&quot;clone&quot;</h3>
<p>Makes a copy of the filter, and clears the copy's buffer.</p> <h3>&quot;get&quot;</h3>
<p>Takes an arrayref of POE::Filter::IRCD hashrefs and produces an arrayref of POE::Component::IRC compatible event hashrefs. Yay.</p> <h3>&quot;get_one_start&quot;, &quot;get_one&quot;</h3>
<p>These perform a similar function as &quot;get&quot; but enable the filter to work with POE::Filter::Stackable.</p> <h3>&quot;put&quot;</h3>
<p>Takes an array reference of CTCP messages to be properly quoted. This doesn't support CTCPs embedded in normal messages, which is a brain-dead hack in the protocol, so do it yourself if you really need it. Returns an array reference of the quoted lines for sending.</p> <h3>&quot;debug&quot;</h3>
<p>Takes an optional true/false value which enables/disables debugging accordingly. Returns the debug status.</p> <h3>&quot;chantypes&quot;</h3>
<p>Takes an arrayref of possible channel prefix indicators.</p> <h3>&quot;identifymsg&quot;</h3>
<p>Takes a boolean to turn on/off the support for CAPAB IDENTIFY-MSG.</p> <h2>AUTHOR</h2>
<p>Chris 'BinGOs' Williams</p> <h2>SEE ALSO</h2>
<p>POE::Filter::IRCD</p>
<p>POE::Filter</p>
<p>POE::Filter::Stackable</p>
