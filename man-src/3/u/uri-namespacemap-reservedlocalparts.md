---
title: "URI::NamespaceMap::ReservedLocalParts(3)"
name: "uri-namespacemap-reservedlocalparts"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-namespacemap-reservedlocalparts/"
description: "URI::NamespaceMap::ReservedLocalParts – Permissible local parts for NamespaceMap"
---

<p>URI::NamespaceMap::ReservedLocalParts – Permissible local parts for NamespaceMap</p> <h2>VERSION</h2>
<p>Version 1.10</p> <h2>SYNOPSIS</h2>
<pre><code>    my $r = URI::NamespaceMap::ReservedLocalParts-&gt;new(disallowed =&gt; [qw/uri/]);
    say $r-&gt;is_reserved('isa'); # 1
    say $r-&gt;is_reserved('uri'); # 1
    say $r-&gt;is_reserved('foo'); # 0</code></pre><h2>DESCRIPTION</h2>
<p>URI::NamespaceMap::ReservedLocalParts is an accompanying distribution to URI::NamespaceMap. It's goal is to check for forbidden names used for local parts.</p>
<p>Rather than creating a blacklist that needs to be maintained, it instantiates a new Moo object, and calls &quot;can&quot; on the invocant. Using this technique, it means that every method on every Perl object (&quot;isa, can, VERSION&quot;), and Moo objects (&quot;BUILD, BUILDARGS&quot;) will be automatically black listed.</p> <h2>ATTRIBUTES</h2>
<p>URI::NamespaceMap::ReservedLocalParts implements the following attributes.</p> <h3>allowed</h3>
<p>A whitelist of local part names. Defaults to &quot;allowed&quot;, &quot;disallowed&quot; and &quot;is_reserved&quot; so that when &quot;can&quot; is called on the instance, it doesn't return a false positive for other method names associated with this package.</p> <h3>disallowed</h3>
<p>A blacklist of local part names. Does not have a default set, but usually defaults to &quot;uri&quot; when called from URI::NamespaceMap.</p> <h2>METHODS</h2>
<p>URI::NamespaceMap::ReservedLocalParts implements the following methods.</p> <h3>is_reserved</h3>
<pre>    my $r = URI::NamespaceMap::ReservedLocalParts-&gt;new(disallowed =&gt; [qw/uri/]);
    say $r-&gt;is_reserved('isa'); # 1
    say $r-&gt;is_reserved('uri'); # 1
    say $r-&gt;is_reserved('foo'); # 0
</pre>
<p>Checks if the first argument passed is reserved or not. Returns a &quot;boolean&quot;.</p> <h2>FURTHER DETAILS</h2>
<p>See URI::NamespaceMap for further details about authors, license, etc.</p>
