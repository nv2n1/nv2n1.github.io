---
title: "mediainfo(1)"
name: "mediainfo"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mediainfo/"
description: "MediaInfo – command line utility to display information about audio/video files"
---

<p>MediaInfo – command line utility to display information about audio/video files</p>
<p>MediaInfo-Gui - graphical utility to display information about audio/video files</p> <h2>SYNOPSIS</h2>
<dl> 
<dt>mediainfo [<i>-Options</i>...] <i>FileName1</i> [<i>Filename2</i>...]</dt> 
 
<dt>mediainfo <i>--Inform=FMT</i> <i>FileName</i></dt> 
 
<dt>mediainfo-gui [<i>-Options</i>...] <i>FileName1</i> [<i>Filename2</i>...]</dt> 
 
<dt>mediainfo-gui <i>--Inform=FMT</i> <i>FileName</i></dt> 

</dl><h2>DESCRIPTION</h2>
<p>MediaInfo supplies technical and tag information about a video or audio file</p>
<p>What information can I get from MediaInfo?</p>
<dl> 
<dt>- General: title, author, director, album, track number, date, duration...</dt> 
 
<dt>- Video: codec, aspect, fps, bitrate...</dt> 
 
<dt>- Audio: codec, sample rate, channels, language, bitrate...</dt> 
 
<dt>- Text: language of subtitle</dt> 
 
<dt>- Chapters: number of chapters, list of chapters</dt> 

</dl>
<p>What format does MediaInfo support?</p>
<dl> 
<dt>- Video: MKV, OGM, AVI, DivX, WMV, QuickTime, Real, MPEG-1, MPEG-2, MPEG-4, DVD (VOB)...</dt> 
 
<dt>- Video Codecs: DivX, XviD, MSMPEG4, ASP, H.264, AVC...</dt> 
 
<dt>- Audio: OGG, MP3, WAV, RA, AC3, DTS, AAC, M4A, AU, AIFF...</dt> 
 
<dt>- Subtitles: SRT, SSA, ASS, SAMI...</dt> 

</dl>
<p>What can I do with it?</p>
<dl> 
<dt>- Read many video and audio file formats</dt> 
 
<dt>- View information in different formats (text, sheet, tree, HTML...)</dt> 
 
<dt>- Customise these viewing formats</dt> 
 
<dt>- Export information as text, CSV, HTML...</dt> 
 
<dt>- Graphical Interface, Command Line, or library versions available</dt> 

</dl> <h2>OPTIONS</h2>
<p>MediaInfo supports the following case-insensitive options:</p>
<dl> 
<dt><b>--Help</b>, <b>-h</b></dt> 
<dd>Display help and exit</dd> 
<dt><b>--Help-Inform</b></dt> 
<dd>Display help for <b>--Inform</b> option</dd> 
<dt><b>--Help-AnOption</b></dt> 
<dd>Display help for &quot;AnOption&quot;</dd> 
<dt><b>--Version</b></dt> 
<dd>Display MediaInfo version and exit</dd> 
<dt><b>--Full</b>, <b>-f</b></dt> 
<dd>Full information Display (all internal tags)</dd> 
<dt><b>--Output=HTML</b></dt> 
<dd>Full information Display with HTML tags</dd> 
<dt><b>--Output=XML</b></dt> 
<dd>Full information Display with XML tags</dd> 
<dt><b>--Inform=FMT</b></dt> 
<dd>Template defined information display. <p>FMT is &quot;[xxx;]Text&quot;, where xxx can be any one of General, Video, Audio, Text, Chapter, Image, or Menu. Text can be the template text, or a filename in the form of file:///path</p> <p>See <b>--Info-Parameters</b> for available parameters in the text. Parameters must be surrounded by &quot;%&quot;.</p> </dd> 
<dt><b>--Info-Parameters</b></dt> 
<dd>Display list of <b>--Inform</b> parameters</dd> 
<dt><b>--Language=raw</b></dt> 
<dd>Display non-translated unique identifiers (internal text)</dd> 
<dt><b>--LogFile=</b><b><i>LogFile</i></b></dt> 
<dd>Save the output in <i>LogFile</i></dd>
</dl> <h2>EXAMPLES</h2> <h3>Display information about a video file</h3>
<pre> $ mediainfo foo.mkv
</pre> <h3>Display aspect ratio</h3>
<pre> $ mediainfo --Inform=&quot;Video;%DisplayAspectRatio%&quot; foo.mkv
 $ mediainfo --Inform=&quot;Video;file://Video.txt&quot; foo.mkv
</pre>
<p>Both forms are equivalent if Video.txt contains: <br/> %DisplayAspectRatio%</p> <h3>Display aspect ration and audio format</h3>
<pre> $ mediainfo --Inform=&quot;file://Text.txt foo.mkv
</pre>
<p>If Text.txt contains:</p>
<dl> 
<dt>- &quot;Video;%DisplayAspectRatio%&quot;</dt> 
<dd>Then the display aspect ratio is printed out.</dd> 
<dt>- &quot;Audio;%Format%&quot;</dt> 
<dd>Then the audio format is printed out.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Chow Loong Jin &lt;hyperair@debian.org&gt; for the Debian system (but may be used by others). Permissions is granted to copy, distribute, and/or modify this document under the terms of the GNU General Public License, Version 3 or any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the full text of the GNU General Public License, Version 3 can be found in /usr/share/common-licenses/GPL-3.</p>
