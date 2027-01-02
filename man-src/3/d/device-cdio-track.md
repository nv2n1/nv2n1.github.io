---
title: "Device::Cdio::Track(3)"
name: "device-cdio-track"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-cdio-track/"
description: "Device::Cdio::Track – Class for track aspects of Device::Cdio."
---

<p>Device::Cdio::Track – Class for track aspects of Device::Cdio.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Device::Cdio::Device;
    use Device::Cdio::Track;
    $device = Device::Cdio::Device-&gt;new(-source=&gt;'/dev/cdrom');
    $track  = $device-&gt;get_last_track();
    print "track: %d, last lsn: %d\n", $track-&gt;{track}, track-&gt;get_last_lsn();
    $track = $device-&gt;get_first_track();
    $format = $rackt-&gt;get_format();</code></pre><h2>METHODS</h2> <h3>new</h3>
<pre>  new(device, track)-&gt;object
</pre>
<p>Creates a new track object.</p> <h3>get_audio_channels</h3>
<pre>  get_audio_channels(cdio, track)-&gt;int
</pre>
<p>Return number of channels in track: 2 or 4. Not meaningful if track is not an audio track. -1 is returned on error and -2 if the driver doesn't support the operation.</p> <h3>get_copy_permit</h3>
<pre>  get_copy_permit(cdio, track)-&gt;int
</pre>
<p>Return copy protection status on a track. Is this meaningful not an audio track?</p> <h3>get_format</h3>
<pre>  get_format()-&gt;$format
</pre>
<p>Get the format (e.g. 'audio', 'mode2', 'mode1') of track.</p> <h3>get_last_lsn</h3>
<pre>  get_last_lsn()-&gt;lsn
</pre>
<p>Return the ending LSN for a track $perlcdio::INVALID_LSN is returned on error.</p> <h3>get_lba</h3>
<pre>  get_lba()-&gt;lba
</pre>
<p>Return the starting LBA for a track $perlcdio::INVALID_LBA is returned on error.</p> <h3>get_lsn</h3>
<pre>  get_lsn()-&gt;lsn
</pre>
<p>Return the starting LSN for a track $perlcdio::INVALID_LSN is returned on error.</p> <h3>get_msf</h3>
<pre>  get_msf()
</pre>
<p>Return the starting MSF (minutes/secs/frames) for track number track. Track numbers usually start at something greater than 0, usually 1.</p>
<p>Returns string of the form mm:ss:ff if all good, or string 'error' on error.</p> <h3>get_preemphasis</h3>
<pre>  get_preemphasis()-&gt;result
</pre>
<p>Get linear preemphasis status on an audio track. This is not meaningful if not an audio track?</p> <h3>get_track_sec_count</h3>
<p>item <b>get_track_sec_count()</b>-&gt;int Get the number of sectors between this track an the next. This includes any pregap sectors before the start of the next track. Track numbers usually start at something greater than 0, usually 1.</p>
<p>$perlcdio::INVALID_LSN is returned on error.</p> <h3>is_track_green</h3>
<pre>  is_track_green(cdio, track) -&gt; bool
</pre>
<p>Return True if we have XA data (green, mode2 form1) or XA data (green, mode2 form2). That is track begins:</p>

<pre>  sync - header - subheader
  12     4      -  8
</pre> <h3>get_track_isrc</h3>
<p>$isrc = $track-&gt;get_track_isrc($insert_dashes=0);</p>
<p>Returns an empty string or the International Standard Recording Code. Which is presented in 4 hyphen-separated substrings: &quot;CC-XXX-YY-NNNNN&quot;</p>
<p>&quot;CC&quot; two-character ISO 3166-1 alpha-2 country code &quot;XXX&quot; is a three character alphanumeric registrant code &quot;YY&quot; is the last two digits of the year of registration <br/> (NB not necessarily the date the recording was made) &quot;NNNNN&quot; is a unique 5-digit number identifying the particular sound recording.</p> <h3>set_track</h3>
<pre>  set_track(track_num)
</pre>
<p>Set a new track number.</p> <h2>SEE ALSO</h2>
<p>Device::Cdio is the top-level module, Device::Cdio::Device is a class device objects, and Device::Cdio::ISO9660 for working with ISO9660 systems.</p>
<p>perlcdio is the lower-level interface to libcdio.</p>
<p>&lt;http://www.gnu.org/software/libcdio/doxygen/track_8h.html&gt; is documentation via doxygen of &quot;libiso9660&quot;.</p> <h2>AUTHORS</h2>
<p>Rocky Bernstein</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2012, 2017 Rocky Bernstein &lt;rocky@cpan.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see The GNU General Public License &lt;http://www.gnu.org/licenses/#GPL&gt;.</p>
