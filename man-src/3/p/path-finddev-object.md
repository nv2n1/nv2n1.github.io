---
title: "Path::FindDev::Object(3)"
name: "path-finddev-object"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-finddev-object/"
description: "Path::FindDev::Object – Object oriented guts to FindDev"
---

<p>Path::FindDev::Object – Object oriented guts to FindDev</p> <h2>VERSION</h2>
<p>version v0.5.3</p> <h2>SYNOPSIS</h2>
<pre><code>    require Path::FindDev::Object;
    my $finder = Path::FindDev::Object-&gt;new();
    my $dev = $finder-&gt;find_dev($path);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the innards of &quot;Path::FindDev&quot;, and is only recommended for use if the Exporter &quot;API&quot; is insufficient for your needs.</p> <h2>METHODS</h2> <h3>&quot;has_set&quot;</h3>
<p>Determines if the &quot;set&quot; attribute exists</p> <h3>&quot;has_uplevel_max&quot;</h3>
<p>Determines if the &quot;uplevel_max&quot; attribute is provided.</p> <h3>&quot;find_dev&quot;</h3>
<p>Find a parent at, or above $OtherPath that resembles a &quot;devel&quot; directory.</p>

<pre>    my $path = $object-&gt;find_dev( $OtherPath );
</pre> <h2>ATTRIBUTES</h2> <h3>&quot;set&quot;</h3>
<p><b>(optional)</b></p>
<p>The &quot;Path::IsDev::HeuristicSet&quot; subclass for your desired Heuristics.</p> <h3>&quot;uplevel_max&quot;</h3>
<p>If provided, limits the number of &quot;uplevel&quot; iterations done.</p>
<p>( that is, limits the number of times it will step up the hierarchy )</p> <h3>&quot;nest_retry&quot;</h3>
<p>The number of &quot;dev&quot; directories to &quot;ignore&quot; in the hierarchy.</p>
<p>This is provided in the event you have a &quot;dev&quot; directory within a &quot;dev&quot; directory, and you wish to resolve an outer directory instead of an inner one.</p>
<p>By default, this is 0, or &quot;stop at the first &quot;dev&quot; directory&quot;</p> <h3>&quot;isdev&quot;</h3>
<p>The &quot;Path::IsDev&quot; object that checks nodes for &quot;dev&quot;-ishness.</p> <h2>PRIVATE METHODS</h2> <h3>&quot;_instance_id&quot;</h3>
<p>An opportunistic sequence number for help with debug messages.</p>
<p>Note: This is not guaranteed to be unique per instance, only guaranteed to be constant within the life of the object.</p>
<p>Based on &quot;refaddr&quot;, and giving out new ids when new &quot;refaddr&quot;'s are seen.</p>

<pre>    my $id = $object-&gt;_instance_id;
</pre> <h3>&quot;BUILD&quot;</h3>
<p>&quot;BUILD&quot; is an implementation detail of &quot;Moo&quot;/&quot;Moose&quot;.</p>
<p>This module hooks &quot;BUILD&quot; to give a self report of the object to *STDERR after &quot;-&gt;new&quot; when under $DEBUG</p> <h3>&quot;_debug&quot;</h3>
<p>The debugger callback.</p>

<pre>    export PATH_FINDDEV_DEBUG=1
</pre>
<p>to get debug info.</p>

<pre>    $object-&gt;_debug($message);
</pre> <h3>&quot;_error&quot;</h3>
<p>The error reporting callback.</p>

<pre>    $object-&gt;_error($message);
</pre> <h3>&quot;_step&quot;</h3>
<p>Inner code path of tree walking.</p>

<pre>    my ($dev_levels, $uplevels ) = (0,0);
    my $result = $object-&gt;_step( path($somepath), \$dev_levels, \$uplevels );
    $result-&gt;{type} eq 'stop'   # if flow control should end
    $result-&gt;{type} eq 'next'   # if flow control should ascend to parent
    $result-&gt;{type} eq 'found'  # if flow control has found the &quot;final&quot; dev directory
</pre> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
