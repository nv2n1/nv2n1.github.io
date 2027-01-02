---
title: "movie-to-dvd(1)"
name: "movie-to-dvd"
section: "1"
letter: "m"
url: "/docs/linux/man/1-movie-to-dvd/"
description: "movie-to-dvd – Convert a movie into a DVD compatible format"
---

<p><b>movie-to-dvd</b> - Convert a movie into a DVD compatible format</p> <h2>SYNOPSIS</h2>
<pre><code>movie-to-dvd [-r resolution] [-d display] [-f method] [-a aspect] [-A src_aspect] [-m mode] [-c audio_codec] [-q quality] [-Q bitrate] [-o output_dir] [-M] [-b] [-O options] movie [movie ...]</code></pre><h2>DESCRIPTION</h2>
<p>This program takes one or more movie files in any format that <i>mplayer</i> understands and converts them into a DVD compatible format. This program automatically scales the movies so that they will appear full-screen when viewed on a television set in combination with a standalone DVD player. Normally, the program produces two files for each input file, one for video and one for audio, but there is an option to make the program produce finished (multiplexed) VOB files for you. The program takes care of framerate changes and audio adjustment.</p>
<p>Nearly everything is done automatically: the program can determine the value of all the needed parameters automatically, except for the destination video type, which is either NTSC or PAL. Therefore, the only option that you usually specify is the <b>-m</b> option.</p> <h2>OPTIONS</h2>
<p>The following options are available:</p>
<dl> 
<dt><b>-r resolution</b></dt> 
<dd>Specify the DVD resolution. Possibilities are: <br/> PAL: <b>720x576</b>, <b>704x576</b>, <b>352x576</b> and <b>352x288</b> <br/> NTSC: <b>720x480</b>, <b>704x480</b>, <b>352x480</b> and <b>352x240</b></dd>
<dd>You may specify <b>auto</b> (which is the default for this option) for automatic selection. If you leave out this option or specify the value <b>auto</b>, you <i>must</i> supply a <b>-m</b> option to tell the system whether you want PAL or NTSC. If you specify a value other than <b>auto</b>, you may leave out the <b>-m</b> option, as the system will infer which mode you want automatically.</dd> 
 
<dd>The value that you specify may not conflict with a specific mode that you might set using the <b>-m</b> option; for example, you cannot specify <b>-r</b> <b>720x576</b> and then later specify <b>-m ntsc</b>.</dd></dl>
<dl> 
<dt><b>-d display</b></dt> 
<dd>Specify how the video is to be fitted into the available screen size, either <b>letterbox</b> (which is the default for this option), which loses no information but may introduce black borders on either the top and the bottom or the left and the right sides of the screen, or <b>panscan</b>, which fills the entire screen but possibly chops off edges of the video image.</dd> 
<dt><b>-f method</b></dt> 
<dd>Specify how to change the movie to adjust its framerate if necessary. You may specify either <b>auto</b>, <b>video</b>, <b>audio</b>.</dd>
<dd><b>video</b> will duplicate or drop frames to adjust the framerate (which will make the movie jerky in some situations), and will keep the audio as it is.</dd> 
 
<dd><b>audio</b> will adjust the pitch of the audio track so that it runs synchronized with the movie if the movie would be played slightly faster or slower than normal because it's new framerate is different from the original.</dd> 
 
<dd><b>auto</b> will make the choice for you. The choice that is made depends on the source video and the destination parameters that you are encoding to.</dd></dl>
<dl> 
<dt><b>-a aspect</b></dt> 
<dd>Specify either <b>16:9</b> (widescreen), <b>4:3</b> (traditional TV set) or <b>auto</b> (which is the default for this option), which chooses the correct value from the source video automatically.</dd> 
<dt><b>-A src_aspect</b></dt> 
<dd>Specify the aspect ratio of the source if it is not encoded correctly in the source. The format is <b>X:Y</b>, for example <b>4:3</b> or <b>41:18</b>. The numbers used may be floating point, so that you may also use aspect ratios like <b>1.25:1</b> or <b>1.77:1</b>. Or you may specify <b>auto</b> (default) for automatic detection from the source.</dd> 
<dt><b>-m mode</b></dt> 
<dd>Specify either <b>pal</b> (European and other non-US regions), <b>ntsc</b> (United States) or <b>auto</b> (which is the default for this option). <b>auto</b> is only allowed if you specify a specific resolution using the <b>-r</b> option, otherwise the system will not be able to infer which mode you want.</dd>
<dd>The value that you specify may not conflict with a specific resolution that you might set using the <b>-r</b> option; for example, you cannot specify <b>-r</b> <b>720x576</b> and then later specify <b>-m ntsc</b>.</dd></dl>
<dl> 
<dt><b>-c audio_codec</b></dt> 
<dd>Specify either <b>mp2</b> (two channel audio, supported by PAL DVD players), <b>ac3</b> (Dolby Digital sound, supported by all DVD players) or <b>auto</b> (which is the default for this option and currently always chooses <b>ac3</b>).</dd>
<dd>According to the DVD standard, NTSC DVD players are required to support AC3, but not MP2. PAL DVD players are required to support MP2 and AC3.</dd></dl>
<dl> 
<dt><b>-q quality</b></dt> 
<dd>Select either <b>low</b>, <b>normal</b> (which is the default for this option) <b>high</b> or a numeric bitrate (in kilobits per second).</dd>
<dd><b>low</b> encodes the video using a maximum bitrate of 3500 kilobits per second, <b>normal</b> uses a maximum of 6000 kilobits per second and <b>high</b> uses a maximum of 8000 kilobits per second. Specifying a number uses that number as the maximum bitrate in kilobits per second.</dd></dl>
<dl> 
<dt><b>-Q bitrate</b></dt> 
<dd>Select either <b>auto</b> (which is the default for this option) or a numeric bitrate (in kilobits per second).</dd>
<dd><b>auto</b> automatically chooses an appropriate bitrate for the audio output, depending on the audio output format and the number of channels. You may also specify a numeric bitrate in kilobits per second, such as 224, 384 or 448. If you choose to override the audio bitrate, you should probably combine this option with the <b>-c</b> option to override the audio output format as well, to avoid unexpected results.</dd></dl>
<dl> 
<dt><b>-o output_dir</b></dt> 
<dd>Writes the results of the conversion into the specified directory instead of in the same directory as where the sources are located. If you use this option and the sources include directory names, those directories will be removed from the source name before using the name to determine what to call the result in the output directory.</dd> 
<dt><b>-M</b></dt> 
<dd>Multiplex the output audio and video together, which means that each source file will be converted into a DVD-compatible <b>.vob</b> file. If you do not specify this, a <b>.m2v</b> (which contains the video part) and a <b>.mp2</b> (for stereo audio) or <b>.ac3</b> (for AC3 surround audio) file will be generated for each input movie.</dd>
<dd>The program <b>movie-title</b>(1) (which is used to create DVDs with menus) can use both the <b>.vob</b> and the <b>.m2v</b> format, although the default (two generated files per source) is faster because less disk I/O is involved.</dd></dl>
<dl> 
<dt><b>-b</b></dt> 
<dd>This tells <i>mplayer</i> that any AVI headers that are encountered are broken and that they should be ignored when determining the audio-video sync delay. This activates <i>mplayer</i>'s <b>-nobps</b> option (see <i>mplayer</i>'s manual for details).</dd> 
<dt><b>-O options</b></dt> 
<dd>You may specify any options for <i>mplayer</i> that are needed to decode the movie(s) that you are converting correctly. You normally don't need to use this option unless the source movie is broken in some respect. Be sure to quote the options correctly so that they will appear as one string to this option. Type the options as you would normally do to play the movie correctly on an <b>mplayer</b> command line.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>If this program is called with a incorrect set of parameters, it will print a diagnostic message telling the user what went wrong. Also, it will then print its usage information, listing all the options and their meanings.</p>
<p>If the program tells you &quot;<i>ERROR: Cannot find video size for</i> <b>file</b>&quot;, this means that <i>mplayer</i> was unable to read the file or the file is stored in a format that it does not understand. In this case, <b>movie-to-dvd</b> will not be able to transcode the movie file for you.</p>
<dl> 
<dt>For each source file, the following information is printed:</dt> 
<dd>* Source size: <b>width</b>x<b>height</b> <br/> * Source crop area: <b>width</b>x<b>height</b> <br/> * Destination size: <b>width</b>x<b>height</b> <br/> * Final screen size: <b>width</b>x<b>height</b> <br/> * Destination aspect: <b>width</b>:<b>height</b></dd>
</dl>
<p>This small table shows you what will be done to the source file to get to the destination. The <b>source size</b> is the frame size of the original video source. The <b>source crop area</b> is the size of the frame that will be cut out of the original frame (usually the same size as the source, except when <b>panscan</b> mode is used instead of <b>letterbox</b> mode). The <b>destination size</b> is the size of the zoomed/shrunk image that calculated from the image that was cut out of the original source image. The <b>final screen size</b> is the size of the MPEG-2 frame that will be created (that is, the destination size including any black borders). The <b>destination aspect</b> is the aspect ratio of the destination video, which is either 4:3 (traditional TV set) or 16:9 (widescreen).</p>
<p>While encoding the movie for you, the program will display its progress: it will tell you how much of the movie it has already encoded (a percentage) and it will tell you how long it will probably take to finish the encode (this is, of course, an estimate).</p> <h2>EXAMPLE</h2>
<dl> 
<dt>The command line that I use most often is:</dt> 

<dd><b>movie-to-dvd</b> -m pal <i>input_file.avi</i></dd></dl>
<p>This command line simply takes the input file (in AVI format in this case) and converts it into two files, <i>input_file.mp2</i> (if the source has stereo audio) or <i>input_file.ac3</i> (for surround sound) and <i>input_file.m2v</i>. All the necessary conversions will be automatically done, such as framerate adjustment, audio adjustment, frame size, etcetera.</p>
<p>Later, I usually combine two or more of these movies into one DVD with a nice selection menu using <b>movie-title</b>, usually in combination with <b>movie-make-title</b>.</p> <h2>SEE ALSO</h2>
<p><b>videotrans</b>(1), <b>movie-title</b>(1), <b>movie-make-title</b>(1), <b>movie-make-title-simple</b>(1), <b>movie-compare-dvd</b>(1), <b>movie-rip-epg.data</b>(1)</p> <h2>AUTHOR</h2>
<p>The author is Sven Berkvens-Matthijsse (sven@berkvens.net). Please send any project related e-mail to <b>videotrans@berkvens.net</b>.</p> <h2>SHORTCOMINGS</h2>
<p>Currently, the program does not handle subtitles at all. That is to say, it does not support real subtitles that can be turned on and off in the DVD version of the movie. If a subtitle file is present in the directory where your input movie exists, and mplayer shows these subtitles when you play the movie on your computer's display, then the subtitles will be rendered into the DVD version as well, but you will not be able to turn them on or off. They will then be a fixed part of the image.</p>
<p>Perhaps a future version of Videotrans will support proper subtitling.</p> <h2>BUGS</h2>
<p>None known. Please report any bugs to <b>videotrans@berkvens.net</b>!</p>
