---
title: "MusicBrainz::DiscID(3)"
name: "musicbrainz-discid"
section: "3"
letter: "m"
url: "/docs/linux/man/3-musicbrainz-discid/"
description: "MusicBrainz::DiscID – Perl interface for the MusicBrainz libdiscid library"
---

<p>MusicBrainz::DiscID – Perl interface for the MusicBrainz libdiscid library</p> <h2>SYNOPSIS</h2>
<pre><code>  use MusicBrainz::DiscID;
  my $discid = MusicBrainz::DiscID-&gt;new();
  if ( $disc-&gt;read() == 0 ) {
      print STDERR "Error: " . $discid-&gt;error_msg() . "\n";
      exit(1);
  }
  print "DiscID: " . $discid-&gt;id() . "\n";</code></pre><h2>DESCRIPTION</h2>
<p>MusicBrainz::DiscID is a class to calculate a MusicBrainz DiscID from an audio CD in the drive. The coding style is slightly different to the C interface to libdiscid, because it makes use of perl's Object Oriented functionality.</p>
<dl> 
<dt><b>MusicBrainz::DiscID::default_device()</b></dt> 
<dd>Returns a device string for the default device for this platform.</dd> 
<dt>MusicBrainz::DiscID::new( [$device] )</dt> 
<dd>Construct a new DiscID object. <p>As an optional argument the name of the device to read the ID from may be given. If you don't specify a device here you can later read the ID with the read method.</p> </dd> 
<dt>$discid-&gt;<b>error_msg()</b></dt> 
<dd>Return a human-readable error message of the last error that occurred.</dd> 
<dt>$discid-&gt;<b>first_track_num()</b></dt> 
<dd>Return the number of the first track on this disc (usually 1). Returns undef if no ID was yet read.</dd> 
<dt>$discid-&gt;<b>last_track_num()</b></dt> 
<dd>Return the number of the last track on this disc.</dd> 
<dt>$discid-&gt;<b>id()</b></dt> 
<dd>Returns the DiscID as a string. Returns undef if no ID was yet read.</dd> 
<dt>$discid-&gt;<b>last_track_num()</b></dt> 
<dd>Return the number of the last track on this disc. Returns undef if no ID was yet read.</dd> 
<dt>$discid-&gt;put( $first_track, $sectors, $offset1, $offset2, ... )</dt> 
<dd>This function may be used if the TOC has been read earlier and you want to calculate the disc ID afterwards, without accessing the disc drive.</dd> 
<dt>$discid-&gt;read( [$device] )</dt> 
<dd>Read the disc ID from the given device. If no device is given the default device of the platform will be used. On error, this function returns false and sets the error message which you can access $discid-&gt;<b>error_msg()</b>.</dd> 
<dt>$discid-&gt;<b>sectors()</b></dt> 
<dd>Return the length of the disc in sectors. Returns undef if no ID was yet read.</dd> 
<dt>$discid-&gt;<b>submission_url()</b></dt> 
<dd>Returns a submission URL for the DiscID as a string. Returns undef if no ID was yet read.</dd> 
<dt>$discid-&gt;track_length( $track_num )</dt> 
<dd>Return the length of a track in sectors.</dd> 
<dt>$discid-&gt;track_offset( $track_num )</dt> 
<dd>Return the sector offset of a track.</dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;http://musicbrainz.org/doc/libdiscid&gt;</p> <h2>AUTHOR</h2>
<p>Nicholas J. Humfrey &lt;njh@aelius.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>The MIT License (MIT)</p>
<p>Copyright (c) 2009-2019 Nicholas J Humfrey</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
