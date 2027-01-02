---
title: "gnupod_addsong(1)"
name: "gnupod_addsong"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnupod_addsong/"
description: "gnupod_addsong.pl – manual page for gnupod_addsong.pl 1.00"
---

<p>gnupod_addsong.pl – manual page for gnupod_addsong.pl 1.00</p> <h2>SYNOPSIS</h2>
<pre><code>gnupod_addsong.pl [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>Upload Music to the iPod. This Version can read MP3 AAC/ALAC (no DRM) and PCM (aka .wav) files. It can even read FLAC files if Audio::FLAC is aviable and the --decode switch was used. (Note: The iPod can't play FLAC files, in this case, gnupod_addsong.pl converts the FLAC files 'on-the-fly' using 'flac')</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-m</b>, <b>--mount=DIRECTORY</b></dt> 
<dd>iPod mountpoint. Default is $IPOD_MOUNTPOINT</dd> 
<dt><b>-r</b>, <b>--restore</b></dt> 
<dd>Restore the iPod. Use this if your iPod is messed up. You will lose all playlists</dd> 
<dt><b>-d</b>, <b>--duplicate</b></dt> 
<dd>Allow duplicate files. Per default, gnupod_addsong.pl checks for duplicate files. Use this switch to disable the check.</dd> 
<dt><b>-p</b>, <b>--playlist=NAME</b></dt> 
<dd>Add songs to this playlist</dd> 
<dt><b>--disable-v1</b></dt> 
<dd>Do not read ID3v1 Tags</dd> 
<dt><b>--disable-v2</b></dt> 
<dd>Do not read ID3v2 Tags</dd> 
<dt><b>--decode=mp3|pcm|aac|aacbm</b></dt> 
<dd>Convert FLAC and OGG files On-The-Fly into choosen format and add them. You need the Perl modules 'Audio::FLAC::Header' for FLAC files and 'Ogg::Vorbis::Header::PurePerl' for OGG files. Lame is needed for MP3 Output and FAAC (&gt;= 1.24) is needed for AAC output. Btw: 'aacbm' means a Bookmark-AAC File (M4B) See <b>--reencode</b> to specify the quality of the output file.</dd> 
<dt><b>-e</b>, <b>--reencode=INT</b></dt> 
<dd>Re-encode while adding Files. 0=God / 9=Bad Quality. Lame is needed for MP3, FAAC for AAC (m4a).</dd> 
<dt><b>--set-title=STRING</b></dt> 
<dd>Force Title</dd> 
<dt><b>--set-artist=STRING</b></dt> 
<dd>Force Artist</dd> 
<dt><b>--set-album=STRING</b></dt> 
<dd>Force Album</dd> 
<dt><b>--set-genre=STRING</b></dt> 
<dd>Force Genre</dd> 
<dt><b>--set-rating=INT</b></dt> 
<dd>Force Rating: 0 = 0 starts / 20 = 1 star / 40 = 2 stars / 60 = 3 stars / 80 = 4 stars / 100 = 5 stars</dd> 
<dt><b>--set-playcount=INT</b></dt> 
<dd>Force Playcount</dd> 
<dt><b>--set-songnum</b></dt> 
<dd>Order songs on the iPod in the same order as they were added (= Overwrite songnum tag)</dd> 
<dt><b>--set-bookmarkable</b></dt> 
<dd>Set this song as bookmarkable (= Remember position)</dd> 
<dt><b>--set-shuffleskip</b></dt> 
<dd>Exclude this file in shuffle-mode</dd> 
<dt><b>--set-compilation</b></dt> 
<dd>Mark songs as being part of a compilation</dd> 
<dt><b>--min-vol-adj=INT</b></dt> 
<dd>Minimum volume adjustment done if ID3v2.4 RVA2 tags are found. Default is 0 (= Do nothing)</dd> 
<dt><b>--max-vol-adj=INT</b></dt> 
<dd>Maximum volume adjustment done if ID3v2.4 RVA2 tags are found. Default is 0 (= Do nothing) Using this two options, you can adjust the volume in the range -100% to +100%.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Adrian Ulrich</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gnupod@nongnu.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © Adrian Ulrich <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnupod</b> is maintained as a Texinfo manual. If the <b>info program</b> and <b>GNUpod</b> are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gnupod</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
