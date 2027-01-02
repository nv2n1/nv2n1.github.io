---
title: "KinoSearch1::Highlight::SimpleHTMLFormatter(3)"
name: "kinosearch1-highlight-simplehtmlformatter"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-highlight-simplehtmlformatter/"
description: "KinoSearch1::Highlight::SimpleHTMLFormatter – surround highlight bits with tags"
---

<p>KinoSearch1::Highlight::SimpleHTMLFormatter – surround highlight bits with tags</p> <h2>SYNOPSIS</h2>
<pre><code>    my $formatter = KinoSearch1::Highlight::SimpleHTMLFormatter-&gt;new(
        pre_tag  =&gt; '&lt;i&gt;',
        post_tag =&gt; '&lt;/i&gt;',
    );
    # returns "&lt;i&gt;foo&lt;/i&gt;"
    my $highlighted = $formatter-&gt;highlight("foo");</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of KinoSearch1::Highlight::Formatter highlights text by surrounding it with HTML &quot;strong&quot; tags.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Constructor. Takes hash-style params.</p>

<pre>    my $formatter = KinoSearch1::Highlight::SimpleHTMLFormatter-&gt;new(
        pre_tag =&gt;  '*', # default: '&lt;strong&gt;'
        post_tag =&gt; '*', # default: '&lt;/strong&gt;'
    );
</pre>
<ul> <li><b>pre_tag</b> - a string which will be inserted immediately prior to the highlightable text, typically to accentuate it. If you don't want highlighting, set both &quot;pre_tag&quot; and &quot;post_tag&quot; to ''.</li> <li><b>post_tag</b> - a string which will be inserted immediately after the highlightable text.</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
