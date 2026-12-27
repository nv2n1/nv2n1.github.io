---
title: "Pod::ParseLink(3)"
name: "pod-parselink"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-parselink/"
description: "Pod::ParseLink – Parse an L<> formatting code in POD text"
---

<p>Pod::ParseLink – Parse an L&lt;&gt; formatting code in POD text</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pod::ParseLink;
    my $link = get_link();
    my ($text, $inferred, $name, $section, $type) = parselink($link);</code></pre><h2>DESCRIPTION</h2>
<p>This module only provides a single function, <b>parselink()</b>, which takes the text of an L&lt;&gt; formatting code and parses it. It returns the anchor text for the link (if any was given), the anchor text possibly inferred from the name and section, the name or URL, the section if any, and the type of link. The type will be one of &quot;url&quot;, &quot;pod&quot;, or &quot;man&quot;, indicating a URL, a link to a POD page, or a link to a Unix manual page.</p>
<p>Parsing is implemented per perlpodspec. For backward compatibility, links where there is no section and name contains spaces, or links where the entirety of the link (except for the anchor text if given) is enclosed in double-quotes are interpreted as links to a section (L&lt;/section&gt;).</p>
<p>The inferred anchor text is implemented per perlpodspec:</p>

<pre>    L&lt;name&gt;         =&gt;  L&lt;name|name&gt;
    L&lt;/section&gt;     =&gt;  L&lt;&quot;section&quot;|/section&gt;
    L&lt;name/section&gt; =&gt;  L&lt;&quot;section&quot; in name|name/section&gt;
</pre>
<p>The name may contain embedded E&lt;&gt; and Z&lt;&gt; formatting codes, and the section, anchor text, and inferred anchor text may contain any formatting codes. Any double quotes around the section are removed as part of the parsing, as is any leading or trailing whitespace.</p>
<p>If the text of the L&lt;&gt; escape is entirely enclosed in double quotes, it's interpreted as a link to a section for backward compatibility.</p>
<p>No attempt is made to resolve formatting codes. This must be done after calling <b>parselink()</b> (since E&lt;&gt; formatting codes can be used to escape characters that would otherwise be significant to the parser and resolving them before parsing would result in an incorrect parse of a formatting code like:</p>

<pre>    L&lt;verticalE&lt;verbar&gt;barE&lt;sol&gt;slash&gt;
</pre>
<p>which should be interpreted as a link to the &quot;vertical|bar/slash&quot; POD page and not as a link to the &quot;slash&quot; section of the &quot;bar&quot; POD page with an anchor text of &quot;vertical&quot;. Note that not only the anchor text will need to have formatting codes expanded, but so will the target of the link (to deal with E&lt;&gt; and Z&lt;&gt; formatting codes), and special handling of the section may be necessary depending on whether the translator wants to consider markup in sections to be significant when resolving links. See perlpodspec for more information.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2001, 2008, 2009, 2014, 2018-2019, 2022, 2024 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Pod::Parser</p>
<p>The current version of this module is always available from its web site at &lt;https://www.eyrie.org/~eagle/software/podlators/&gt;.</p>
