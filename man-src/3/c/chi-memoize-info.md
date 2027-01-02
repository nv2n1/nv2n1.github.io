---
title: "CHI::Memoize::Info(3)"
name: "chi-memoize-info"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chi-memoize-info/"
description: "CHI::Memoize::Info – Information about a memoized function"
---

<p>CHI::Memoize::Info – Information about a memoized function</p> <h2>VERSION</h2>
<p>version 0.07</p> <h2>SYNOPSIS</h2>
<pre><code>    use CHI::Memoize qw(:all);
    memoize('func');
    # then
    my $info = memoized('func');
    
    # The CHI cache where memoize results are stored
    #
    my $cache = $info-&gt;cache;
    $cache-&gt;clear;
    # The original function, and the new wrapped function
    #
    my $orig = $info-&gt;orig;
    my $wrapped = $info-&gt;wrapped;</code></pre><h2>METHODS</h2>
<dl> 
<dt>cache</dt> 
<dd>The CHI cache where memoize results are stored for this function</dd> 
<dt>orig</dt> 
<dd>The original code reference when &quot;memoize&quot; was called</dd> 
<dt>wrapped</dt> 
<dd>The wrapped code reference that &quot;memoize&quot; created</dd>
</dl> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
