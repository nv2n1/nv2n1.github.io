---
title: "Zonemaster::Engine::DNSName(3)"
name: "zonemaster-engine-dnsname"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-dnsname/"
description: "Zonemaster::Engine::DNSName – class representing DNS names"
---

<p>Zonemaster::Engine::DNSName – class representing DNS names</p> <h2>SYNOPSIS</h2>
<pre><code>    my $name1 = Zonemaster::Name-&gt;new('www.example.org');
    my $name2 = Zonemaster::Name-&gt;new('ns.example.org');
    say "Yay!" if $name1-&gt;common($name2) == 2;</code></pre><h2>ATTRIBUTES</h2>
<dl> 
<dt>labels</dt> 
<dd>A reference to a list of strings, being the labels the DNS name is made up from.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>new($input) _or_ new({ labels =&gt; \@labellist })</dt> 
<dd>The constructor can be called with either a single argument or with a reference to a hash as in the example above. <p>If there is a single argument, it must be either a non-reference, a Zonemaster::Engine::DNSName object or a Zonemaster::Engine::Zone object.</p> <p>If it's a non-reference, it will be split at period characters (possibly after stringification) and the resulting list used as the name's labels.</p> <p>If it's a Zonemaster::Engine::DNSName object it will simply be returned.</p> <p>If it's a Zonemaster::Engine::Zone object, the value of its &quot;name&quot; attribute will be returned.</p> </dd> 
<dt>from_string($domain)</dt> 
<dd>A specialized constructor that must be called with a string.</dd> 
<dt><b>string()</b></dt> 
<dd>Returns a string representation of the name. The string representation is created by joining the labels with dots. If there are no labels, a single dot is returned. The names created this way do not have a trailing dot. <p>The stringification operator is overloaded to this function, so it should rarely be necessary to call it directly.</p> </dd> 
<dt><b>fqdn()</b></dt> 
<dd>Returns the name as a string complete with a trailing dot.</dd> 
<dt>str_cmp($other)</dt> 
<dd>Overloads string comparison. Comparison is made after converting the names to upper case, and ignores any trailing dot on the other name.</dd> 
<dt><b>next_higher()</b></dt> 
<dd>Returns a new Zonemaster::Engine::DNSName object, representing the name of the called one with the leftmost label removed.</dd> 
<dt>common($other)</dt> 
<dd>Returns the number of labels from the rightmost going left that are the same in both names. Used by the recursor to check for redirections going up the DNS tree.</dd> 
<dt>is_in_bailiwick($other)</dt> 
<dd>Returns true if $other is in-bailiwick of $self, and false otherwise. See also &lt;https://tools.ietf.org/html/rfc7719#section-6&gt;.</dd> 
<dt>prepend($label)</dt> 
<dd>Returns a new Zonemaster::Engine::DNSName object, representing the called one with the given label prepended.</dd> 
<dt>TO_JSON</dt> 
<dd>Helper method for JSON encoding.</dd>
</dl>
