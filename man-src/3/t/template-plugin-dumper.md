---
title: "Template::Plugin::Dumper(3)"
name: "template-plugin-dumper"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-dumper/"
description: "Template::Plugin::Dumper – Plugin interface to Data::Dumper"
---

<p>Template::Plugin::Dumper – Plugin interface to Data::Dumper</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE Dumper %]
    
    [% Dumper.dump(variable) %]
    [% Dumper.dump_html(variable) %]</code></pre><h2>DESCRIPTION</h2>
<p>This is a very simple Template Toolkit Plugin Interface to the Data::Dumper module. A &quot;Dumper&quot; object will be instantiated via the following directive:</p>

<pre>    [% USE Dumper %]
</pre>
<p>As a standard plugin, you can also specify its name in lower case:</p>

<pre>    [% USE dumper %]
</pre>
<p>The following Data::Dumper options are supported as constructor arguments to affect the output generated:</p>
<p>&quot;Indent&quot;, &quot;Pad&quot;, &quot;Varname&quot;, &quot;Purity&quot;, &quot;Useqq&quot;, &quot;Terse&quot;, &quot;Freezer&quot;, &quot;Toaster&quot;, &quot;Deepcopy&quot;, &quot;Quotekeys&quot;, &quot;Bless&quot;, &quot;Maxdepth&quot;, &quot;Sortkeys&quot;.</p>
<p>See Data::Dumper for further details on each option.</p>

<pre>    [% USE dumper(Indent=0, Pad=&quot;&lt;br&gt;&quot;) %]
    [% USE dumper(Sortkeys=1, Terse=1) %]
</pre>
<p>These options can also be specified in lower case.</p>

<pre>    [% USE dumper(indent=0, pad=&quot;&lt;br&gt;&quot;) %]
</pre> <h2>METHODS</h2>
<p>There are two methods supported by the &quot;Dumper&quot; object. Each will output into the template the contents of the variables passed to the object method.</p> <h3><b>dump()</b></h3>
<p>Generates a raw text dump of the data structure(s) passed</p>

<pre>    [% USE Dumper %]
    [% Dumper.dump(myvar) %]
    [% Dumper.dump(myvar, yourvar) %]
</pre> <h3><b>dump_html()</b></h3>
<p>Generates a dump of the data structures, as per <b>dump()</b>, but with the characters &lt;, &gt; and &amp; converted to their equivalent HTML entities and newlines converted to &lt;br&gt;.</p>

<pre>    [% USE Dumper %]
    [% Dumper.dump_html(myvar) %]
</pre> <h2>AUTHOR</h2>
<p>Simon Matthews &lt;sam@tt2.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000 Simon Matthews. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin, Data::Dumper</p>
