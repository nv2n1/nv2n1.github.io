---
title: "Audio::FLAC::Header(3)"
name: "audio-flac-header"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-flac-header/"
description: "Audio::FLAC::Header – interface to FLAC header metadata."
---

<p>Audio::FLAC::Header – interface to FLAC header metadata.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Audio::FLAC::Header;
        my $flac = Audio::FLAC::Header-&gt;new("song.flac");
        my $info = $flac-&gt;info();
        foreach (keys %$info) {
                print "$_: $info-&gt;{$_}\n";
        }
        my $tags = $flac-&gt;tags();
        foreach (keys %$tags) {
                print "$_: $tags-&gt;{$_}\n";
        }</code></pre><h2>DESCRIPTION</h2>
<p>This module returns a hash containing basic information about a FLAC file, a representation of the embedded cue sheet if one exists, as well as tag information contained in the FLAC file's Vorbis tags. There is no complete list of tag keys for Vorbis tags, as they can be defined by the user; the basic set of tags used for FLAC files include:</p>

<pre>        ALBUM
        ARTIST
        TITLE
        DATE
        GENRE
        TRACKNUMBER
        COMMENT
</pre>
<p>The information returned by Audio::FLAC::info is keyed by:</p>

<pre>        MINIMUMBLOCKSIZE
        MAXIMUMBLOCKSIZE
        MINIMUMFRAMESIZE
        MAXIMUMFRAMESIZE
        TOTALSAMPLES
        SAMPLERATE
        NUMCHANNELS
        BITSPERSAMPLE
        MD5CHECKSUM
</pre>
<p>Information stored in the main hash that relates to the file itself or is calculated from some of the information fields is keyed by:</p>

<pre>        trackLengthMinutes      : minutes field of track length
        trackLengthSeconds      : seconds field of track length
        trackLengthFrames       : frames field of track length (base 75)
        trackTotalLengthSeconds : total length of track in fractional seconds
        bitRate                 : average bits per second of file
        fileSize                : file size, in bytes
</pre> <h2>CONSTRUCTORS</h2> <h3>&quot;new ($filename)&quot;</h3>
<p>Opens a FLAC file, ensuring that it exists and is actually an FLAC stream, then loads the information and comment fields.</p> <h2>INSTANCE METHODS</h2>
<ul> <li>info( [$key] ) <p>Returns a hashref containing information about the FLAC file from the file's information header.</p> <p>The optional parameter, key, allows you to retrieve a single value from the info hash. Returns &quot;undef&quot; if the key is not found.</p> </li> <li>tags( [$key] ) <p>Returns a hashref containing tag keys and values of the FLAC file from the file's Vorbis Comment header.</p> <p>The optional parameter, key, allows you to retrieve a single value from the tag hash. Returns &quot;undef&quot; if the key is not found.</p> </li> <li>cuesheet( ) <p>Returns an arrayref which contains a textual representation of the cuesheet metada block. Each element in the array corresponds to one line in a .cue file. If there is no cuesheet block in this FLAC file the array will be empty. The resulting cuesheet should match the output of metaflac's --export-cuesheet-to option, with the exception of the FILE line, which includes the actual file name instead of &quot;dummy.wav&quot;.</p> </li> <li>seektable( ) <p>Returns the seektable. Currently disabled for performance.</p> </li> <li>application( $appId ) <p>Returns the application block for the passed id.</p> </li> <li>picture( [$type ] ) <p>Returns a hash containing data from a PICTURE block if found.</p> <p>Defaults to type 3 - &quot;Front Cover&quot;</p> <p>When the passed variable is 'all', an array of hashes containing picture data from all PICTURE blocks is returned. Allows for multiple instances of the same picture type.</p> </li> <li>set_separator( ) <p>For multi-value ID3 tags, set the separator string. Defaults to '/'</p> </li> <li>vendor_string( ) <p>Returns the vendor string.</p> </li> <li>set_vendor_string( $string ) <p>Set the vendor string. Will be written on <b>write()</b></p> </li> <li>write( ) <p>Writes the current contents of the tag hash to the FLAC file, given that there's enough space in the header to do so. If there's insufficient space available (using pre-existing padding), the file will remain unchanged, and the function will return a zero value.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>&lt;http://flac.sourceforge.net/format.html&gt;</p> <h2>AUTHORS</h2>
<p>Dan Sully, &lt;daniel@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Pure perl code Copyright (c) 2003-2004, Erik Reckase.</p>
<p>Pure perl code Copyright (c) 2003-2007, Dan Sully &amp; Slim Devices. Pure perl code Copyright (c) 2008-2009, Dan Sully</p>
<p>XS code Copyright (c) 2004-2007, Dan Sully &amp; Slim Devices. XS code Copyright (c) 2008-2009, Dan Sully</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.2 or, at your option, any later version of Perl 5 you may have available.</p>
