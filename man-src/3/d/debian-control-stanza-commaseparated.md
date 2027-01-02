---
title: "Debian::Control::Stanza::CommaSeparated(3)"
name: "debian-control-stanza-commaseparated"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-control-stanza-commaseparated/"
description: "Debian::Control::Stanza::CommaSeparated – comma separated debian/control field abstraction"
---

<p>Debian::Control::Stanza::CommaSeparated – comma separated debian/control field abstraction</p> <h2>SYNOPSIS</h2>
<pre><code>    my $f = Debian::Control::Stanza::CommaSeparated-&gt;new(
        'Joe M &lt;joem@there.not&gt;');
    $f-&gt;add('"Smith, Agent" &lt;asmith@hasyou.not&gt;, Joe M &lt;joem@there.not&gt;');
    print $f-&gt;as_string;
        # 'Joe M &lt;joem@there.not&gt;, "Smith, Agent" &lt;asmith@hasyou.not&gt;'
    print "$f";     # the same
    $f-&gt;sort;</code></pre><h2>DESCRIPTION</h2>
<p>Debian::Control::Stanza::CommaSeparated abstracts handling of comma-separated list of values, often found in <i>debian/control</i> file fields like <i>Uploaders</i>. Note that the various dependency fields in <i>debian/control</i> also use comma-separated values, but the Debian::Dependencies class is more suitable for these as it is for example also capable of finding overlapping dependency declarations.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new (initial values)</dt> 
<dd>The initial values list is parsed and may contain strings that are in fact comma-separated lists. These are split appropriately using Text::ParseWords' <i>quotewords</i> routine.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>as_string</dt> 
<dd>Returns text representation of the list. A simple join of the elements by &quot;, &quot;. <p>The same function is used for overloading the stringification operation.</p> </dd> 
<dt>add <i>@items</i><i></i></dt> 
<dd>Adds the given items to the list. Items that are already present are not added, keeping the list unique.</dd> 
<dt>sort</dt> 
<dd>A handy method for sorting the list.</dd>
</dl>
