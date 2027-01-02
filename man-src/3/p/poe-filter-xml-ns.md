---
title: "POE::Filter::XML::NS(3)"
name: "poe-filter-xml-ns"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-filter-xml-ns/"
description: "POE::Filter::XML::NS – Provides constants that return appropriate namespace strings"
---

<p>POE::Filter::XML::NS – Provides constants that return appropriate namespace strings</p> <h2>VERSION</h2>
<p>version 1.140700</p> <h2>SYNOPSIS</h2>
<pre><code>use POE::Filter::XML::NS qw/ :JABBER :IQ /;</code></pre><h2>DESCRIPTION</h2>
<p>POE::Filter::XML::NS provides namespace constants for use within POE::Filter::XML::Nodes (or any other representation) that requires namespace matching. The following export tags are explained below:</p>
<dl> 
<dt>:JABBER</dt> 
<dd>&quot;:JABBER&quot; tag will import various useful constants for use within a normal Jabber client and component(to reference implementation server) situation.</dd> 
<dt>&quot;:IQ&quot;</dt> 
<dd>&quot;:IQ&quot; tag imports convenience &lt;iq/&gt; packet types such as set, get, result, and error</dd> 
<dt>&quot;:all&quot;</dt> 
<dd>&quot;:all&quot; will import every tag available within the package.</dd>
</dl>
<p>Please reference the source file to know which namespaces are explicitly supported and exported.</p> <h2>AUTHOR</h2>
<p>Nicholas R. Perez &lt;nperez@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Nicholas R. Perez &lt;nperez@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
