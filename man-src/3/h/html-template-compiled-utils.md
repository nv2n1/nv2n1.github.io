---
title: "HTML::Template::Compiled::Utils(3)"
name: "html-template-compiled-utils"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-template-compiled-utils/"
description: "HTML::Template::Compiled::Utils – Utility functions for HTML::Template::Compiled"
---

<p>HTML::Template::Compiled::Utils – Utility functions for HTML::Template::Compiled</p> <h2>SYNOPSIS</h2>
<pre><code> # import log() and stack()
 use HTML::Template::Compiled::Utils qw(:log);
 # import the escapign functions
 use HTML::Template::Compiled::Utils qw(:escape);</code></pre><h2>DEBUGGING FUNCTIONS</h2> <h3>stack</h3>
<pre>    $self-&gt;stack;
</pre>
<p>For HTML::Template:Compiled developers, prints a stack trace to STDERR.</p> <h3>md5</h3>
<pre> md5($text)
</pre>
<p>If Digest::MD5 is installed, returns the md5_base64 for $text, otherwise returns the empty string.</p> <h3>log</h3>
<pre> $self-&gt;log(@msg)
</pre>
<p>For HTML::Template::Compiled developers, print log from @msg to STDERR.</p> <h2>ESCAPING FUNCTIONS</h2> <h3>escape_html</h3>
<pre>  my $escaped_html = escape_html($raw_html);
</pre>
<p>HTML-escapes the input string (only &amp;, &quot;, single quotes, &quot;&lt;&quot; and &quot;&quot;&gt; and returns it;</p> <h3>escape_html_all</h3>
<pre>  my $escaped_html = escape_html_all($raw_html);
</pre>
<p>HTML-escapes the input string (with HTML::Entities) and returns it;</p> <h3>escape_uri</h3>
<pre>  my $escaped_uri = escape_uri($raw_uri);
</pre>
<p>URI-escapes the input string and returns it;</p> <h3>escape_js</h3>
<pre>  my $escaped_js = escape_js($raw_js);
</pre>
<p>JavaScript-escapes the input string and returns it;</p> <h3>escape_ijson</h3>
<pre>  my $escaped_js = escape_ijson($raw_js);
</pre>
<p>JavaScript-escapes the input string except for the apostrophe and returns it, so it can be used within a JSON element.</p>
