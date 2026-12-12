---

title: "riparrange(1)"
name: "riparrange"
section: "1"
letter: "r"
url: "/docs/linux/man/1-riparrange/"
description: "riparrange – FLAC file organiser"
---

<p> riparrange &#8211; FLAC file organiser</p>
<h2>SYNOPSIS</h2>
<p> <code>riparrange [-m|-c|-h] [-f] [-v] [-w] [-o format] &lt;file.flac&gt;</code> </p>
<h2>DESCRIPTION</h2>
<p> RipArrange is a tool for automatically moving flac files to a directory structure based upon Vorbis Comment tags. A format string is used to define how the comment tags are mapped into a filename and path. </p>
<p> The default operation is to just print what would be changed if the tool were to be ran with -m, -c or -h specified. </p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-m</code></dt>
<dd> Move/rename files to new location. This only works within a mount.</dd>
<dt><code>-c</code></dt>
<dd> Copy files to new location.</dd>
<dt><code>-h</code></dt>
<dd> Hard link files to new location. This only works within a filesystem.</dd>
<dt><code>-f</code></dt>
<dd> Remove existing destination files before operation.</dd>
<dt><code>-w</code>, <code>--w32-filenames</code></dt>
<dd> Covert characters that are illegal on Windows filesystems to UTF-8 alternatives. If accessing files over Samba, this prevents name mangling which can lose the file extension. Mapped characters are <code>*</code>, <code>?</code>, <code>&quot;</code> and <code>|</code> which are replaced by <code>ӿ</code>, <code>ʔ</code>, <code>¨</code> and <code>ǀ</code> respectively.</dd>
<dt><code>-v</code>, <code>--verbose</code></dt>
<dd> Output information about files which will not be moved because they are already in the correct location. Normally only things that would be changed are reported.</dd>
<dt><code>-o</code>, <code>--output-file</code> <i>format</i></dt>
<dd> Set the format used to produce output filenames and paths. This should be a string containing the following special tokens: </dd>
<p>&nbsp;%N&nbsp;=&nbsp;Track number&nbsp;(TRACKNUMBER)<br/>
&nbsp;%A&nbsp;=&nbsp;Track artist&nbsp;(ARTIST)<br/>
&nbsp;%a&nbsp;=&nbsp;Track artist sort name&nbsp;(ARTISTSORT)<br/>
&nbsp;%B&nbsp;=&nbsp;Album artist&nbsp;(ALBUMARTIST)<br/>
&nbsp;%b&nbsp;=&nbsp;Album artist sort name&nbsp;(ALBUMARTISTSORT)<br/>
&nbsp;%C&nbsp;=&nbsp;Track artist if present, else album artist<br/>
&nbsp;%c&nbsp;=&nbsp;Track artist sort name if present, else album artist sort name<br/>
&nbsp;%D&nbsp;=&nbsp;Album/CD name&nbsp;(ALBUM)<br/>
&nbsp;%T&nbsp;=&nbsp;Track name&nbsp;(TITLE)<br/>
&nbsp;%Y&nbsp;=&nbsp;Release type&nbsp;(MUSICBRAINZ_TYPE)<br/>
&nbsp;%%&nbsp;=&nbsp;A single percent sign </p>
<p> The release type is one of Albums, Audiobooks, Compilations, EPs, Interviews, Live, Remixes, Singles, Soundtracks, Spokenword and Other. </p>
<p> Slashes and colons in the &#8216;%&#8217; output fields are converted to UTF-8 equivalents to avoid creating subdirectories or causing problems with Windows shares mounted via Samba. Slashes and colons given in the format string will be literally preserved. </p>
</dl>
<h2>EXAMPLE</h2>
<p> The following command will re-arrange FLAC files found in the current directory, making a new directory structure under <i>/media/newmusic</i> containing hard links to the current files: </p>
<p>&nbsp;&nbsp;riparrange -h -f&nbsp;&quot;/media/newmusic/%Y/%B &#8211;&nbsp;%D/%N-%T.flac&quot;&nbsp;*.flac </p>
<p> <code>Find</code> and <code>xargs</code> can be used to call riparrange for files in different directories: </p>
<p>&nbsp;&nbsp;find&nbsp;/media/music/&nbsp;-name&nbsp;&quot;*.flac&quot;&nbsp;-print0 |<br/>
&nbsp;xargs -0 riparrange -h -f&nbsp;&quot;/media/newmusic/%Y/%B &#8211;&nbsp;%D/%N-%T.flac&quot;&nbsp;*.flac </p>
<h2>COPYRIGHT</h2>
<p> RipArrange, Copyright (C) 2013-2015 Michael C McTernan,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;mike [at] mcternan.uk </p>
<p> This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version. </p>
<h2>SEE ALSO</h2>
<p> <a href="/docs/linux/man/1-ripright/">ripright</a>(1) </p>
<p> <a rel="nofollow" href="http://www.mcternan.co.uk/ripright/">http://www.mcternan.co.uk/ripright/</a><br/>
 <a rel="nofollow" href="http://wiki.musicbrainz.org/MusicBrainz_Tag">http://wiki.musicbrainz.org/MusicBrainz_Tag</a> </p>
