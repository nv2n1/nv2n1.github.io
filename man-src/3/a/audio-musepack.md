---
title: "Audio::Musepack(3)"
name: "audio-musepack"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-musepack/"
description: "Audio::Musepack – An object-oriented interface to Musepack file information and APE tag fields."
---

<p>Audio::Musepack – An object-oriented interface to Musepack file information and APE tag fields.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Audio::Musepack;
    my $mpc = Audio::Musepack-&gt;new("song.mpc");
    my $mpcInfo = $mpc-&gt;info();
    foreach (keys %$mpcInfo) {
        print "$_: $mpcInfo-&gt;{$_}\n";
    }
    my $mpcTags = $mpc-&gt;tags();
    foreach (keys %$mpcTags) {
        print "$_: $mpcTags-&gt;{$_}\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module returns a hash containing basic information about a Musepack file, as well as tag information contained in the Musepack file's APE tags.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>•</dt> 
<dd>new( $filename ) <p>Opens a Musepack file, ensuring that it exists and is actually an Musepack stream, then loads the information and comment fields.</p> </dd>
</dl> <h2>INSTANCE METHODS</h2>
<ul> <li>info( [$key] ) <p>Returns a hashref containing information about the Musepack file from the file's information header.</p> <p>The optional parameter, key, allows you to retrieve a single value from the info hash. Returns &quot;undef&quot; if the key is not found.</p> </li> <li>tags( [$key] ) <p>Returns a hashref containing tag keys and values of the Musepack file from the file's APE tags.</p> <p>The optional parameter, key, allows you to retrieve a single value from the tag hash. Returns &quot;undef&quot; if the key is not found.</p> </li>
</ul> <h2>NOTE</h2>
<p>This module is now a wrapper around Audio::Scan.</p> <h2>SEE ALSO</h2>
<p>&lt;http://www.personal.uni-jena.de/~pfk/mpp/index2.html&gt;, Audio::Scan</p> <h2>AUTHOR</h2>
<p>Dan Sully, &lt;daniel@cpan.org&gt;</p>
<p>Original Author: Erik Reckase, &lt;cerebusjam at hotmail dot com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2006, Erik Reckase. Copyright (c) 2003-2007, Dan Sully &amp; Slim Devices. Copyright (c) 2003-2010, Dan Sully.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.2 or, at your option, any later version of Perl 5 you may have available.</p>
