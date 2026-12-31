---

title: "mp3gain(1)"
name: "mp3gain"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mp3gain/"
description: "mp3gain – lossless mp3 normalizer"
---

<p>mp3gain – lossless mp3 normalizer</p> <h2>SYNOPSIS</h2>
<pre><code>mp3gain [options] [infile] [infile 2 ...]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>mp3gain</b> command.</p>
<p>This manual page was written for the <b>Debian</b> distribution because the original program does not have a manual page.</p>

<p><b>mp3gain</b> can analyze and adjust mp3 files so that they have the same volume.</p>
<p><b>mp3gain</b> does not just do peak normalization, as many normalizers do. Instead, it does some statistical analysis to determine how loud the file actually sounds to the human ear. Also, the changes <b>mp3gain</b> makes are completely lossless. There is no quality lost in the change because the program adjusts the mp3 file directly, without decoding and re-encoding.</p>
<p><b>mp3gain</b> optionally writes gain adjustments directly into the encoded data. In this case, the adjustment works with all mp3 players, i.e. no support for a special tag is required. This mode is activated by any of the options <b>-r</b>, <b>-a</b>, <b>-g</b>, or <b>-l</b>.</p>
<p>If none of the above options are given, the recommended gain change is instead written to a special tag in the mp3 file. In this case, the adjustment only works with mp3 players that support this tag. Some mp3 players refer to this as ReplayGain. The tag is written either in APEv2 format (default) or in ID3v2 format (with <b>-s i</b>). If you only want to print the recommended gain change (and not modify the file at all) you may use the <b>-s s</b> (skip tag) option.</p>
<p>The method mp3gain uses to determine the desired volume is described at <i>www.replaygain.org (link to URL http://www.replaygain.org/) </i>. See also <b>/usr/share/doc/mp3gain/README.method</b> .</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-?</b> <b>-h</b> </dt> 
<dd>Show summary of options.</dd> 
<dt><b>-g </b><i>i</i><i> </i></dt> 
<dd>apply gain <i>i</i> to mp3 without doing any analysis</dd> 
<dt><b>-l 0 </b><i>i</i><i> </i></dt> 
<dd>apply gain <i>i</i> to channel 0 (left channel) of mp3 without doing any analysis (ONLY works for STEREO mp3s, not Joint Stereo mp3s)</dd> 
<dt><b>-l 1 </b><i>i</i><i> </i></dt> 
<dd>apply gain <i>i</i> to channel 1 (right channel) of mp3 without doing any analysis (ONLY works for STEREO mp3s, not Joint Stereo mp3s)</dd> 
<dt><b>-r</b> </dt> 
<dd>apply Track gain automatically (all files set to equal loudness)</dd> 
<dt><b>-k</b> </dt> 
<dd>automatically lower Track gain to not clip audio</dd> 
<dt><b>-a</b> </dt> 
<dd>apply Album gain automatically (files are all from the same album: a single gain change is applied to all files, so their loudness relative to each other remains unchanged, but the average album loudness is normalized)</dd> 
<dt><b>-m </b><i>i</i><i> </i></dt> 
<dd>modify suggested MP3 gain by integer <i>i</i></dd> 
<dt><b>-d </b><i>n</i><i> </i></dt> 
<dd>modify suggested dB gain by floating-point <i>n</i></dd> 
<dt><b>-c</b> </dt> 
<dd>ignore clipping warning when applying gain</dd> 
<dt><b>-o</b> </dt> 
<dd>output is a database-friendly tab-delimited list</dd> 
<dt><b>-t</b> </dt> 
<dd>mp3gain writes modified mp3 to temp file, then deletes original instead of modifying bytes in original file (This is the default in Debian)</dd> 
<dt><b>-T</b> </dt> 
<dd>mp3gain modifies bytes in original file instead of writing to temp file.</dd> 
<dt><b>-q</b> </dt> 
<dd>Quiet mode: no status messages</dd> 
<dt><b>-p</b> </dt> 
<dd>Preserve original file timestamp</dd> 
<dt><b>-x</b> </dt> 
<dd>Only find max. amplitude of mp3</dd> 
<dt><b>-f</b> </dt> 
<dd>Force <b>mp3gain</b> to assume input file is an MPEG 2 Layer III file (i.e. don't check for mis-named Layer I or Layer II files)</dd> 
<dt><b>-s c</b> </dt> 
<dd>only check stored tag info (no other processing)</dd> 
<dt><b>-s d</b> </dt> 
<dd>delete stored tag info (no other processing)</dd> 
<dt><b>-s i</b> </dt> 
<dd>use ID3v2 tag for gain information; if the file contained gain data in APEv2 format, it is upgraded to ID3v2</dd> 
<dt><b>-s a</b> </dt> 
<dd>use APEv2 tag for gain information (default)</dd> 
<dt><b>-s s</b> </dt> 
<dd>skip (ignore) stored tag info (do not read or write tags)</dd> 
<dt><b>-s r</b> </dt> 
<dd>force re-calculation (do not read tag info)</dd> 
<dt><b>-u</b> </dt> 
<dd>undo changes made by mp3gain (based on stored tag info)</dd> 
<dt><b>-w</b> </dt> 
<dd>&quot;wrap&quot; gain change if gain+change &gt; 255 or gain+change &lt; 0 (see below or use <b>-? wrap</b> switch for a complete explanation)</dd> 
<dt><b>-v</b> </dt> 
<dd>Show version of program.</dd>
</dl>
<p>If you specify <b>-r</b> and <b>-a</b>, only the second one will work.</p>
<p>If you do not specify <b>-c</b>, the program will stop and ask before applying gain change to a file that might clip</p> <h3>The WRAP option</h3>
<p>Here's the problem: The &quot;global gain&quot; field that mp3gain adjusts is an 8-bit unsigned integer, so the possible values are 0 to 255.</p>

<p>MOST mp3 files (in fact, ALL the mp3 files I've examined so far) don't go over 230. So there's plenty of headroom on top-- you can increase the gain by 37dB (multiplying the amplitude by 76) without a problem.</p>

<p>The problem is at the bottom of the range. Some encoders create frames with 0 as the global gain for silent frames. What happens when you _lower_ the global gain by 1? Well, in the past, mp3gain always simply wrapped the result up to 255. That way, if you lowered the gain by any amount and then raised it by the same amount, the mp3 would always be _exactly_ the same.</p>

<p>There are a few encoders out there, unfortunately, that create 0-gain frames with other audio data in the frame. As long as the global gain is 0, you'll never hear the data. But if you lower the gain on such a file, the global gain is suddenly _huge_. If you play this modified file, there might be a brief, very loud blip.</p>

<p>So now the default behavior of mp3gain is to _not_ wrap gain changes. In other words,</p>

<dl> 
<dt> 1.</dt> 
<dd>If the gain change would make a frame's global gain drop below 0, then the global gain is set to 0.  </dd> 
<dt> 2.</dt> 
<dd>If the gain change would make a frame's global gain grow above 255, then the global gain is set to 255.  </dd> 
<dt> 3.</dt> 
<dd>If a frame's global gain field is already 0, it is not changed, even if the gain change is a positive number.  </dd>
</dl>
<p>To use the original &quot;wrapping&quot; behavior, use the <b>-w</b> switch.</p>
 <h2>SEE ALSO</h2>
<p>The homepage of mp3gain is located at <i>http://mp3gain.sourceforge.net/ (link to URL http://mp3gain.sourceforge.net/) </i> .</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Stefan Fritsch sf@sfritsch.de for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Lesser General Public License, Version 2.1 or any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU Lesser General Public License can be found in /usr/share/common-licenses/LGPL.</p>
