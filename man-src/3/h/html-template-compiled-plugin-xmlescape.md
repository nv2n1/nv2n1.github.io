---
title: "HTML::Template::Compiled::Plugin::XMLEscape(3)"
name: "html-template-compiled-plugin-xmlescape"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-template-compiled-plugin-xmlescape/"
description: "HTML::Template::Compiled::Plugin::XMLEscape – XML-Escaping for HTC"
---

<p>HTML::Template::Compiled::Plugin::XMLEscape – XML-Escaping for HTC</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTML::Template::Compiled::Plugin::XMLEscape;
    my $htc = HTML::Template::Compiled-&gt;new(
        plugin =&gt; [qw(HTML::Template::Compiled::Plugin::XMLEscape)],
        ...
    );</code></pre><h2>METHODS</h2>
<dl> 
<dt>register</dt> 
<dd>gets called by HTC</dd> 
<dt>escape_xml</dt> 
<dd>escapes data for XML CDATA.</dd> 
<dt>escape_xml_attr</dt> 
<dd>escapes data for XML attributes</dd>
</dl> <h2>EXAMPLE</h2>
<pre>    use HTML::Template::Compiled::Plugin::XMLEscape;
    my $htc = HTML::Template::Compiled-&gt;new(
        plugin =&gt; [qw(HTML::Template::Compiled::Plugin::XMLEscape)],
        tagstyle =&gt; [qw(-classic -comment -asp +tt)],
        scalarref =&gt; \'&lt;foo attr=&quot;[%= attribute %]&quot;&gt;[%= cdata escape=XML %]&lt;/foo&gt;',
        default_escape =&gt; 'XML_ATTR',
    );
    $htc-&gt;param(
        attr =&gt; 'foo &amp; bar',
        cdata =&gt; 'text &lt; with &gt; tags',
    );
    print $htc-&gt;output;
</pre>
<p>Output:</p>

<pre>    &lt;foo attr=&quot;foo &amp;amp; bar&quot;&gt;text &amp;lt; with &amp;gt; tags&lt;/foo&gt;
</pre>
