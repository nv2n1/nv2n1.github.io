---
title: "Audio::APE(3)"
name: "audio-ape"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-ape/"
description: "Audio::APE – An object-oriented interface to Monkey's Audio file information and APE tag fields."
---

<p>Audio::APE – An object-oriented interface to Monkey's Audio file information and APE tag fields.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Audio::APE;
    my $mac = Audio::APE-&gt;new("song.ape");
    foreach (keys %$mac) {
        print "$_: $mac-&gt;{$_}\n";
    }
    my $macTags = $mac-&gt;tags();
    foreach (keys %$macTags) {
        print "$_: $macTags-&gt;{$_}\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module returns a hash containing basic information about a Monkey's Audio file, as well as tag information contained in the Monkey's Audio file's APE tags.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>•</dt> 
<dd>new( $filename ) <p>Opens a Monkey's Audio file, ensuring that it exists and is actually an Monkey's Audio stream, then loads the information and comment fields.</p> </dd>
</dl> <h2>INSTANCE METHODS</h2>
<ul> <li>info( [$key] ) <p>Returns a hashref containing information about the Monkey's Audio file from the file's information header.</p> <p>The optional parameter, key, allows you to retrieve a single value from the info hash. Returns &quot;undef&quot; if the key is not found.</p> </li> <li>tags( [$key] ) <p>Returns a hashref containing tag keys and values of the Monkey's Audio file from the file's APE tags.</p> <p>The optional parameter, key, allows you to retrieve a single value from the tag hash. Returns &quot;undef&quot; if the key is not found.</p> </li>
</ul> <h2>NOTE</h2>
<p>This module is now a wrapper around Audio::Scan.</p> <h2>SEE ALSO</h2>
<p>&lt;http://www.monkeysaudio.com/&gt;, Audio::Scan</p> <h2>AUTHOR</h2>
<p>Dan Sully, &lt;daniel@cpan.org&gt;</p>
<p>Kevin Deane-Freeman, &lt;kevindf at shaw dot ca&gt;, based on other work by Erik Reckase, &lt;cerebusjam at hotmail dot com&gt;, and Dan Sully, &lt;daniel@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004, Kevin Deane-Freeman. Copyright (c) 2005-2007, Dan Sully &amp; Slim Devices. Copyright (c) 2007-2010, Dan Sully.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.2 or, at your option, any later version of Perl 5 you may have available.</p>
