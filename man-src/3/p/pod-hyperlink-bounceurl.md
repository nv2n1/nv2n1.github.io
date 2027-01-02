---
title: "Pod::Hyperlink::BounceURL(3)"
name: "pod-hyperlink-bounceurl"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-hyperlink-bounceurl/"
description: "Pod::Hyperlink::BounceURL – Allow off-page links in POD to point to a URL"
---

<p>Pod::Hyperlink::BounceURL – Allow off-page links in POD to point to a URL</p> <h2>SYNOPSIS</h2>
<pre><code>        use Pod::Hyperlink::BounceURL;
        my $linkparser = new Pod::Hyperlink::BounceURL;
        $linkparser-&gt;configure( URL =&gt; '/cgi-perl/support/bounce.pl?page=%s' );
        my $pod2xhtml = new Pod::Xhtml( LinkParser =&gt; $linkparser );</code></pre><h2>DESCRIPTION</h2>
<p>Some links in your pod may not be resolveable by Pod::Hyperlink, e.g. &quot;L&lt;Some::Module&gt;&quot; - this module allows you to detect such links and generate a hyperlink instead of some static text. The target URL will probably be some kind of dynamic webpage or CGI application which can then serve up the relevant page or send a redirect to the page, hence the &quot;bounce&quot; in this module's name.</p>
<p>This module overrides the <b>type()</b> method and, for relevant links, will return a string which is &quot;bounceurl:&quot; followed by the URL, instead of returning &quot;page&quot; or &quot;item&quot;. Your pod-conversion module can then switch on this case and emit the correct kind of markup. Pod::Xhtml supports the use of this module.</p> <h2>METHODS</h2>
<dl> 
<dt>configure( %OPTIONS )</dt> 
<dd>Set persistent configuration for this object. See &quot;OPTIONS&quot;.</dd> 
<dt><b>type()</b></dt> 
<dd>Behaves as Pod::Hyperlink's <b>type()</b> method except for the unresolveable links, where the string returned is as described in &quot;DESCRIPTION&quot;.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>URL</dt> 
<dd>The URL to handle the link, which may be absolute or relative, of any protocol - it's just treated as a string and is passed through <b>sprintf()</b>, with two string arguments that are both already URL-escaped. <p>The first argument is the page name, and will always exist. The second argument is the &quot;node&quot; within the page, and may be empty.</p> <p>Insert '%s' where you wish the arguments to be interpolated. The string goes through <b>sprintf()</b> so you should have '%%' where you want an actual percent sign. If you need the arguments in a different order, see the perl-specific features of &quot;sprintf&quot; in perlfunc.</p> </dd>
</dl> <h2>VERSION</h2>
<p>$Revision: 1.7 $</p> <h2>AUTHOR</h2>
<p>P Kent &lt;cpan _at_ bbc _dot_ co _dot_ uk&gt;</p> <h2>COPYRIGHT</h2>
<p>(c) BBC 2007. This program is free software; you can redistribute it and/or modify it under the GNU GPL.</p>
<p>See the file COPYING in this distribution, or http://www.gnu.org/licenses/gpl.txt</p>
