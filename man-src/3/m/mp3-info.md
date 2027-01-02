---
title: "MP3::Info(3)"
name: "mp3-info"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mp3-info/"
description: "MP3::Info – Manipulate / fetch info from MP3 audio files"
---

<p>MP3::Info – Manipulate / fetch info from MP3 audio files</p> <h2>SYNOPSIS</h2>
<pre><code>        #!perl -w
        use MP3::Info;
        my $file = 'Pearls_Before_Swine.mp3';
        set_mp3tag($file, 'Pearls Before Swine', q"77's",
                'Sticks and Stones', '1990',
                q"(c) 1990 77's LTD.", 'rock &amp; roll');
        my $tag = get_mp3tag($file) or die "No TAG info";
        $tag-&gt;{GENRE} = 'rock';
        set_mp3tag($file, $tag);
        my $info = get_mp3info($file);
        printf "$file length is %d:%d\n", $info-&gt;{MM}, $info-&gt;{SS};
        my $mp3 = new MP3::Info $file;
        $mp3-&gt;title('Perls Before Swine');
        printf "$file length is %s, title is %s\n",
                $mp3-&gt;time, $mp3-&gt;title;</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>$mp3 = MP3::Info-&gt;new(FILE)</dt> 
<dd>OOP interface to the rest of the module. The same keys available via get_mp3info and get_mp3tag are available via the returned object (using upper case or lower case; but note that all-caps &quot;VERSION&quot; will return the module version, not the MP3 version). <p>Passing a value to one of the methods will set the value for that tag in the MP3 file, if applicable.</p> </dd> 
<dt>use_mp3_utf8([STATUS])</dt> 
<dd>Tells MP3::Info to (or not) return TAG info in UTF-8. TRUE is 1, FALSE is 0. Default is TRUE, if available. <p>Will only be able to turn it on if Encode is available. ID3v2 tags will be converted to UTF-8 according to the encoding specified in each tag; ID3v1 tags will be assumed Latin-1 and converted to UTF-8.</p> <p>Function returns status (TRUE/FALSE). If no argument is supplied, or an unaccepted argument is supplied, function merely returns status.</p> <p>This function is not exported by default, but may be exported with the &quot;:utf8&quot; or &quot;:all&quot; export tag.</p> </dd> 
<dt><b>use_winamp_genres()</b></dt> 
<dd>Puts WinAmp genres into @mp3_genres and %mp3_genres (adds 68 additional genres to the default list of 80). This is a separate function because these are non-standard genres, but they are included because they are widely used. <p>You can import the data structures with one of:</p>  <pre>        use MP3::Info qw(:genres);
        use MP3::Info qw(:DEFAULT :genres);
        use MP3::Info qw(:all);
    </pre> </dd> 
<dt>remove_mp3tag (FILE [, VERSION, BUFFER])</dt> 
<dd>Can remove ID3v1 or ID3v2 tags. VERSION should be 1 for ID3v1 (the default), 2 for ID3v2, and &quot;ALL&quot; for both. <p>For ID3v1, removes last 128 bytes from file if those last 128 bytes begin with the text 'TAG'. File will be 128 bytes shorter.</p> <p>For ID3v2, removes ID3v2 tag. Because an ID3v2 tag is at the beginning of the file, we rewrite the file after removing the tag data. The buffer for rewriting the file is 4MB. BUFFER (in bytes) ca change the buffer size.</p> <p>Returns the number of bytes removed, or -1 if no tag removed, or undef if there is an error.</p> </dd> 
<dt>set_mp3tag (FILE, TITLE, ARTIST, ALBUM, YEAR, COMMENT, GENRE [, TRACKNUM])</dt> 
 
<dt>set_mp3tag (FILE, $HASHREF)</dt> 
<dd>Adds/changes tag information in an MP3 audio file. Will clobber any existing information in file. <p>Fields are TITLE, ARTIST, ALBUM, YEAR, COMMENT, GENRE. All fields have a 30-byte limit, except for YEAR, which has a four-byte limit, and GENRE, which is one byte in the file. The GENRE passed in the function is a case-insensitive text string representing a genre found in @mp3_genres.</p> <p>Will accept either a list of values, or a hashref of the type returned by &quot;get_mp3tag&quot;.</p> <p>If TRACKNUM is present (for ID3v1.1), then the COMMENT field can only be 28 bytes.</p> <p>ID3v2 support may come eventually. Note that if you set a tag on a file with ID3v2, the set tag will be for ID3v1[.1] only, and if you call &quot;get_mp3tag&quot; on the file, it will show you the (unchanged) ID3v2 tags, unless you specify ID3v1.</p> </dd> 
<dt>get_mp3tag (FILE [, VERSION, RAW_V2, APE2])</dt> 
<dd>Returns hash reference containing tag information in MP3 file. The keys returned are the same as those supplied for &quot;set_mp3tag&quot;, except in the case of RAW_V2 being set. <p>If VERSION is 1, the information is taken from the ID3v1 tag (if present). If VERSION is 2, the information is taken from the ID3v2 tag (if present). If VERSION is not supplied, or is false, the ID3v1 tag is read if present, and then, if present, the ID3v2 tag information will override any existing ID3v1 tag info.</p> <p>If RAW_V2 is 1, the raw ID3v2 tag data is returned, without any manipulation of text encoding. The key name is the same as the frame ID (ID to name mappings are in the global %v2_tag_names).</p> <p>If RAW_V2 is 2, the ID3v2 tag data is returned, manipulating for Unicode if necessary, etc. It also takes multiple values for a given key (such as comments) and puts them in an arrayref.</p> <p>If APE is 1, an APE tag will be located before all other tags.</p> <p>If the ID3v2 version is older than ID3v2.2.0 or newer than ID3v2.4.0, it will not be read.</p> <p>Strings returned will be in Latin-1, unless UTF-8 is specified (use_mp3_utf8), (unless RAW_V2 is 1).</p> <p>Also returns a TAGVERSION key, containing the ID3 version used for the returned data (if TAGVERSION argument is 0, may contain two versions).</p> </dd> 
<dt>get_mp3info (FILE)</dt> 
<dd>Returns hash reference containing file information for MP3 file. This data cannot be changed. Returned data:  <pre>        VERSION         MPEG audio version (1, 2, 2.5)
        LAYER           MPEG layer description (1, 2, 3)
        STEREO          boolean for audio is in stereo
        VBR             boolean for variable bitrate
        BITRATE         bitrate in kbps (average for VBR files)
        FREQUENCY       frequency in kHz
        SIZE            bytes in audio stream
        OFFSET          bytes offset that stream begins
        SECS            total seconds
        MM              minutes
        SS              leftover seconds
        MS              leftover milliseconds
        TIME            time in MM:SS
        COPYRIGHT       boolean for audio is copyrighted
        PADDING         boolean for MP3 frames are padded
        MODE            channel mode (0 = stereo, 1 = joint stereo,
                        2 = dual channel, 3 = single channel)
        FRAMES          approximate number of frames
        FRAME_LENGTH    approximate length of a frame
        VBR_SCALE       VBR scale from VBR header
    </pre> <p>On error, returns nothing and sets $@.</p> </dd>
</dl> <h2>TROUBLESHOOTING</h2>
<p>If you find a bug, please send me a patch (see the project page in &quot;SEE ALSO&quot;). If you cannot figure out why it does not work for you, please put the MP3 file in a place where I can get it (preferably via FTP, or HTTP, or .Mac iDisk) and send me mail regarding where I can get the file, with a detailed description of the problem.</p>
<p>If I download the file, after debugging the problem I will not keep the MP3 file if it is not legal for me to have it. Just let me know if it is legal for me to keep it or not.</p> <h2>TODO</h2>
<dl> 
<dt>ID3v2 Support</dt> 
<dd>Still need to do more for reading tags, such as using Compress::Zlib to decompress compressed tags. But until I see this in use more, I won't bother. If something does not work properly with reading, follow the instructions above for troubleshooting. <p>ID3v2 <i>writing</i> is coming soon.</p> </dd> 
<dt>Get data from scalar</dt> 
<dd>Instead of passing a file spec or filehandle, pass the data itself. Would take some work, converting the seeks, etc.</dd> 
<dt>Padding bit ?</dt> 
<dd>Do something with padding bit.</dd> 
<dt>Test suite</dt> 
<dd>Test suite could use a bit of an overhaul and update. Patches very welcome.</dd>
</dl> <ul> <li>Revamp getset.t. Test all the various get_mp3tag args.</li> <li>Test Unicode.</li> <li>Test OOP API.</li> <li>Test error handling, check more for missing files, bad MP3s, etc.</li>
</ul> 
<dl> 
<dt>Other VBR</dt> 
<dd>Right now, only Xing VBR is supported.</dd>
</dl> <h2>THANKS</h2>
<p>Edward Allen, Vittorio Bertola, Michael Blakeley, Per Bolmstedt, Tony Bowden, Tom Brown, Sergio Camarena, Chris Dawson, Kevin Deane-Freeman, Anthony DiSante, Luke Drumm, Kyle Farrell, Jeffrey Friedl, brian d foy, Ben Gertzfield, Brian Goodwin, Andy Grundman, Todd Hanneken, Todd Harris, Woodrow Hill, Kee Hinckley, Roman Hodek, Ilya Konstantinov, Peter Kovacs, Johann Lindvall, Alex Marandon, Peter Marschall, michael, Trond Michelsen, Dave O'Neill, Christoph Oberauer, Jake Palmer, Andrew Phillips, David Reuteler, John Ruttenberg, Matthew Sachs, scfc_de, Hermann Schwaerzler, Chris Sidi, Roland Steinbach, Brian S. Stephan, Stuart, Dan Sully, Jeffery Sumler, Predrag Supurovic, Bogdan Surdu, Pierre-Yves Thoulon, tim, Pass F. B. Travis, Tobias Wagener, Ronan Waide, Andy Waite, Ken Williams, Ben Winslow, Meng Weng Wong, Justin Fletcher.</p> <h2>CURRENT AUTHOR</h2>
<p>Dan Sully &lt;daniel | at | cpan.org&gt; &amp; Logitech.</p> <h2>AUTHOR EMERITUS</h2>
<p>Chris Nandor &lt;pudge@pobox.com&gt;, http://pudge.net/</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2008 Dan Sully &amp; Logitech. All rights reserved.</p>
<p>Copyright (c) 1998-2005 Chris Nandor. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Logitech/Slim Devices</dt> 
<dd> <pre>        http://www.slimdevices.com/
    </pre> </dd> 
<dt>mp3tools</dt> 
<dd> <pre>        http://www.zevils.com/linux/mp3tools/
    </pre> </dd> 
<dt>mpgtools</dt> 
<dd> <pre>        http://www.dv.co.yu/mpgscript/mpgtools.htm
        http://www.dv.co.yu/mpgscript/mpeghdr.htm
    </pre> </dd> 
<dt>mp3tool</dt> 
<dd> <pre>        http://www.dtek.chalmers.se/~d2linjo/mp3/mp3tool.html
    </pre> </dd> 
<dt>ID3v2</dt> 
<dd> <pre>        http://www.id3.org/
    </pre> </dd> 
<dt>Xing Variable Bitrate</dt> 
<dd> <pre>        http://www.xingtech.com/support/partner_developer/mp3/vbr_sdk/
    </pre> </dd> 
<dt>MP3Ext</dt> 
<dd> <pre>        http://rupert.informatik.uni-stuttgart.de/~mutschml/MP3ext/
    </pre> </dd> 
<dt>Xmms</dt> 
<dd> <pre>        http://www.xmms.org/
    </pre> </dd>
</dl>
