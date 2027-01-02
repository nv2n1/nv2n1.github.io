---
title: "CHI::Driver::RawMemory(3)"
name: "chi-driver-rawmemory"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chi-driver-rawmemory/"
description: "CHI::Driver::RawMemory – In-process memory cache that stores direct references"
---

<p>CHI::Driver::RawMemory – In-process memory cache that stores direct references</p> <h2>VERSION</h2>
<p>version 0.61</p> <h2>SYNOPSIS</h2>
<pre><code>    use CHI;
    my $hash = {};
    my $cache = CHI-&gt;new( driver =&gt; 'RawMemory', datastore =&gt; $hash );
    my $cache = CHI-&gt;new( driver =&gt; 'RawMemory', global =&gt; 1 );
    my $cache = CHI-&gt;new( driver =&gt; 'RawMemory', global =&gt; 0 );</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of CHI::Driver::Memory that stores references to data structures directly instead of serializing / deserializing. This makes the cache faster at getting and setting complex data structures, but unlike most drivers, modifications to the original data structure <i>will</i> affect the data structure stored in the cache, and vice versa. e.g.</p>

<pre>    my $cache = CHI-&gt;new( driver =&gt; 'Memory', global =&gt; 1 );
    my $lst = ['foo'];
    $cache-&gt;set('key' =&gt; $lst);   # serializes $lst before storing
    $cache-&gt;get('key');   # returns ['foo']
    $lst-&gt;[0] = 'bar';
    $cache-&gt;get('key');   # returns ['foo']
    my $cache = CHI-&gt;new( driver =&gt; 'RawMemory', global =&gt; 1 );
    my $lst = ['foo'];
    $cache-&gt;set('key' =&gt; $lst);   # stores $lst directly
    $cache-&gt;get('key');   # returns ['foo']
    $lst-&gt;[0] = 'bar';
    $cache-&gt;get('key');   # returns ['bar']!
</pre> <h2>CONSTRUCTOR OPTIONS</h2>
<p>Same as CHI::Driver::Memory.</p> <h2>SIZE AWARENESS</h2>
<p>For the purpose of size-awareness, all items count as size 1 for this driver. (Because data structures are not serialized, there's no good way to determine their size.)</p>

<pre>    # Keep a maximum of 10 items in cache
    #
    my $cache = CHI-&gt;new( driver =&gt; 'RawMemory', datastore =&gt; {}, max_size =&gt; 10 );
</pre> <h2>ACKNOWLEDGMENTS</h2>
<p>Thanks to Yuval Kogman whose Cache::Ref inspired me to do this.</p> <h2>SEE ALSO</h2>
<p>CHI::Driver::Memory, CHI</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
