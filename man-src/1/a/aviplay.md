---
title: "aviplay(1)"
name: "aviplay"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aviplay/"
description: "aviplay – QT-based movie player"
---

<p>aviplay – QT-based movie player</p> <h2>SYNOPSIS</h2>
<pre><code>aviplay [options] [ files | URLs ]</code></pre><h2>DESCRIPTION</h2>
<p><b>aviplay</b> is a QT-based player for various avi, asf, mpeg4 movie files. Avifile project creates library that allows programs to read and write compressed AVI/ASF files (Indeo Video, DivX :-), etc.) under Unix OS. (De)compression is performed with various plugins (included Win32 DLLs for x86_32 OS) if native codec is not available. Win32 libraries have to be downloaded separately. Primarily the ffmpeg project is used for codecs and also for stream parsing. Over the time it's possible the project will mostly blend into ffmpeg.</p>
 <h2>FEATURES</h2>
<dl> 
<dt>* low CPU usage (movies playable even P200MMX)</dt> 
 
<dt>* smooth video (using threads and frame precaching)</dt> 
 
<dt>* supports streamed .asf files</dt> 
 
<dt>* audio resampling suppport</dt> 
 
<dt>* modular design</dt> 

</dl> <h2>OPTIONS</h2>
<p><b>-h --help</b> Show help message</p>
<dl> 
<dt><b>-c --codec</b> [help]</dt> 
<dd>Set codec options (use help to see options for this parameter)</dd> 
<dt><b>-s --size</b> &lt;<i>width</i>:<i>height</i>&gt;</dt> 
<dd>Start playing movie at dimensions X * Y.</dd> 
<dt><b>-f --fullscreen</b></dt> 
<dd>Start playing movie in fullscreen.</dd> 
<dt><b>-f --maximize</b></dt> 
<dd>Start playing movie in maximized mode (i.e. preserve current resolution).</dd> 
<dt><b>--seek</b> &lt;<i>position</i>&gt;</dt> 
<dd>Seek to given position in movie.</dd> 
<dt><b>-sub --subtitle</b> &lt;<i>filename</i>&gt;</dt> 
<dd>Use give file as the source for subtitles.</dd> 
<dt><b>-subcp --subtitle_codepage</b> &lt;<i>codepage</i>&gt;</dt> 
<dd>Select codepage for subtitles. They are internaly encoded into UTF-8. See <a href="/docs/linux/man/3-iconv/">iconv</a>(3) for available codepages. Codepage &quot;default&quot; means current default encoding in system. Example of codepages: CP1250, ISO8859-2, default.</dd> 
<dt><b>-subfont --subtitle_font</b> &lt;<i>fontname</i>&gt;</dt> 
<dd>Select font for subtitles. At this moment only X11 fonts are supported (either in traditional &quot;-misc-*&quot; or TTF notation)</dd> 
<dt><b>-ac --audio-codec</b> &lt;<i>codecname</i>&gt;</dt> 
<dd>Prefered codec to be used for movie audio decoding. Use with &quot;help&quot; to see available audio codecs.</dd> 
<dt><b>-vc --video-codec</b> &lt;<i>codecname</i>&gt;</dt> 
<dd>Prefered codec to be used for movie video decoding. Use with &quot;help&quot; to see available video codecs.</dd> 
<dt><b>--rc</b></dt> 
<dd>Enables remote control (stdin|stdout).</dd> 
 

</dl> <h2>SHELL variables:</h2>
<p><b>WIN32_PATH</b> - can be used to override library path /usr/lib/win32 which holds MS Windows binary dll codecs.</p>
<p><b>AVIPLUGIN_PATH</b> - can be used to override library path /usr/lib/avifile which holds avifile plugins.</p>
<p><b>AVIPLAY_MUTE_AUDIO</b> - if set shows just video track</p>
<p><b>AVIPLAY_MUTE_VIDEO</b> - if set plays just audio track</p>
<p><b>AVIPLAY_NOSYNC</b> - do not synchronize audio and video track</p>
<p><b>HTTP_PROXY</b></p>
<p><b>WRITE_ASF</b> - write asf file received over the network to file (/tmp/*.asf)</p>

 <h2>NOTE</h2>
<p>Press the About button in aviplay's GUI for more details about the usage and configuation.</p>
<p>Aviplay automaticaly searches for subtitle file with the same name as the original &quot;.avi&quot; file but with .sub, .SUB, .srt, .SRT, .txt, .TXT, .smi, .SMI suffix.</p>
<p>For Debian users: After the discussion with the autor I have came to the conclusion that GSM codec is legaly distributed under GPL terms since this piece of code was donated to the project by the original author which was using it in the non-GPL project xanim.</p>
 <h2>SEE ALSO</h2>
<p>http://avifile.sourceforge.net for the original source and main CVS archive for binary codecs.</p>
<p>http://mplayerhq.hu for mplayer - an excelent player with more options and supported formats</p>
 <h2>AUTHORS</h2>
<dl> 
<dt>Original author: Eugene Kuznetsov &lt;divx@euro.ru&gt;</dt> 
 
<dt>Current developer: Zdenek Kabelac &lt;kabi@users.sourceforge.net&gt;</dt> 

</dl>
