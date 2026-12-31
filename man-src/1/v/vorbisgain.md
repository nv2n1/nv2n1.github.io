---

title: "vorbisgain(1)"
name: "vorbisgain"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vorbisgain/"
description: "vorbisgain – calculate the replay gain for Ogg Vorbis files"
---

<p>vorbisgain – calculate the replay gain for Ogg Vorbis files</p> <h2>SYNOPSIS</h2>
<pre><code>vorbisgain [ -acCdfhqrsv ] [ -g album gain ] input_files ...</code></pre><h2>DESCRIPTION</h2>
<p><b>vorbisgain</b> calculates the ReplayGain values for the named Ogg Vorbis input files and writes back the result in the form of tags (comments) in the file. These values can be used by a playback program to maintain a uniform sound level during play. (See http://www.replaygain.org/ for more information.) <b>vorbisgain</b> uses a default target level of 89 dB, rather than the 83 dB recommended by the ReplayGain standard, when calculating the gain to apply. (Some players include a pre-amplification setting with which the target level can be changed.)</p>
<p><b>vorbisgain</b> input files must be Ogg Vorbis I files with 1 or 2 channels and a sample rate of 48 kHz, 44.1 kHz, 32 kHz, 24 kHz, 22050 Hz, 16 kHz, 12 kHz, 11025 Hz or 8 kHz. If an input file contains multiple streams (i.e., it is chained), the streams must all have the same format, in terms of sampling frequency and number of channels.</p>
<p>All streams in a chained file are processed, but the ReplayGain tags are only written to (or removed from) the first stream.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Show command help.</dd> 
<dt>-a, --album</dt> 
<dd>Activates album mode, in which the album gain (sometimes called the audiophile gain) is calculated in addition to the track gain (sometimes called the radio gain).</dd> 
<dt>-g n, --album-gain=n</dt> 
<dd>Sets the album gain value to use. Default is to calculate it, if <i>-a</i> is specified. Implies <i>-a</i> in the sense that the album gain tag is written. This is a relative value, in dB, specifying the <b>change</b> in volume that should be applied.</dd> 
<dt>-c, --clean</dt> 
<dd>Remove any ReplayGain tags from the specified files. If a file does not contain any ReplayGain tags, the file is not modified.</dd> 
<dt>-C, --convert</dt> 
<dd>Convert old format ReplayGain tags to a new format (see section TAG FORMAT below for details). If a file does not contain all ReplayGain tags that are needed for a conversion, the file is not modified. The album peak tag is only created if <i>-a</i> is specified, and the album gain value is then checked for consistency. Otherwise any album gain is converted without any checks.</dd> 
<dt>-d, --display-only</dt> 
<dd>Display the result only; do not write anything to disk. This applies to all options.</dd> 
<dt>-f, --fast</dt> 
<dd>Only calculate the gain for files that do not contain all replay gain tags needed (the album gain and peak tags are only considered if <i>-a</i> has been specified).</dd> 
<dt>-n, --no-progress</dt> 
<dd>Only display results, but don't show progress in percentages and times. This can be useful if the output is piped into other programs.</dd> 
<dt>-p, --preserve-mtime</dt> 
<dd>Do not trample upon the timestamps of any files being worked on. This obeys the expected data-vs-metadata behaviour, but can confuse some naive archivers.</dd> 
<dt>-q, --quiet</dt> 
<dd>Do not display any output while processing. Only error and warning messages will be printed.</dd> 
<dt>-r, --recursive</dt> 
<dd>Enter directories (recursively) and search for files, if directories or file patterns are specified. <i>Note:</i> Only available if <b>vorbisgain</b> was configured with --enable-recursive.</dd> 
<dt>-s, --skip</dt> 
<dd>Silently skip any non-Vorbis files found. Vorbis files that can't be processed for some reason are skipped as well, though not silently. Default is to stop when such files are encountered.</dd> 
<dt>-v, --version</dt> 
<dd>Display the version of the program.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Simplest version. Calculate the track gain and peak only.</p>

<p>vorbisgain somefile.ogg</p>
<p>Note that the following examples are only possible if <b>vorbisgain</b> was configured with --enable-recursive.</p>
<p>Calculate the album gain and peak, in addition to the track gain and peak, for all .ogg files in the directory &quot;music&quot; (and all subdirectories). All files in one directory are treated as belonging to the same album. Files that already have ReplayGain tags are not re-calculated. Note the quotes, as they cause the shell to not do any filename globbing:</p>

<p>vorbisgain -s -a -f -r music/</p>
<p>Calculate the album gain. The files specified before the directory &quot;album&quot; are treated as one album, the files in the directory &quot;album&quot; as another album and the remaining files as a third album:</p>

<p>vorbisgain -a -r a.ogg b.ogg c.ogg album d.ogg e.ogg f.ogg</p>
<p>Remove all replaygain tags from a collection of oggs:</p>

<p>vorbisgain -c -r music/</p> <h2>TAG FORMAT</h2>
<p><b>vorbisgain</b> creates tags like these (when in <i>-a</i> mode):</p>

<p>REPLAYGAIN_TRACK_GAIN=-7.03 dB</p>
<p>REPLAYGAIN_TRACK_PEAK=1.21822226</p>
<p>REPLAYGAIN_ALBUM_GAIN=-6.37 dB</p>
<p>REPLAYGAIN_ALBUM_PEAK=1.21822226</p>
<p>Gain specifies how much the volume should be changed before playback, in dB. Peak is the maximum sample value of the file before any gain has been applied, where 1.0 means &quot;full sample value&quot; (32,767 when decoding to signed 16 bit samples).</p>
<p>Earlier versions of <b>vorbisgain</b> (before 0.30) created the following tags:</p>

<p>RG_RADIO</p>
<p>RG_PEAK</p>
<p>RG_AUDIOPHILE</p>
<p>When <i>-c</i> is used, RG_RADIO is converted to REPLAYGAIN_TRACK_GAIN, RG_PEAK to REPLAYGAIN_TRACK_PEAK, RG_AUDIOPHILE to REPLAYGAIN_ALBUM_GAIN and REPLAYGAIN_ALBUM_PEAK is calculated as the maximum of all RG_PEAK tags in the album.</p> <h2>AUTHORS</h2>
<dl> 
<dt>Program Code:</dt> 
<dd>Gian-Carlo Pascutto &lt;gcp@sjeng.org&gt; <br/> Magnus Holmgren &lt;lear@algonet.se&gt;</dd> 
<dt>ReplayGain Analysis Code:</dt> 
<dd>Glen Sawyer &lt;glensawyer@hotmail.com&gt; <br/> Frank Klemm (http://www.uni-jena.de/~pfk/)</dd> 
<dt>Man Page:</dt> 
<dd>Magnus Holmgren &lt;lear@algonet.se&gt;</dd>
</dl> <h2>BUGS</h2>
<p>None known.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>http://sjeng.org/vorbisgain.html</dt> 
<dd>Home page for VorbisGain. The latest version, and a Windows executable, can be found here.</dd> 
<dt>http://www.replaygain.org/</dt> 
<dd>Contains detailed information about ReplayGain and how it is calculated.</dd> 
<dt>http://www.hydrogenaudio.org/</dt> 
<dd>Discussion forum for audio compression and related issues, including Ogg Vorbis and VorbisGain.</dd>
</dl> <h2>NOTE</h2>
<p>The version of vorbisgain packaged for Debian differs in two ways from the upstream version. First, it does not retain the modification time of the input file by default: if tags are changed in a file, the mtime will change; you can specify &quot;-p&quot; to get the normal behaviour. Second, it does not try to process wildcards in filenames. This makes it impossible to say &quot;process all foo*.ogg in all subdirectories&quot;, but also avoids problems with filenames that actually contain wildcards. Without this change, &quot;vorbisgain *.ogg&quot; in a directory with a file that contains a question mark would result in that file being treated as being in a different album.</p>
