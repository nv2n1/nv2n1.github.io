---
title: "HTML::Template::Compiled::Classic(3)"
name: "html-template-compiled-classic"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-template-compiled-classic/"
description: "HTML::Template::Compiled::Classic – Provide the classic functionality like HTML::Template"
---

<p>HTML::Template::Compiled::Classic – Provide the classic functionality like HTML::Template</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTML::Template::Compiled::Classic compatible =&gt; 1;
    my $htcc = HTML::Template::Compiled::Classic-&gt;new(
        # usual parameters for HTML::Template::Compiled
    );</code></pre><h2>DESCRIPTION</h2>
<p>This class provides features which can not be used together with features from HTML::Template::Compiled. These are:</p>
<dl> 
<dt>dots in TMPL_VARs</dt> 
<dd>If you want to use  <pre>  &lt;TMPL_VAR NAME=&quot;some.var.with.dots&quot;&gt;
    </pre> <p>you cannot use the dot-feature</p>  <pre>  &lt;TMPL_VAR NAME=&quot;some.hash.keys&quot;&gt;
    </pre> <p>at the same time.</p> </dd> 
<dt>Subref variables</dt> 
<dd>In HTML::Template, the following works:  <pre>    my $ht = HTML::Template-&gt;new(
        scalarref =&gt; \&quot;&lt;TMPL_VAR foo&gt;&quot;,
    );
    $ht-&gt;param(foo =&gt; sub { return &quot;bar&quot; });
    print $ht-&gt;output; # prints 'bar'
    </pre> <p>This doesn't work in HTML::Template::Compiled (in the past it did, but as of HTC version 0.70 it won't any more, sorry).</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>compiler_class</dt> 
<dd>returns HTML::Template::Compiled::Compiler::Classic</dd> 
<dt>validate_var</dt> 
<dd>gets the var name (parsed out of &quot;NAME=&quot;foo.bar&quot;&quot; and returns if the string is a valid var name</dd>
</dl>
