---
title: "HTML::RewriteAttributes(3)"
name: "html-rewriteattributes"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-rewriteattributes/"
description: "HTML::RewriteAttributes – concise attribute rewriting"
---

<p>HTML::RewriteAttributes – concise attribute rewriting</p> <h2>SYNOPSIS</h2>
<p>Locate a tag in a provided block of HTML and delete, add, or rewrite the attributes associated with that tag. The updated HTML is returned.</p><p>Delete an attribute by returning undef.</p><pre><code>    $html = HTML::RewriteAttributes-&gt;rewrite($html, sub {
        my ($tag, $attr, $value) = @_;
        # delete any attribute that mentions..
        return if $value =~ /COBOL/i;
        $value =~ s/\brocks\b/rules/g;
        return $value;
    });</code></pre><p>Add an attribute by appending it to the $attr_list arrayref and adding the value to the $attrs hashref. For example, you could add "loading="lazy"" to all "img" tags.</p><pre><code>    $html = HTML::RewriteAttributes-&gt;rewrite($html, sub {
        my ( $tag, $attr, $value, $attrs, $attr_list ) = @_;
        return $value unless $tag eq 'img' &amp;&amp; !$attrs-&gt;{loading};
        $attrs-&gt;{loading} = 'lazy';
        push @$attr_list, 'loading';
        return $value;
    });</code></pre><p>Modify an existing attribute by returning the new value. The example below would be a "src" attribute for an "img" in an email.</p><pre><code>    $html = HTML::RewriteAttributes::Resources-&gt;rewrite($html, sub {
        my $uri = shift;
        my $content = render_template($uri);
        my $cid = generate_cid_from($content);
        $mime-&gt;attach($cid =&gt; content);
        return "cid:$cid";
    });</code></pre><p>Passing a URL, HTML::RewriteAttributes::Links can update resources like "href"s or "img"s to include the base URL, changing "&lt;img src="/bar.gif"&gt;" to "&lt;img src="https://search.cpan.org/bar.gif"&gt;". See also HTML::ResolveLink.</p><pre><code>    $html = HTML::RewriteAttributes::Links-&gt;rewrite($html, "https://search.cpan.org");
    # Passing a subroutine reference, L&lt;HTML::RewriteAttributes::Links&gt; can
    # extract all links, similar to L&lt;HTML::LinkExtor&gt;.
    HTML::RewriteAttributes::Links-&gt;rewrite($html, sub {
        my ($tag, $attr, $value) = @_;
        push @links, $value;
        $value;
    });</code></pre><h2>DESCRIPTION</h2>
<p>&quot;HTML::RewriteAttributes&quot; is designed for simple yet powerful HTML attribute rewriting.</p>
<p>You simply specify a callback to run for each attribute and we do the rest for you.</p>
<p>This module is designed to be subclassable to make handling special cases easier. See the source for methods you can override.</p>
<p>See the SYNOPSIS above and included tests in the &quot;t&quot; directory for more examples.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>You don't need to call &quot;new&quot; explicitly - it's done in &quot;rewrite&quot;. It takes no arguments.</p> <h3>&quot;rewrite&quot; HTML, callback -&gt; HTML</h3>
<p>This is the main interface of the module. You pass in some HTML and a callback, the callback is invoked potentially many times, and you get back some similar HTML.</p>
<p>As &quot;rewrite&quot; parses the HTML block, it calls the provided callback, passing as arguments the current tag name, the attribute name, and the attribute value (though subclasses may override this -- HTML::RewriteAttributes::Resources does). The callback can then use the arguments to determine if you want to change the current tag or attribute, or skip it by returning the current value unchanged. If you find the tag and attribute you want to change, return &quot;undef&quot; to remove the attribute, or any other value to set the value of the attribute.</p>
<p>The callback also is passed a hashref $attrs which has keys for attributes and values with the current values. Finally $attr_list is passed as an arrayref contain all attributes for the current tag. To add a new attribute, add the attribute name to the $attr_list arrayref, and add the new value to $attrs.</p> <h2>SEE ALSO</h2>
<p>HTML::Parser, HTML::ResolveLink, Email::MIME::CreateHTML, HTML::LinkExtor</p> <h2>THANKS</h2>
<p>Some code was inspired by, and tests borrowed from, Miyagawa's HTML::ResolveLink.</p> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2008-2024 Best Practical Solutions, LLC. HTML::RewriteAttributes is distributed under the same terms as Perl itself.</p>
