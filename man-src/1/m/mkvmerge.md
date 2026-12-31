---

title: "mkvmerge(1)"
name: "mkvmerge"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkvmerge/"
description: "mkvmerge – Merge multimedia streams into a Matroska file"
---

<p>mkvmerge – Merge multimedia streams into a Matroska file</p> <h2>SYNOPSIS</h2>
<pre><code>mkvmerge [global options] {-o out} [options1] {file1} [[options2] {file2}] [@options-file.json]</code></pre><h2>DESCRIPTION</h2>
<p>This program takes the input from several media files and joins their streams (all of them or just a selection) into a Matroska file; see <b>the Matroska website</b>[1].</p>

<p><br/>
<b>Important</b>
</p><p>The order of command line options is important. Please read the section &quot;Option order&quot; if you're new to the program.</p>
 <h3>Global options</h3>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Increase verbosity.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Suppress status output.</p>
<p><b>-o</b>, <b>--output</b> <i>file-name</i></p>
<p>Write to the file <i>file-name</i>. If splitting is used then this parameter is treated a bit differently. See the explanation for the <b>--split</b> option for details.</p>
<p><b>-w</b>, <b>--webm</b></p>
<p>Create a WebM compliant file. This is also turned on if the output file name's extension is &quot;webm&quot;. This mode enforces several restrictions. The only allowed codecs are VP8, VP9 video and Opus, Vorbis audio tracks. The DocType header item is changed to &quot;webm&quot;.</p><p>For chapters and tags only a subset of elements are allowed. <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will automatically remove all elements not allowed by the specification.</p> <p><b>--title</b> <i>title</i></p>
<p>Sets the general title for the output file, e.g. the movie name.</p>
<p><b>--default-language</b> <i>language-code</i></p>
<p>Sets the default language code that will be used for tracks for which no language is set with the <b>--language</b> option and for which the source container doesn't provide a language.</p><p>The default language code is 'und' for 'undetermined'.</p> <h3>Segment info handling (global options)</h3>
<p><b>--segmentinfo</b> <i>filename.xml</i></p>
<p>Read segment information from an XML file. This file can contain the segment family UID, segment UID, previous and next segment UID elements. An example file and a DTD are included in the MKVToolNix distribution.</p><p>See the section about segment info XML files below for details.</p> <p><b>--segment-uid</b> <i>SID1,SID2,...</i></p>
<p>Sets the segment UIDs to use. This is a comma-separated list of 128-bit segment UIDs in the usual UID form: hex numbers with or without the &quot;0x&quot; prefix, with or without spaces, exactly 32 digits.</p><p>If SID starts with = then its rest is interpreted as the name of a Matroska file whose segment UID is read and used.</p>
<p>Each file created contains one segment, and each segment has one segment UID. If more segment UIDs are specified than segments are created then the surplus UIDs are ignored. If fewer UIDs are specified than segments are created then random UIDs will be created for them.</p> <h3>Chapter and tag handling (global options)</h3>
<p><b>--chapter-language</b> <i>language-code</i></p>
<p>Sets the ISO 639-2 language code that is written for each chapter entry. Defaults to 'eng'. See the section about chapters below for details.</p><p>This option can be used both for simple chapter files and for source files that contain chapters but no information about the chapters' language, e.g. MP4 and OGM files.</p>
<p>The language set with this option is also used when chapters are generated with the <b>--generate-chapters</b> option.</p> <p><b>--chapter-charset</b> <i>character-set</i></p>
<p>Sets the character set that is used for the conversion to UTF-8 for simple chapter files. See the section about text files and character sets for an explanation how <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) converts between character sets.</p><p>This switch does also apply to chapters that are copied from certain container types, e.g. Ogg/OGM and MP4 files. See the section about chapters below for details.</p> <p><b>--chapter-sync</b> <i>d</i><i>[,o[/p]]</i></p>
<p>Adjust the timestamps of the chapters in the following source file by <i>d</i> ms. Alternatively you can use the <b>--sync</b> option with the special track ID <b>-2</b> (see section special track IDs).</p><p><i>o</i>/<i>p</i>: adjust the timestamps by <i>o</i>/<i>p</i> to fix linear drifts. <i>p</i> defaults to 1 if omitted. Both <i>o</i> and <i>p</i> can be floating point numbers.</p>
<p>Defaults: no manual sync correction (which is the same as <i>d</i> = <b>0</b> and <i>o</i>/<i>p</i> = <b>1.0</b>).</p>
<p>This option can be used multiple times for an input file applying to several tracks by selecting different track IDs each time.</p> <p><b>--generate-chapters</b> <i>mode</i></p>
<p><b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) can create chapters automatically. The following two modes are currently supported:</p>
<p>•'when-appending' – This mode creates one chapter at the start and one chapter whenever a file is appended.</p><p>This mode also works with split modes 'parts:' and 'parts-frames:'. For these modes one chapter will be generated for each appended timestamp range (those whose start timestamps are prefixed with '+').</p>

<p><br/>
<b>Note</b>
<br/>
<b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) requires a video or an audio track to be present in order to be able to determine when a new file is appended. If one or more video tracks are muxed the first one is used. Otherwise the first audio track is used.</p> 
<p>•'interval:<i>time-spec</i>' – This mode creates one chapter at fixed intervals given by <i>time-spec</i>. The format is either the form <i>HH:MM:SS.nnnnnnnnn</i> or a number followed by one of the units 's', 'ms' or 'us'.</p><p>Example: --generate-chapters interval:45s</p> <p>The names for the new chapters are controlled by the option --generate-chapters-name-template. The language is set with --chapter-language which must occur before <b>--generate-chapters</b>.</p> <p><b>--generate-chapters-name-template</b> <i>template</i></p>
<p>This sets the name template for chapter names generated by the option --generate-chapters. If the option is not used then default 'Chapter &lt;NUM:2&gt;' will be used.</p><p>There are several variables that can be used in the template that are replaced by their actual values when a chapter is generated. The string '&lt;NUM&gt;' will be replaced by the chapter number. The string '&lt;START&gt;' will be replaced by the chapter's start timestamp.</p>
<p>The strings '&lt;FILE_NAME&gt;' and '&lt;FILE_NAME_WITH_EXT&gt;' are only filled when generating chapters for appended files. They will be replaced by the appended file's name without respectively with its extension. Note that only the file's base name and extension are inserted, not its directory or drive components.</p>
<p>You can specify a minimum number of places for the chapter number with '&lt;NUM:places&gt;', e.g. '&lt;NUM:3&gt;'. The resulting number will be padded with leading zeroes if the number of places is less than specified.</p>
<p>You can control the format used by the start timestamp with &lt;START:format&gt;. The format defaults to '%H:%M:%S' if none is given. Valid format codes are:</p>

<p>•%h – hours</p>

<p>•%H – hours zero-padded to two places</p>

<p>•%m – minutes</p>

<p>•%M – minutes zero-padded to two places</p>

<p>•%s – seconds</p>

<p>•%S – seconds zero-padded to two places</p>

<p>•%n – nanoseconds with nine places</p>

<p>•%&lt;1-9&gt;n – nanoseconds with up to nine places (e.g. three places with %3n)</p>
<p>The string '&lt;TITLE&gt;' is only filled when generating chapters for appended files. It'll be replaced by the appended file's title if one is present.</p> <p><b>--cue-chapter-name-format</b> <i>format</i></p>
<p><b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) supports reading CUE sheets for audio files as the input for chapters. CUE sheets usually contain the entries <i>PERFORMER</i> and <i>TITLE</i> for each index entry. <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) uses these two strings in order to construct the chapter name. With this option the format used for this name can be set.</p><p>If this option is not given then <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) defaults to the format '%p - %t' (the performer, followed by a space, a dash, another space and the title).</p>
<p>If the format is given then everything except the following meta characters is copied as-is, and the meta characters are replaced like this:</p>

<p>•<i>%p</i> is replaced by the current entry's <i>PERFORMER</i> string,</p>

<p>•<i>%t</i> is replaced by the current entry's <i>TITLE</i> string,</p>

<p>•<i>%n</i> is replaced by the current track number and</p>

<p>•<i>%N</i> is replaced by the current track number padded with a leading zero if it is &lt; 10.</p> <p><b>--chapters</b> <i>file-name</i></p>
<p>Read chapter information from the file <i>file-name</i>. See the section about chapters below for details.</p>
<p><b>--global-tags</b> <i>file-name</i></p>
<p>Read global tags from the file <i>file-name</i>. See the section about tags below for details.</p> <h3>General output control (advanced global options)</h3>
<p><b>--track-order</b> <i>FID1:TID1,FID2:TID2,...</i></p>
<p>This option changes the order in which the tracks for an input file are created. The argument is a comma separated list of pairs IDs. Each pair contains first the file ID (<i>FID1</i>) which is simply the number of the file on the command line starting at 0. The second is a track ID (<i>TID1</i>) from that file. If some track IDs are omitted then those tracks are created after the ones given with this option have been created.</p><p>If this option isn't given, tracks will be sorted by their type first &amp; the order of their source file second. Video tracks come first followed by audio &amp; subtitle tracks. Other rarely used track types come last.</p> <p><b>--cluster-length</b> <i>spec</i></p>
<p>Limit the number of data blocks or the duration of data in each cluster. The <i>spec</i> parameter can either be a number <i>n</i> without a unit or a number <i>d</i> postfixed with 'ms'.</p><p>If no unit is used then <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will put at most <i>n</i> data blocks into each cluster. The maximum number of blocks is 65535.</p>
<p>If the number <i>d</i> is postfixed with 'ms' then <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) puts at most <i>d</i> milliseconds of data into each cluster. The minimum for <i>d</i> is '100ms', and the maximum is '32000ms'.</p>
<p><b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) defaults to putting at most 65535 data blocks and 5000ms of data into a cluster.</p>
<p>Programs trying to find a certain frame can only seek directly to a cluster and have to read the whole cluster afterwards. Therefore creating larger clusters may lead to imprecise or slow seeking.</p> <p><b>--clusters-in-meta-seek</b></p>
<p>Tells <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) to create a meta seek element at the end of the file containing all clusters. See also the section about the Matroska file layout.</p>
<p><b>--timestamp-scale</b> <i>factor</i></p>
<p>Forces the timestamp scale factor to <i>factor</i>. Valid values are in the range <b>1000</b>..<b>10000000</b> or the special value <b>-1</b>.</p><p>Normally <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will use a value of <b>1000000</b> which means that timestamps and durations will have a precision of 1ms. For files that will not contain a video track but at least one audio track <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will automatically chose a timestamp scale factor so that all timestamps and durations have a precision of one audio sample. This causes bigger overhead but allows precise seeking and extraction.</p>
<p>If the special value <b>-1</b> is used then <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will use sample precision even if a video track is present.</p> <p><b>--enable-durations</b></p>
<p>Write durations for all blocks. This will increase file size and does not offer any additional value for players at the moment.</p>
<p><b>--no-cues</b></p>
<p>Tells <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) not to create and write the cue data which can be compared to an index in an AVI. Matroska files can be played back without the cue data, but seeking will probably be imprecise and slower. Use this only if you're really desperate for space or for testing purposes. See also option <b>--cues</b> which can be specified for each input file.</p>
<p><b>--no-date</b></p>
<p>By default <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) sets the &quot;date&quot; segment information field to the time &amp; date when multiplexing started. With this option that field is not written at all.</p>
<p><b>--date</b> <i>timestamp</i></p>
<p>Sets the DateUTC field written to the segment information. The timestamp must be ISO 8601-like: YYYY-mm-ddTHH:MM:SSZ for UTC or with an offset ±HH:MM (a space instead of T is also accepted), e.g. 2017-03-28T17:28:00Z or 2017-03-28 17:28:00+02:00. If used together with <b>--no-date</b>, <b>--no-date</b> takes precedence and no date will be written.</p>
<p><b>--disable-lacing</b></p>
<p>Disables lacing for all tracks. This will increase the file's size, especially if there are many audio tracks. This option is not intended for everyday use.</p>
<p><b>--disable-track-statistics-tags</b></p>
<p>Normally <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will write certain tags with statistics for each track. If such tags are already present then they will be overwritten. The tags are <b>BPS</b>, <b>DURATION</b>, <b>NUMBER_OF_BYTES</b> and <b>NUMBER_OF_FRAMES</b>.</p><p>Enabling this option prevents <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) from writing those tags and from touching any existing tags with same names.</p> <p><b>--disable-language-ietf</b></p>
<p>Normally <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will write the new IETF BCP 47 language elements in addition to the legacy language elements in track headers, chapters and tags. If this option is used, only the legacy elements are written.</p>
<p><b>--normalize-language-ietf</b> <i>mode</i></p>
<p>Enables normalizing all IETF BCP 47 language tags to either their canonical form with mode 'canonical', to their extended language subtags form with mode 'extlang' or turns it off with mode 'off'. By default normalization to the canonical form is applied.</p><p>In the canonical form all subtags for which preferred values exist are replaced by those preferred values. This converts e.g. 'zh-yue-jyutping' to 'yue-jyutping' or 'fr-FX' to 'fr-FR'.</p>
<p>For the extended language subtags form the canonical form is built first. Afterwards all primary languages for which an extended language subtag exists are replaced by that extended language subtag and its prefix. This converts e.g. 'yue-jyutping' back to 'zh-yue-jyutping' but has no effect on 'fr-FR' as 'fr' is not an extended language subtag.</p> <p><b>--stop-after-video-ends</b></p>
<p>Stops processing after the primary video track ends, discarding any remaining packets of other tracks.</p> <h3>File splitting, linking, appending and concatenation (more global options)</h3>
<p><b>--split</b> <i>specification</i></p>
<p>Splits the output file after a given size or a given time. Please note that tracks can only be split right before a key frame. Therefore the split point may be a bit off from what the user has specified.</p><p>At the moment <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) supports the following modes:</p>

<p>1.Splitting by size.</p><p>Syntax: <b>--split</b> [size:]<i>d</i>[k|m|g]</p>
<p>Examples: --split size:700m or --split 150000000</p>
<p>The parameter <i>d</i> may end with 'k', 'm' or 'g' to indicate that the size is in KB, MB or GB respectively. Otherwise a size in bytes is assumed. After the current output file has reached this size limit a new one will be started.</p>
<p>The 'size:' prefix may be omitted for compatibility reasons.</p> 
<p>2.Splitting after a duration.</p><p>Syntax: <b>--split</b> [duration:]<i>HH:MM:SS.nnnnnnnnn</i>|<i>d</i>s</p>
<p>Examples: --split duration:00:60:00.000 or --split 3600s</p>
<p>The parameter must either have the form <i>HH:MM:SS.nnnnnnnnn</i> for specifying the duration in up to nano-second precision or be a number <i>d</i> followed by the letter 's' for the duration in seconds. <i>HH</i> is the number of hours, <i>MM</i> the number of minutes, <i>SS</i> the number of seconds and <i>nnnnnnnnn</i> the number of nanoseconds. Both the number of hours and the number of nanoseconds can be omitted. There can be up to nine digits after the decimal point. After the duration of the contents in the current output has reached this limit a new output file will be started.</p>
<p>The 'duration:' prefix may be omitted for compatibility reasons.</p> 
<p>3.Splitting after specific timestamps.</p><p>Syntax: <b>--split</b> timestamps:<i>A</i>[,<i>B</i>[,<i>C</i>...]]</p>
<p>Example: --split timestamps:00:45:00.000,01:20:00.250,6300s</p>
<p>The parameters <i>A</i>, <i>B</i>, <i>C</i> etc must all have the same format as the ones used for the duration (see above). The list of timestamps is separated by commas. After the input stream has reached the current split point's timestamp a new file is created. Then the next split point given in this list is used.</p>
<p>The 'timestamps:' prefix must not be omitted.</p> 
<p>4.Keeping specific parts by specifying timestamp ranges while discarding others.</p><p>Syntax: <b>--split</b> parts:<i>start1</i>-<i>end1</i>[,[+]<i>start2</i>-<i>end2</i>[,[+]<i>start3</i>-<i>end3</i>...]]</p>
<p>Examples:</p>

<p>1.--split parts:00:01:20-00:02:45,00:05:50-00:10:30</p>

<p>2.--split parts:00:01:20-00:02:45,+00:05:50-00:10:30</p>

<p>3.--split parts:-00:02:45,00:05:50-</p>
<p>The parts mode tells <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) to keep certain ranges of timestamps while discarding others. The ranges to keep have to be listed after the parts: keyword and be separated by commas. A range itself consists of a start and an end timestamp in the same format the other variations of <i>--split</i> accept (e.g. both 00:01:20 and 80s refer to the same timestamp).</p>
<p>If a start timestamp is left out then it defaults to the previous range's end timestamp. If there was no previous range then it defaults to the start of the file (see example 3).</p>
<p>If an end timestamp is left out then it defaults to the end of the source files which basically tells <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) to keep the rest (see example 3).</p>
<p>Normally each range will be written to a new file. This can be changed so that consecutive ranges are written to the same file. For that the user has to prefix the start timestamp with a +. This tells <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) not to create a new file and instead append the range to the same file the previous range was written to. Timestamps will be adjusted so that there will be no gap in the output file even if there was a gap in the two ranges in the input file.</p>
<p>In example 1 <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will create two files. The first will contain the content starting from 00:01:20 until 00:02:45. The second file will contain the content starting from 00:05:50 until 00:10:30.</p>
<p>In example 2 <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will create only one file. This file will contain both the content starting from 00:01:20 until 00:02:45 and the content starting from 00:05:50 until 00:10:30.</p>
<p>In example 3 <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will create two files. The first will contain the content from the start of the source files until 00:02:45. The second file will contain the content starting from 00:05:50 until the end of the source files.</p>

<p><br/>
<b>Note</b>
<br/>
Note that <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) only makes decisions about splitting at key frame positions. This applies to both the start and the end of each range. So even if an end timestamp is between two key frames <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will continue outputting the frames up to but excluding the following key frame.</p> 
<p>5.Keeping specific parts by specifying frame/field number ranges while discarding others.</p><p>Syntax: <b>--split</b> parts-frames:<i>start1</i>-<i>end1</i>[,[+]<i>start2</i>-<i>end2</i>[,[+]<i>start3</i>-<i>end3</i>...]]</p>
<p>Examples:</p>

<p>1.--split parts-frames:137-258,548-1211</p>

<p>2.--split parts-frames:733-912,+1592-2730</p>

<p>3.--split parts-frames:-430,2512-</p>
<p>The parts-frames mode tells <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) to keep certain ranges of frame/field numbers while discarding others. The ranges to keep have to be listed after the parts-frames: keyword and be separated by commas. A range itself consists of a start and an end frame/field number. Numbering starts at 1.</p>
<p>If a start number is left out then it defaults to the previous range's end number. If there was no previous range then it defaults to the start of the file (see example 3).</p>
<p>If an end number is left out then it defaults to the end of the source files which basically tells <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) to keep the rest (see example 3).</p>
<p>Normally each range will be written to a new file. This can be changed so that consecutive ranges are written to the same file. For that the user has to prefix the start number with a +. This tells <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) not to create a new file and instead append the range to the same file the previous range was written to. Timestamps will be adjusted so that there will be no gap in the output file even if there was a gap in the two ranges in the input file.</p>

<p><br/>
<b>Note</b>
<br/>
Note that <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) only makes decisions about splitting at key frame positions. This applies to both the start and the end of each range. So even if an end frame/field number is between two key frames <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will continue outputting the frames up to but excluding the following key frame.</p>
<p>In example 1 <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will create two files. The first will contain the content starting from the first key frame at or after 137 up to but excluding the first key frame at or after 258. The second file will contain the content starting from 548 until 1211.</p><p>In example 2 <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will create only one file. This file will contain both the content starting from 733 until 912 and the content starting from 1592 until 2730.</p>
<p>In example 3 <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will create two files. The first will contain the content from the start of the source files until 430. The second file will contain the content starting from 2512 until the end of the source files.</p>
<p>This mode considers only the first video track that is output. If no video track is output no splitting will occur.</p>

<p><br/>
<b>Note</b>
<br/>
The numbers given with this argument are interpreted based on the number of Matroska blocks that are output. A single Matroska block contains either a full frame (for progressive content) or a single field (for interlaced content). mkvmerge does not distinguish between those two and simply counts the number of blocks. For example: If one wanted to split after the 25th full frame with interlaced content one would have to use 50 (two fields per full frame) as the split point.</p> 
<p>6.Splitting after specific frames/fields.</p><p>Syntax: <b>--split</b> frames:<i>A</i>[,<i>B</i>[,<i>C</i>...]]</p>
<p>Example: --split frames:120,237,891</p>
<p>The parameters <i>A</i>, <i>B</i>, <i>C</i> etc must all be positive integers. Numbering starts at 1. The list of frame/field numbers is separated by commas. After the input stream has reached the current split point's frame/field number a new file is created. Then the next split point given in this list is used.</p>
<p>The 'frames:' prefix must not be omitted.</p>
<p>This mode considers only the first video track that is output. If no video track is output no splitting will occur.</p>

<p><br/>
<b>Note</b>
<br/>
The numbers given with this argument are interpreted based on the number of Matroska blocks that are output. A single Matroska block contains either a full frame (for progressive content) or a single field (for interlaced content). mkvmerge does not distinguish between those two and simply counts the number of blocks. For example: If one wanted to split after the 25th full frame with interlaced content one would have to use 50 (two fields per full frame) as the split point.</p> 
<p>7.Splitting before specific chapters.</p><p>Syntax: <b>--split</b> chapters:all or <b>--split</b> chapters:<i>A</i>[,<i>B</i>[,<i>C</i>...]]</p>
<p>Example: --split chapters:5,8</p>
<p>The parameters <i>A</i>, <i>B</i>, <i>C</i> etc must all be positive integers. Numbering starts at 1. The list of chapter numbers is separated by commas. Splitting will occur right before the first key frame whose timestamp is equal to or bigger than the start timestamp for the chapters whose numbers are listed. A chapter starting at 0s is never considered for splitting and discarded silently.</p>
<p>The keyword all can be used instead of listing all chapter numbers manually.</p>
<p>The 'chapters:' prefix must not be omitted.</p>

<p><br/>
<b>Note</b>
<br/>
The Matroska file format supports arbitrary deeply nested chapter structures called 'edition entries' and 'chapter atoms'. However, this mode only considers the top-most level of chapters across all edition entries.</p> <p>For this splitting mode the output filename is treated differently than for the normal operation. It may contain a <b>printf</b> like expression '%d' including an optional field width, e.g. '%02d'. If it does then the current file number will be formatted appropriately and inserted at that point in the filename. If there is no such pattern then a pattern of '-%03d' is assumed right before the file's extension: '-o output.mkv' would result in 'output-001.mkv' and so on. If there's no extension then '-%03d' will be appended to the name.</p>
<p>Another possible pattern is '%c' which will be replaced by the name of the first chapter in the file. Note that when '%c' is present, the pattern '-%03d' will not be added automatically.</p> <p><b>--link</b></p>
<p>Link files to one another when splitting the output file. See the section on file linking below for details.</p>
<p><b>--link-to-previous</b> <i>segment-UID</i></p>
<p>Links the first output file to the segment with the segment UID given by the <i>segment-UID</i> parameter. See the section on file linking below for details.</p><p>If SID starts with = then its rest is interpreted as the name of a Matroska file whose segment UID is read and used.</p> <p><b>--link-to-next</b> <i>segment-UID</i></p>
<p>Links the last output file to the segment with the segment UID given by the <i>segment-UID</i> parameter. See the section on file linking below for details.</p><p>If SID starts with = then its rest is interpreted as the name of a Matroska file whose segment UID is read and used.</p> <p><b>--append-mode</b> <i>mode</i></p>
<p>Determines how timestamps are calculated when appending files. The parameter <i>mode</i> can have two values: 'file' which is also the default and 'track'.</p><p>When mkvmerge appends a track (called 'track2_1' from now on) from a second file (called 'file2') to a track (called 'track1_1') from the first file (called 'file1') then it has to offset all timestamps for 'track2_1' by an amount. For 'file' mode this amount is the highest timestamp encountered in 'file1' even if that timestamp was from a different track than 'track1_1'. In track mode the offset is the highest timestamp of 'track1_1'.</p>
<p>Unfortunately mkvmerge cannot detect which mode to use reliably. Therefore it defaults to 'file' mode. 'file' mode usually works better for files that have been created independently of each other; e.g. when appending AVI or MP4 files. 'track' mode may work better for sources that are essentially just parts of one big file, e.g. for VOB and EVO files.</p>
<p>Subtitle tracks are always treated as if 'file' mode were active even if 'track' mode actually is.</p> <p><b>--append-to</b> <i>SFID1:STID1:DFID1:DTID1</i><i>[,...]</i></p>
<p>This option controls to which track another track is appended. Each spec contains four IDs: a file ID, a track ID, a second file ID and a second track ID. The first pair, &quot;source file ID&quot; and &quot;source track ID&quot;, identifies the track that is to be appended. The second pair, &quot;destination file ID&quot; and &quot;destination track ID&quot;, identifies the track the first one is appended to.</p><p>If this option has been omitted then a standard mapping is used. This standard mapping appends each track from the current file to a track from the previous file with the same track ID. This allows for easy appending if a movie has been split into two parts and both file have the same number of tracks and track IDs with the command <b>mkvmerge -o output.mkv part1.mkv +part2.mkv</b>.</p> <p><b>+</b></p>
<p>A single '+' causes the next file to be appended instead of added. The '+' can also be put in front of the next file name. Therefore the following two commands are equivalent:</p> <pre>$ mkvmerge -o full.mkv file1.mkv + file2.mkv
$ mkvmerge -o full.mkv file1.mkv +file2.mkv</pre> <p><b>[</b> <i>file1</i> <i>file2</i> <b>]</b></p>
<p>If multiple file names are contained in a pair of square brackets then the second and all following files will be appended to the first file named within the brackets.</p><p>This is an alternative syntax to using '+' between the file names. Therefore the following two commands are equivalent:</p>
 <pre>$ mkvmerge -o full.mkv file1.mkv + file2.mkv
$ mkvmerge -o full.mkv '[' file1.mkv file2.mkv ']'</pre> <p><b>=</b></p>
<p>For certain file types (MPEG program streams = VOBs) <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) normally looks for files in the same directory as an input file that have the same base name and only differ in their running number (e.g. 'VTS_01_1.VOB', 'VTS_01_2.VOB', 'VTS_01_3.VOB' etc) and treats all of those files as if they were concatenated into a single big file. This option, a single '=', causes mkvmerge not to look for those additional files.</p><p>The '=' can also be put in front of the next file name. Therefore the following two commands are equivalent:</p>
 <pre>$ mkvmerge -o full.mkv = file1.vob
$ mkvmerge -o full.mkv =file1.vob</pre> <p><b>(</b> <i>file1</i> <i>file2</i> <b>)</b></p>
<p>If multiple file names are contained in a pair of parenthesis then those files will be treated as if they were concatenated into a single big file consisting of the content of each of the files one after the other.</p><p>This can be used for e.g. VOB files coming from a DVD or MPEG transport streams. It cannot be used if each file contains its own set of headers which is usually the case with stand-alone files like AVI or MP4.</p>
<p>Putting a file name into parenthesis also prevents <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) from looking for additional files with the same base name as described in option <b>=</b>. Therefore these two command lines are equivalent:</p>
 <pre>$ mkvmerge -o out.mkv = file.mkv
$ mkvmerge -o out.mkv '(' file.mkv ')'</pre> <p>Several things should be noted:</p>

<p>1.There must be spaces both after the opening and before the closing parenthesis.</p>

<p>2.Every parameter between parenthesis is interpreted as a file name. Therefore all options applying to this logical file must be listed before the opening parenthesis.</p>

<p>3.Some shells treat parenthesis as special characters. Hence you must escape or quote them as shown in the example above.</p> <h3>Attachment support (more global options)</h3>
<p><b>--attachment-description</b> <i>description</i></p>
<p>Plain text description of the following attachment. Applies to the next <b>--attach-file</b> or <b>--attach-file-once</b> option.</p>
<p><b>--attachment-mime-type</b> <i>MIME type</i></p>
<p>MIME type of the following attachment. Applies to the next <b>--attach-file</b> or <b>--attach-file-once</b> option. A list of officially recognized MIME types can be found e.g. at <b>the IANA homepage</b>[2]. The MIME type is mandatory for an attachment.</p><p>If no MIME type is given a for an attachment, its type will be detected automatically.</p> <p><b>--attachment-name</b> <i>name</i></p>
<p>Sets the name that will be stored in the output file for this attachment. If this option is not given then the name will be derived from the file name of the attachment as given with the <b>--attach-file</b> or the <b>--attach-file-once</b> option.</p>
<p><b>--attach-file</b> <i>file-name</i>, <b>--attach-file-once</b> <i>file-name</i></p>
<p>Creates a file attachment inside the Matroska file. The difference between the two forms is that during splitting the files attached with <b>--attach-file</b> are attached to all output files while the ones attached with <b>--attach-file-once</b> are only attached to the first file created. If splitting is not used then both do the same.</p><p><b><a href="/docs/linux/man/1-mkvextract/">mkvextract</a></b>(1) can be used to extract attached files from a Matroska file.</p> <p><b>--enable-legacy-font-mime-types</b></p>
<p>Enables the use of legacy MIME types for certain types of font attachments. For example, 'application/x-truetype-font' will be used for TrueType fonts instead of 'fonts/ttf'.</p><p>This affects both new attachments if its MIME type is detected automatically and existing attachments whose stored MIME types will be remapped to the legacy ones.</p>
<p>The affected MIME types are 'font/sfnt', 'font/ttf' and 'font/collection' which are all mapped to 'application/x-truetype-fonts' and 'font/otf' which is mapped to 'application/vnd.ms-opentype'.</p> <h3>Options that can be used for each input file</h3>
<p><b>-a</b>, <b>--audio-tracks</b> <i>[!]</i><i>n,m,...</i></p>
<p>Copy the audio tracks <i>n</i>, <i>m</i> etc. The numbers are track IDs which can be obtained with the <b>--identify</b> switch. They're not simply the track numbers (see section track IDs). Default: copy all audio tracks.</p><p>Instead of track IDs you can also provide ISO 639-2 language codes. This will only work for source files that provide language tags for their tracks.</p>
<p>Default: copy all tracks of this kind.</p>
<p>If the IDs are prefixed with ! then the meaning is reversed: copy all tracks of this kind but the ones listed after the !.</p> <p><b>-d</b>, <b>--video-tracks</b> <i>[!]</i><i>n,m,...</i></p>
<p>Copy the video tracks <i>n</i>, <i>m</i> etc. The numbers are track IDs which can be obtained with the <b>--identify</b> switch. They're not simply the track numbers (see section track IDs). Default: copy all video tracks.</p><p>Instead of track IDs you can also provide ISO 639-2 language codes. This will only work for source files that provide language tags for their tracks.</p>
<p>If the IDs are prefixed with ! then the meaning is reversed: copy all tracks of this kind but the ones listed after the !.</p> <p><b>-s</b>, <b>--subtitle-tracks</b> <i>[!]</i><i>n,m,...</i></p>
<p>Copy the subtitle tracks <i>n</i>, <i>m</i> etc. The numbers are track IDs which can be obtained with the <b>--identify</b> switch. They're not simply the track numbers (see section track IDs). Default: copy all subtitle tracks.</p><p>Instead of track IDs you can also provide ISO 639-2 language codes. This will only work for source files that provide language tags for their tracks.</p>
<p>If the IDs are prefixed with ! then the meaning is reversed: copy all tracks of this kind but the ones listed after the !.</p> <p><b>-b</b>, <b>--button-tracks</b> <i>[!]</i><i>n,m,...</i></p>
<p>Copy the button tracks <i>n</i>, <i>m</i> etc. The numbers are track IDs which can be obtained with the <b>--identify</b> switch. They're not simply the track numbers (see section track IDs). Default: copy all button tracks.</p><p>Instead of track IDs you can also provide ISO 639-2 language codes. This will only work for source files that provide language tags for their tracks.</p>
<p>If the IDs are prefixed with ! then the meaning is reversed: copy all tracks of this kind but the ones listed after the !.</p> <p><b>--track-tags</b> <i>[!]</i><i>n,m,...</i></p>
<p>Copy the tags for tracks <i>n</i>, <i>m</i> etc. The numbers are track IDs which can be obtained with the <b>--identify</b> switch (see section track IDs). They're not simply the track numbers. Default: copy tags for all tracks.</p><p>If the IDs are prefixed with ! then the meaning is reversed: copy everything but the IDs listed after the !.</p> <p><b>-m</b>, <b>--attachments</b> <i>[!]</i><i>n</i><i>[:all|first]</i><i>,m</i><i>[:all|first]</i><i>,...</i></p>
<p>Copy the attachments with the IDs <i>n</i>, <i>m</i> etc to all or only the first output file. Each ID can be followed by either ':all' (which is the default if neither is entered) or ':first'. If splitting is active then those attachments whose IDs are specified with ':all' are copied to all of the resulting output files while the others are only copied into the first output file. If splitting is not active then both variants have the same effect.</p><p>The default is to copy all attachments to all output files.</p>
<p>If the IDs are prefixed with ! then the meaning is reversed: copy everything but the IDs listed after the !.</p> <p><b>-A</b>, <b>--no-audio</b></p>
<p>Don't copy any audio track from this file.</p>
<p><b>-D</b>, <b>--no-video</b></p>
<p>Don't copy any video track from this file.</p>
<p><b>-S</b>, <b>--no-subtitles</b></p>
<p>Don't copy any subtitle track from this file.</p>
<p><b>-B</b>, <b>--no-buttons</b></p>
<p>Don't copy any button track from this file.</p>
<p><b>-T</b>, <b>--no-track-tags</b></p>
<p>Don't copy any track specific tags from this file.</p>
<p><b>--no-chapters</b></p>
<p>Don't copy chapters from this file.</p>
<p><b>-M</b>, <b>--no-attachments</b></p>
<p>Don't copy attachments from this file.</p>
<p><b>--no-global-tags</b></p>
<p>Don't copy global tags from this file.</p>
<p><b>--regenerate-track-uids</b></p>
<p>When this option is used for a Matroska source file, <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will create new random unique track IDs instead of keeping the existing ones in the file. Existing track UIDs in chapters &amp; tags read from the same file will be remapped to the newly generated values.</p><p>This behavior is enabled automatically for Matroska files created by the MakeMKV software. The reason is that MakeMKV uses consecutive numbers (1, 2, 3...) as UIDs instead of generating random ones.</p> <p><b>-y</b>, <b>--sync</b> <i>TID:d</i><i>[,o[/p]]</i></p>
<p>Adjust the timestamps of the track with the id <i>TID</i> by <i>d</i> ms. The track IDs are the same as the ones given with <b>--identify</b> (see section track IDs).</p><p><i>o</i>/<i>p</i>: adjust the timestamps by <i>o</i>/<i>p</i> to fix linear drifts. <i>p</i> defaults to 1 if omitted. Both <i>o</i> and <i>p</i> can be floating point numbers.</p>
<p>Defaults: no manual sync correction (which is the same as <i>d</i> = <b>0</b> and <i>o</i>/<i>p</i> = <b>1.0</b>).</p>
<p>This option can be used multiple times for an input file applying to several tracks by selecting different track IDs each time.</p> <p><b>--cues</b> <i>TID:none|iframes|all</i></p>
<p>Controls for which tracks cue (index) entries are created for the given track (see section track IDs). 'none' inhibits the creation of cue entries. For 'iframes' only blocks with no backward or forward references ( = I frames in video tracks) are put into the cue sheet. 'all' causes <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) to create cue entries for all blocks which will make the file very big.</p><p>The default is 'iframes' for video and subtitle tracks and 'none' for audio tracks. See also option <b>--no-cues</b> which inhibits the creation of cue entries regardless of the <b>--cues</b> options used.</p>
<p>This option can be used multiple times for an input file applying to several tracks by selecting different track IDs each time.</p> <p><b>--default-track-flag</b> <i>TID</i><i>[:bool]</i></p>
<p>Sets the &quot;default track&quot; flag for the given track (see section track IDs) if the optional argument <i>bool</i> is set to <b>1</b> or if it isn't present. The flag will be set if the source container doesn't provide that information and the user doesn't specify it via this option.</p><p>If the user does not explicitly select a track during playback, the player should select one of the tracks that has its &quot;default track&quot; flag set, taking user preferences such as their preferred language into account.</p>
<p>This option can be used multiple times for an input file applying to several tracks by selecting different track IDs each time.</p> <p><b>--track-enabled-flag</b> <i>TID</i><i>[:bool]</i></p>
<p>Sets the &quot;track enabled&quot; flag for the given track (see section track IDs) to the given value <i>bool</i> (0 or 1; defaults to 1 if not specified). Tracks are enabled by default if no option is specified for them and the source container doesn't provide this information either.</p><p>Only tracks whose &quot;track enabled&quot; flag is set should be considered for playback.</p>
<p>This option can be used multiple times for an input file applying to several tracks by selecting different track IDs each time.</p> <p><b>--forced-display-flag</b> <i>TID</i><i>[:bool]</i></p>
<p>Sets the &quot;forced display&quot; flag for the given track (see section track IDs) if the optional argument <i>bool</i> is set to <b>1</b> or if it isn't present. Use this for tracks containing onscreen text or foreign-language dialogue.</p><p>This option can be used multiple times for an input file applying to several tracks by selecting different track IDs each time.</p> <p><b>--hearing-impaired-flag</b> <i>TID</i><i>[:bool]</i></p>
<p>Sets the &quot;hearing impaired&quot; flag for the given track (see section track IDs) if the optional argument <i>bool</i> is set to <b>1</b> or if it isn't present. This flag can be set if the track is suitable for users with hearing impairments.</p><p>This option can be used multiple times for an input file applying to several tracks by selecting different track IDs each time.</p> <p><b>--visual-impaired-flag</b> <i>TID</i><i>[:bool]</i></p>
<p>Sets the &quot;visual impaired&quot; flag for the given track (see section track IDs) if the optional argument <i>bool</i> is set to <b>1</b> or if it isn't present. This flag can be set if the track is suitable for users with visual impairments.</p><p>This option can be used multiple times for an input file applying to several tracks by selecting different track IDs each time.</p> <p><b>--text-descriptions-flag</b> <i>TID</i><i>[:bool]</i></p>
<p>Sets the &quot;text descriptions&quot; flag for the given track (see section track IDs) if the optional argument <i>bool</i> is set to <b>1</b> or if it isn't present. This flag can be set if the track contains textual descriptions of video content suitable for playback via a text-to-speech system for a visually-impaired user.</p><p>This option can be used multiple times for an input file applying to several tracks by selecting different track IDs each time.</p> <p><b>--original-flag</b> <i>TID</i><i>[:bool]</i></p>
<p>Sets the &quot;original language&quot; flag for the given track (see section track IDs) if the optional argument <i>bool</i> is set to <b>1</b> or if it isn't present. This flag can be set if the track is in the content's original language (not a translation).</p><p>This option can be used multiple times for an input file applying to several tracks by selecting different track IDs each time.</p> <p><b>--commentary-flag</b> <i>TID</i><i>[:bool]</i></p>
<p>Sets the &quot;commentary&quot; flag for the given track (see section track IDs) if the optional argument <i>bool</i> is set to <b>1</b> or if it isn't present. This flag can be set if the track contains commentary.</p><p>This option can be used multiple times for an input file applying to several tracks by selecting different track IDs each time.</p> <p><b>--track-name</b> <i>TID:name</i></p>
<p>Sets the track name for the given track (see section track IDs) to <i>name</i>.</p>
<p><b>--language</b> <i>TID:language</i></p>
<p>Sets the language for the given track (see section track IDs). Both ISO 639-2 language codes and ISO 639-1 country codes are allowed. The country codes will be converted to language codes automatically. All languages including their ISO 639-2 codes can be listed with the <b>--list-languages</b> option.</p><p>This option can be used multiple times for an input file applying to several tracks by selecting different track IDs each time.</p> <p><b>-t</b>, <b>--tags</b> <i>TID:file-name</i></p>
<p>Read tags for the track with the number <i>TID</i> from the file <i>file-name</i>. See the section about tags below for details.</p>
<p><b>--aac-is-sbr</b> <i>TID</i><i>[:0|1]</i></p>
<p>Tells <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) that the track with the ID <i>TID</i> is SBR AAC (also known as HE-AAC or AAC+). This options is needed if a) the source file is an AAC file (<i>not</i> for a Matroska file) and b) the AAC file contains SBR AAC data. The reason for this switch is that it is technically impossible to automatically tell normal AAC data from SBR AAC data without decoding a complete AAC frame. As there are several patent issues with AAC decoders <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will never contain this decoding stage. So for SBR AAC files this switch is mandatory. The resulting file might not play back correctly or even not at all if the switch was omitted.</p><p>If the source file is a Matroska file then the CodecID should be enough to detect SBR AAC. However, if the CodecID is wrong then this switch can be used to correct that.</p>
<p>If mkvmerge wrongfully detects that an AAC file is SBR then you can add ':0' to the track ID.</p> <p><b>--audio-emphasis</b> <i>TID:n|symbolic-name</i></p>
<p>Sets the emphasis for the audio track with the track ID <i>TID</i>. The mode can either be a number <i>n</i> (certain values between <b>0</b> and <b>16</b>) or a symbolic name. All valid numbers &amp; symbolic names can be listed with the <b>--list-audio-emphasis</b> option.</p>
<p><b>--reduce-to-core</b> <i>TID</i></p>
<p>Some audio codecs have a lossy core and optional extensions that implement lossless decoding. This option tells <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) to only copy the core but not the extensions. By default <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) copies both the core and the extensions.</p><p>Currently only DTS tracks are affected by this option. TrueHD tracks that contain an embedded AC-3 core are instead presented as two separate tracks for which the user can select which track to copy. For DTS such a scheme would not work as the HD extensions cannot be decoded by themselves – unlike the TrueHD data.</p> <p><b>--remove-dialog-normalization-gain</b> <i>TID</i></p>
<p>Some audio codecs contain header fields that tell the decoder or player to apply a (usually negative) gain for dialog normalization. This option tells <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) to remove or minimize that gain by modifying the corresponding header fields.</p><p>Currently only AC-3, DTS and TrueHD tracks are affected by this option.</p> <p><b>--timestamps</b> <i>TID:file-name</i></p>
<p>Read the timestamps to be used for the specific track ID from <i>file-name</i>. These timestamps forcefully override the timestamps that <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) normally calculates. Read the section about external timestamp files.</p>
<p><b>--default-duration</b> <i>TID:x</i></p>
<p>Forces the default duration of a given track to the specified value. Also modifies the track's timestamps to match the default duration. The argument <i>x</i> must be postfixed with 's', 'ms', 'us', 'ns', 'fps', 'p' or 'i' to specify the default duration in seconds, milliseconds, microseconds, nanoseconds, 'frames per second', 'progressive frames per second' or 'interlaced frames per second' respectively. The number <i>x</i> itself can be a floating point number or a fraction.</p><p>If the default duration is not forced then mkvmerge will try to derive the track's default duration from the container and/or the encoded bitstream for certain track types, e.g. AVC/H.264 or MPEG-2.</p>
<p>This option can also be used to change the FPS of video tracks without having to use an external timestamp file.</p> <p><b>--fix-bitstream-timing-information</b> <i>TID</i><i>[:0|1]</i></p>
<p>Normally <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) does not change the timing information (frame/field rate) stored in the video bitstream. With this option that information is adjusted to match the container timing information. The container timing information can come from various sources: from the command line (see option <b>--default-duration</b>), the source container or derived from the bitstream.</p>
<p><br/>
<b>Note</b>
<br/>
This has only been implemented for AVC/H.264 video tracks so far.</p> <p><b>--compression</b> <i>TID:n</i></p>
<p>Selects the compression method to be used for the track. Note that the player also has to support this method. Valid values are 'none', 'zlib' and 'mpeg4_p2'/'mpeg4p2'.</p><p>The compression method 'mpeg4_p2'/'mpeg4p2' is a special compression method called 'header removal' that is only available for MPEG4 part 2 video tracks.</p>
<p>The default for some subtitle types is 'zlib' compression. This compression method is also the one that most if not all playback applications support. Support for other compression methods other than 'none' is not assured.</p> <h3>Options that only apply to video tracks</h3>
<p><b>-f</b>, <b>--fourcc</b> <i>TID:FourCC</i></p>
<p>Forces the FourCC to the specified value. Works only for video tracks in the 'MS compatibility mode'.</p>
<p><b>--display-dimensions</b> <i>TID:widthxheight</i></p>
<p>Matroska files contain two values that set the display properties that a player should scale the image on playback to: display width and display height. These values can be set with this option, e.g. '1:640x480'.</p><p>Another way to specify the values is to use the <b>--aspect-ratio</b> or the <b>--aspect-ratio-factor</b> option (see below). These options are mutually exclusive.</p> <p><b>--aspect-ratio</b> <i>TID:ratio|width/height</i></p>
<p>Matroska files contain two values that set the display properties that a player should scale the image on playback to: display width and display height. With this option <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will automatically calculate the display width and display height based on the image's original width and height and the aspect ratio given with this option. The ratio can be given either as a floating point number <i>ratio</i> or as a fraction '<i>width</i>/<i>height</i>', e.g. '16/9'.</p><p>Another way to specify the values is to use the <b>--aspect-ratio-factor</b> or <b>--display-dimensions</b> options (see above and below). These options are mutually exclusive.</p> <p><b>--aspect-ratio-factor</b> <i>TID:factor|n/d</i></p>
<p>Another way to set the aspect ratio is to specify a <i>factor</i>. The original aspect ratio is first multiplied with this <i>factor</i> and used as the target aspect ratio afterwards.</p><p>Another way to specify the values is to use the <b>--aspect-ratio</b> or <b>--display-dimensions</b> options (see above). These options are mutually exclusive.</p> <p><b>--cropping</b> <i>TID:left,top,right,bottom</i></p>
<p>Sets the pixel cropping parameters of a video track to the given values.</p>
<p><b>--color-matrix-coefficients</b> <i>TID:n</i></p>
<p>Sets the matrix coefficients of the video used to derive luma and chroma values from red, green and blue color primaries. The parameter <i>n</i> is an integer rangeing from <b>0</b> and <b>10</b>.</p><p>Valid values and their meaning are:</p>
<p><b>0</b>: GBR, <b>1</b>: BT709, <b>2</b>: unspecified, <b>3</b>: reserved, <b>4</b>: FCC, <b>5</b>: BT470BG, <b>6</b>: SMPTE 170M, <b>7</b>: SMPTE 240M, <b>8</b>: YCOCG, <b>9</b>: BT2020 non-constant luminance, <b>10</b>: BT2020 constant luminance</p> <p><b>--color-bits-per-channel</b> <i>TID:n</i></p>
<p>Sets the number of coded bits for a color channel. A value of <b>0</b> indicates that the number of bits is unspecified.</p>
<p><b>--chroma-subsample</b> <i>TID:hori,vert</i></p>
<p>The amount of pixels to remove in the Cr and Cb channels for every pixel not removed horizontally/vertically.</p><p>Example: For video with 4:2:0 chroma subsampling, the parameter should be set to <i>TID</i>:<b>1</b>,<b>1</b>.</p> <p><b>--cb-subsample</b> <i>TID:hori,vert</i></p>
<p>The amount of pixels to remove in the Cb channel for every pixel not removed horizontally/vertically. This is additive with <b>--chroma-subsample</b>.</p><p>Example: For video with 4:2:1 chroma subsampling, the parameter <b>--chroma-subsample</b> should be set to <i>TID</i>:<b>1</b>,<b>0</b> and Cb-subsample should be set to <i>TID</i>:<b>1</b>,<b>0</b>.</p> <p><b>--chroma-siting</b> <i>TID:hori,vert</i></p>
<p>Sets how chroma is sited horizontally/vertically (<b>0</b>: unspecified, <b>1</b>: top collocated, <b>2</b>: half).</p>
<p><b>--color-range</b> <i>TID:n</i></p>
<p>Sets the clipping of the color ranges (<b>0</b>: unspecified, <b>1</b>: broadcast range, <b>2</b>: full range (no clipping), <b>3</b>: defined by MatrixCoefficients/TransferCharacteristics).</p>
<p><b>--color-transfer-characteristics</b> <i>TID:n</i></p>
<p>The transfer characteristics of the video.</p><p>Valid values and their meaning are:</p>
<p><b>0</b>: reserved, <b>1</b>: ITU-R BT.709, <b>2</b>: unspecified, <b>3</b>: reserved, <b>4</b>: gamma 2.2 curve, <b>5</b>: gamma 2.8 curve, <b>6</b>: SMPTE 170M, <b>7</b>: SMPTE 240M, <b>8</b>: linear, <b>9</b>: log, <b>10</b>: log sqrt, <b>11</b>: IEC 61966-2-4, <b>12</b>: ITU-R BT.1361 extended color gamut, <b>13</b>: IEC 61966-2-1, <b>14</b>: ITU-R BT.2020 10 bit, <b>15</b>: ITU-R BT.2020 12 bit, <b>16</b>: SMPTE ST 2084, <b>17</b>: SMPTE ST 428-1; <b>18</b>: ARIB STD-B67 (HLG)</p> <p><b>--color-primaries</b> <i>TID:n</i></p>
<p>Sets the color primaries of the video.</p><p>Valid values and their meaning are:</p>
<p><b>0</b>: reserved, <b>1</b>: ITU-R BT.709, <b>2</b>: unspecified, <b>3</b>: reserved, <b>4</b>: ITU-R BT.470M, <b>5</b>: ITU-R BT.470BG, <b>6</b>: SMPTE 170M, <b>7</b>: SMPTE 240M, <b>8</b>: FILM, <b>9</b>: ITU-R BT.2020, <b>10</b>: SMPTE ST 428-1, <b>22</b>: JEDEC P22 phosphors</p> <p><b>--max-content-light</b> <i>TID:n</i></p>
<p>Sets the maximum brightness of a single pixel (Maximum Content Light Level) in candelas per square meter (cd/m²). The value of <i>n</i> should be a non-negtive integer.</p>
<p><b>--max-frame-light</b> <i>TID:n</i></p>
<p>Sets the maximum brightness of a single full frame (Maximum Frame-Average Light Level) in candelas per square meter (cd/m²). The value of <i>n</i> should be a non-negtive integer.</p>
<p><b>--chromaticity-coordinates</b> <i>TID:red-x,red-y,green-x,green-y,blue-x,blue-y</i></p>
<p>Sets the red/green/blue chromaticity coordinates as defined by CIE 1931.</p>
<p><b>--white-color-coordinates</b> <i>TID:x,y</i></p>
<p>Sets the white color chromaticity coordinates as defined by CIE 1931.</p>
<p><b>--max-luminance</b> <i>TID:float</i></p>
<p>Sets the maximum luminance in candelas per square meter (cd/m²). The value should be less than 9999.99.</p>
<p><b>--min-luminance</b> <i>TID:float</i></p>
<p>Sets the minimum luminance in candelas per square meter (cd/m²). The value should be less than 999.9999.</p>
<p><b>--projection-type</b> <i>TID:method</i></p>
<p>Sets the video projection method used. Valid values are 0 (rectangular projection), 1 (equirectangular projection), 2 (cubemap projection) and 3 (mesh projection).</p>
<p><b>--projection-private</b> <i>TID:data</i></p>
<p>Sets private data that only applies to a specific projection. Data must be given as hex numbers with or without the &quot;0x&quot; prefix, with or without spaces.</p>
<p><b>--projection-pose-yaw</b> <i>TID:float</i></p>
<p>Specifies a yaw rotation to the projection.</p>
<p><b>--projection-pose-pitch</b> <i>TID:float</i></p>
<p>Specifies a pitch rotation to the projection.</p>
<p><b>--projection-pose-roll</b> <i>TID:float</i></p>
<p>Specifies a roll rotation to the projection.</p>
<p><b>--field-order</b> <i>TID:n</i></p>
<p>Sets the field order for the video track with the track ID <i>TID</i>. The order must be one of the following numbers:</p><p><b>0</b>: progressive; <b>1</b>: interlaced with top field displayed first and top field stored first; <b>2</b>: undetermined field order; <b>6</b>: interlaced with bottom field displayed first and bottom field stored first; <b>9</b>: interlaced with bottom field displayed first and top field stored first; <b>14</b>: interlaced with top field displayed first and bottom field stored first</p> <p><b>--stereo-mode</b> <i>TID:n|symbolic-name</i></p>
<p>Sets the stereo mode for the video track with the track ID <i>TID</i>. The mode can either be a number <i>n</i> between <b>0</b> and <b>14</b> or a symbolic name. All valid numbers &amp; names can be listed with the <b>--list-stereo-modes</b> option.</p> <h3>Options that only apply to text subtitle tracks</h3>
<p><b>--sub-charset</b> <i>TID:character-set</i></p>
<p>Sets the character set for the conversion to UTF-8 for UTF-8 subtitles for the given track ID. If not specified the charset will be derived from the current locale settings. Note that a charset is not needed for subtitles read from Matroska files or from Kate streams, as these are always stored in UTF-8. See the section about text files and character sets for an explanation how <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) converts between character sets.</p><p>This option can be used multiple times for an input file applying to several tracks by selecting different track IDs each time.</p> <h3>Other options</h3>
<p><b>-i</b>, <b>--identify</b> <i>file-name</i></p>
<p>Will let <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) probe the single file and report its type, the tracks contained in the file and their track IDs. If this option is used then the only other option allowed is the filename.</p><p>The output format used for the result can be changed with the option --identification-format.</p> <p><b>-J</b> <i>file-name</i></p>
<p>This is a convenient alias for &quot;--identification-format json --identify file-name&quot;.</p>
<p><b>-F</b>, <b>--identification-format</b> <i>format</i></p>
<p>Determines the output format used by the --identify option. The following formats are supported: text (the default if this option isn't used) and json.</p>
<p>1.The text format is short and human-readable. It consists of one line per item found (container, tracks, attachments etc.).</p><p>This format is not meant to be parsed. The output will be translated into the language <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) uses (see also --ui-language).</p> 
<p>2.The json format outputs a machine-readable JSON representation. This format follows the JSON schema described in the following file:</p><p><b>mkvmerge-identification-output-schema-v20.json</b>[3]</p>
<p>All versions of the JSON schema are available both online and in the released source code archives.</p> <p><b>--probe-range-percentage</b> <i>percentage</i></p>
<p>File types such as MPEG program and transport streams (.vob, .m2ts) require parsing a certain amount of data in order to detect all tracks contained in the file. This amount is 0.3% of the source file's size or 10 MB, whichever is higher.</p><p>If tracks are known to be present but not found then the percentage to probe can be changed with this option. The minimum of 10 MB is built-in and cannot be changed.</p> <p><b>--list-audio-emphasis</b></p>
<p>Lists all valid numbers &amp; their corresponding symbolic names for the <b>--audio-emphasis</b> option.</p>
<p><b>--list-languages</b></p>
<p>Lists all languages and their ISO 639-2 code which can be used with the <b>--language</b> option.</p>
<p><b>--list-stereo-modes</b></p>
<p>Lists all valid numbers &amp; their corresponding symbolic names for the <b>--stereo-mode</b> option.</p>
<p><b>-l</b>, <b>--list-types</b></p>
<p>Lists supported input file types.</p>
<p><b>--priority</b> <i>priority</i></p>
<p>Sets the process priority that <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) runs with. Valid values are 'lowest', 'lower', 'normal', 'higher' and 'highest'. If nothing is given then 'normal' is used. On Unix like systems <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will use the <b><a href="/docs/linux/man/2-nice/">nice</a></b>(2) function. Therefore only the super user can use 'higher' and 'highest'. On Windows all values are useable for every user.</p><p>Selecting 'lowest' also causes <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) to select idle I/O priority in addition to the lowest possible process priority.</p> <p><b>--command-line-charset</b> <i>character-set</i></p>
<p>Sets the character set to convert strings given on the command line from. It defaults to the character set given by system's current locale. This settings applies to arguments of the following options: <b>--title</b>, <b>--track-name</b> and <b>--attachment-description</b>.</p>
<p><b>--output-charset</b> <i>character-set</i></p>
<p>Sets the character set to which strings are converted that are to be output. It defaults to the character set given by system's current locale.</p>
<p><b>-r</b>, <b>--redirect-output</b> <i>file-name</i></p>
<p>Writes all messages to the file <i>file-name</i> instead of to the console. While this can be done easily with output redirection there are cases in which this option is needed: when the terminal reinterprets the output before writing it to a file. The character set set with <b>--output-charset</b> is honored.</p>
<p><b>--no-bom</b></p>
<p>Normally text files that are created &amp; encoded in one of the UTF variants will start with a byte order marker (BOM). Using this option disables writing that byte order marker.</p>
<p><b>--flush-on-close</b></p>
<p>Tells the program to flush all data cached in memory to storage when closing files opened for writing. This can be used to prevent data loss on power outages or to circumvent certain problems in the operating system or drivers. The downside is that multiplexing will take longer as mkvmerge will wait until all data has been written to the storage before exiting. See issues #2469 and #2480 on the MKVToolNix bug tracker for in-depth discussions on the pros and cons.</p>
<p><b>--ui-language</b> <i>code</i></p>
<p>Forces the translations for the language <i>code</i> to be used (e.g. 'de_DE' for the German translations). Entering 'list' as the <i>code</i> will cause the program to output a list of available translations.</p>
<p><b>--abort-on-warnings</b></p>
<p>Tells the program to abort after the first warning is emitted. The program's exit code will be 1.</p>
<p><b>--deterministic</b> <i>seed</i></p>
<p>Enables the creation of byte-identical files if the same version of <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) is used with the same source files, the same set of options and the same seed. Note that the &quot;date&quot; segment information field is not written in this mode.</p><p>The seed can be an arbitrary string and does not have to be a number.</p>
<p>The result of byte-identical files is only guaranteed under the following conditions:</p>

<p>1.The same version of <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) built with the same versions of libEBML and libMatroska is used.</p>

<p>2.The source files used are byte-identical.</p>

<p>3.The same command line options are used in the same order (with the notable exception of <i>--output ...</i>).</p>
<p>Using other versions of <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) or other command-line options may result in the same byte-identical file but is not guaranteed to do so.</p> <p><b>--debug</b> <i>topic</i></p>
<p>Turn on debugging for a specific feature. This option is only useful for developers.</p>
<p><b>--engage</b> <i>feature</i></p>
<p>Turn on experimental features. A list of available features can be requested with <b>mkvmerge --engage list</b>. These features are not meant to be used in normal situations.</p>
<p><b>--gui-mode</b></p>
<p>Turns on GUI mode. In this mode specially-formatted lines may be output that can tell a controlling GUI what's happening. These messages follow the format '#GUI#message'. The message may be followed by key/value pairs as in '#GUI#message#key1=value1#key2=value2...'. Neither the messages nor the keys are ever translated and always output in English.</p>
<p><b>@</b><i>options-file.json</i></p>
<p>Reads additional command line arguments from the file <i>options-file</i>. See the section about option files for further information.</p><p>If you want to use the @ sign as the first character in the argument to an option such as '--title', you have to escape it with a second @ sign. Example:</p>
 <pre>$ mkvmerge -o midnight-s01e01.mkv --title @@midnight midnight-s01e01.mp4</pre> <p><b>--capabilities</b></p>
<p>Lists information about optional features that have been compiled in and exit. The first line output will be the version information. All following lines contain exactly one word whose presence indicates that the feature has been compiled in. These features are:</p>
<p>•'FLAC' -- reading raw FLAC files and handling FLAC tracks in other containers, e.g. Ogg or Matroska.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Show usage information and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Show version information and exit.</p> <h2>USAGE</h2>
<p>For each file the user can select which tracks <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) should take. They are all put into the file specified with <b>-o</b>. A list of known (and supported) source formats can be obtained with the <b>-l</b> option.</p>

<p><br/>
<b>Important</b>
</p><p>The order of command line options is important. Please read the section &quot;Option order&quot; if you're new to the program.</p>
 <h2>OPTION ORDER</h2>
<p>The order in which options are entered is important for some options. Options fall into two categories:</p>

<p>1.Options that affect the whole program and are not tied to any input file. These include but are not limited to <b>--command-line-charset</b>, <b>--output</b> or <b>--title</b>. These can appear anywhere on the command line.</p>

<p>2.Options that affect a single input file or a single track in an input file. These options all apply to the following input file on the command line. All options applying to the same input (or to tracks from the same input file) file can be written in any order as long as they all appear before that input file's name. Examples for options applying to an input file are <b>--no-chapters</b> or <b>--chapter-charset</b>. Examples for options applying to a single track are <b>--default-duration</b> or <b>--language</b>.</p>
<p>The options are processed from left to right. If an option appears multiple times within the same scope then the last occurrence will be used. Therefore the title will be set to &quot;Something else&quot; in the following example:</p>
 <pre>$ mkvmerge -o output.mkv --title 'This and that' input.avi --title 'Something else'</pre> <p>The following example shows that using the <b>--language</b> option twice is OK because they're used in different scopes. Even though they apply to the same track ID they apply to different input files and therefore have different scopes:</p>
 <pre>$ mkvmerge -o output.mkv --language 0:fre français.ogg --language 0:deu deutsch.ogg</pre> <h2>EXAMPLES</h2>
<p>Let's assume you have a file called MyMovie.avi and the audio track in a separate file, e.g. 'MyMovie.wav'. First you want to encode the audio to OggVorbis:</p>
 <pre>$ oggenc -q4 -oMyMovie.ogg MyMovie.wav</pre> <p>After a couple of minutes you can join video and audio:</p>
 <pre>$ mkvmerge -o MyMovie-with-sound.mkv MyMovie.avi MyMovie.ogg</pre> <p>If your AVI already contains an audio track then it will be copied as well (if <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) supports the audio format). To avoid that simply do</p>
 <pre>$ mkvmerge -o MyMovie-with-sound.mkv -A MyMovie.avi MyMovie.ogg</pre> <p>After some minutes of consideration you rip another audio track, e.g. the director's comments or another language to 'MyMovie-add-audio.wav'. Encode it again and join it up with the other file:</p>
 <pre>$ oggenc -q4 -oMyMovie-add-audio.ogg MyMovie-add-audio.wav
$ mkvmerge -o MM-complete.mkv MyMovie-with-sound.mkv MyMovie-add-audio.ogg</pre> <p>The same result can be achieved with</p>
 <pre>$ mkvmerge -o MM-complete.mkv -A MyMovie.avi MyMovie.ogg MyMovie-add-audio.ogg</pre> <p>Now fire up mplayer and enjoy. If you have multiple audio tracks (or even video tracks) then you can tell mplayer which track to play with the '<b>-vid</b>' and '<b>-aid</b>' options. These are 0-based and do not distinguish between video and audio.</p>
<p>If you need an audio track synchronized you can do that easily. First find out which track ID the Vorbis track has with</p>
 <pre>$ mkvmerge --identify outofsync.ogg</pre> <p>Now you can use that ID in the following command line:</p>
 <pre>$ mkvmerge -o goodsync.mkv -A source.avi -y 12345:200 outofsync.ogg</pre> <p>This would add 200ms of silence at the beginning of the audio track with the ID <b>12345</b> taken from 'outofsync.ogg'.</p>
<p>Some movies start synced correctly but slowly drift out of sync. For these kind of movies you can specify a delay factor that is applied to all timestamps -- no data is added or removed. So if you make that factor too big or too small you'll get bad results. An example is that an episode I transcoded was <b>0.2</b> seconds out of sync at the end of the movie which was <b>77340</b> frames long. At <b>29.97fps</b> <b>0.2</b> seconds correspond to approx. <b>6</b> frames. So I did</p>
 <pre>$ mkvmerge -o goodsync.mkv -y 23456:0,77346/77340 outofsync.mkv</pre> <p>The result was fine.</p>
<p>The sync options can also be used for subtitles in the same manner.</p>
<p>For text subtitles you can either use some Windows software (like SubRipper) or the subrip package found in <b><a href="/docs/linux/man/1-transcode/">transcode</a></b>(1)'s sources in the 'contrib/subrip' directory. The general process is:</p>

<p>1.extract a raw subtitle stream from the source:</p> <pre>$ tccat -i /path/to/copied/dvd/ -T 1 -L | tcextract -x ps1 -t vob -a 0x20 | subtitle2pgm -o mymovie</pre> 
<p>2.convert the resulting PGM images to text with gocr:</p> <pre>$ pgm2txt mymovie</pre> 
<p>3.spell-check the resulting text files:</p> <pre>$ ispell -d american *txt</pre> 
<p>4.convert the text files to a SRT file:</p> <pre>$ srttool -s -w -i mymovie.srtx -o mymovie.srt</pre> <p>The resulting file can be used as another input file for <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1):</p>
 <pre>$ mkvmerge -o mymovie.mkv mymovie.avi mymovie.srt</pre> <p>If you want to specify the language for a given track then this is easily done. First find out the ISO 639-2 code for your language. <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) can list all of those codes for you:</p>
 <pre>$ mkvmerge --list-languages</pre> <p>Search the list for the languages you need. Let's assume you have put two audio tracks into a Matroska file and want to set their language codes and that their track IDs are 2 and 3. This can be done with</p>
 <pre>$ mkvmerge -o with-lang-codes.mkv --language 2:ger --language 3:dut without-lang-codes.mkv</pre> <p>As you can see you can use the <b>--language</b> switch multiple times.</p>
<p>Maybe you'd also like to have the player use the Dutch language as the default language. You also have extra subtitles, e.g. in English and French, and want to have the player display the French ones by default. This can be done with</p>
 <pre>$ mkvmerge -o with-lang-codes.mkv --language 2:ger --language 3:dut --default-track-flag 3 without-lang-codes.mkv --language 0:eng english.srt --default-track-flag 0 --language 0:fre french.srt</pre> <p>If you do not see the language or default track flags that you've specified in <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1)'s output then please read the section about default values.</p>
<p>Turn off the compression for an input file.</p>
 <pre>$ mkvmerge -o no-compression.mkv --compression -1:none MyMovie.avi --compression -1:none mymovie.srt</pre> <h2>TRACK IDS</h2> <h3>Regular track IDs</h3>
<p>Some of the options for <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) need a track ID to specify which track they should be applied to. Those track IDs are printed by the readers when demuxing the current input file, or if <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) is called with the <b>--identify</b> option. An example for such output:</p>
 <pre>$ mkvmerge -i v.mkv
File 'v.mkv': container: Matroska
Track ID 0: video (V_MS/VFW/FOURCC, DIV3)
Track ID 1: audio (A_MPEG/L3)</pre> <p>Do not confuse the track IDs that are assigned to the tracks that are placed in the output MKV file with the track IDs of the input files. Only the input file track IDs are used for options needing these values.</p>
<p>Also note that each input file has its own set of track IDs. Therefore the track IDs for file 'file1.ext' as reported by 'mkvmerge --identify' do not change no matter how many other input files are there or in which position 'file1.ext' is used.</p>
<p>Track IDs are assigned like this:</p>

<p>•AVI files: The video track has the ID 0. The audio tracks get IDs in ascending order starting at 1.</p>

<p>•AAC, AC-3, MP3, SRT and WAV files: The one 'track' in that file gets the ID 0.</p>

<p>•Most other files: The track IDs are assigned in order the tracks are found in the file starting at 0.</p>
<p>The options that use the track IDs are the ones whose description contains 'TID'. The following options use track IDs as well: <b>--audio-tracks</b>, <b>--video-tracks</b>, <b>--subtitle-tracks</b>, <b>--button-tracks</b> and <b>--track-tags</b>.</p> <h3>Special track IDs</h3>
<p>There are several IDs that have special meaning and do not occur in the identification output.</p>
<p>The special track ID '<b>-1</b>' is a wild card and applies the given switch to all tracks that are read from an input file.</p>
<p>The special track ID '<b>-2</b>' refers to the chapters in a source file. Currently only the <b>--sync</b> option uses this special ID. As an alternative to <b>--sync -2:...</b> the option <b>--chapter-sync ...</b> can be used.</p> <h2>LANGUAGE HANDLING</h2>
<p>Matroska has support for two different types of language elements: the old, deprecated &quot;Language&quot; element containing ISO 639-2 alpha 3 codes and the new &quot;LanguageIETF&quot; tags containing IETF BCP 47 language tags. All of <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1)'s options that accept a language accept a BCP 47 language tag. <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will derive the value for the deprecated &quot;Language&quot; element from the BCP 47 language tags wherever possible.</p>
<p>When identifying a file in JSON mode, existing &quot;LanguageIETF&quot; track header elements will be output as the language_ietf track property.</p>
<p>When writing a file <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will always write the &quot;LanguageIETF&quot;, &quot;ChapLanguageIETF&quot; and &quot;TagLanguageIETF&quot; elements (the latter two only if chapters or tags are written respectively). In addition to those elements the corresponding old elements will be written; they'll be set to the ISO 639-2 code portion of the BCP 47 language tag. For example, when the track language is set to sr-Cyrl-RS &quot;LanguageIETF&quot; will be set to sr-Cyrl-RS and the old &quot;Language&quot; element will be set to srp.</p>
<p>When reading existing files (Matroska files, XML chapter or tag files etc.) that already contain &quot;...LanguageIETF&quot; elements the existing elements will be kept. Otherwise &quot;...LanguageIETF&quot; elements will be added based on command-line options and other existing deprecated &quot;...Language&quot; elements.</p>
<p>The creation of the new elements can be disabled completely with the command-line option <b>--disable-language-ietf</b> which operates on all three new elements.</p>
<p>You can chose the normalization method applied to extended language sub-tags with the parameter <b>--normalize-language-ietf</b>.</p> <h2>TEXT FILES AND CHARACTER SET CONVERSIONS</h2>
<p><br/>
<b>Note</b>
</p><p>This section applies to all programs in MKVToolNix even if it only mentions <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1).</p>
 <h3>Introduction</h3>
<p>All text in a Matroska file is encoded in UTF-8. This means that <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) has to convert every text file it reads as well as every text given on the command line from one character set into UTF-8. In return this also means that <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1)'s output has to be converted back to that character set from UTF-8, e.g. if a non-English translation is used with <b>--ui-language</b> or for text originating from a Matroska file.</p>
<p><b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) does this conversion automatically based on the presence of a byte order marker (short: BOM) or the system's current locale. How the character set is inferred from the locale depends on the operating system that <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) is run on.</p> <h3>Byte order markers (BOM)</h3>
<p>Text files that start with a BOM are already encoded in one representation of UTF. <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) supports the following five modes: UTF-8, UTF-16 Little and Big Endian, UTF-32 Little and Big Endian. Text files with a BOM are automatically converted to UTF-8. Any of the parameters that would otherwise set the character set for such a file (e.g. <b>--sub-charset</b>) is silently ignored.</p> <h3>Linux and Unix-like systems including macOS</h3>
<p>On Unix-like systems <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) uses the <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3) system call which in turn uses the environment variables <i>LANG</i>, <i>LC_ALL</i> and <i>LC_CYPE</i>. The resulting character set is often one of UTF-8 or the ISO-8859-* family and is used for all text file operations and for encoding strings on the command line and for output to the console.</p> <h3>Windows</h3>
<p>On Windows the default character set used for converting text files is determined by a call to the <b>GetACP()</b> system call.</p>
<p>Reading the command line is done with the <b>GetCommandLineW()</b> function which already returns a Unicode string. Therefore the option <b>--command-line-charset</b> is ignored on Windows.</p>
<p>Output to the console consists of three scenarios:</p>

<p>1.If the output is redirected with the option <b>--redirect-output</b> then the default charset is UTF-8. This can be changed with <b>--output-charset</b>.</p>

<p>2.If the output is redirected with <b>cmd.exe</b> itself, e.g. with mkvinfo file.mkv &gt; info.txt, then the charset is always UTF-8 and cannot be changed.</p>

<p>3.Otherwise (when writing directly to the console) the Windows function <b>WriteConsoleW()</b> is used and the option <b>--output-charset</b> is ignored. The console should be able to output all Unicode characters for which the corresponding language support is installed (e.g. Chinese characters might not be displayed on English Windows versions).</p> <h3>Command line options</h3>
<p>The following options exist that allow specifying the character sets:</p>

<p>•<b>--sub-charset</b> for text subtitle files and for text subtitle tracks stored in container formats for which the character set cannot be determined unambiguously (e.g. Ogg files),</p>

<p>•<b>--chapter-charset</b> for chapter text files and for chapters and file titles stored in container formats for which the character set cannot be determined unambiguously (e.g. Ogg files for chapter information, track and file titles etc; MP4 files for chapter information),</p>

<p>•<b>--command-line-charset</b> for all strings on the command line,</p>

<p>•<b>--output-charset</b> for all strings written to the console or to a file if the output has been redirected with the <b>--redirect-output</b> option. On non-Windows systems the default for the output charset is the system's current charset. On Windows it defaults to UTF-8 both for redirecting with <b>--redirect-output</b> and with <b>cmd.exe</b> itself, e.g. mkvinfo file.mkv &gt; info.txt.</p> <h2>OPTION FILES</h2>
<p>An option file is a file <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) can read additional command line arguments from. This can be used in order to circumvent certain limitations of the shell or the operating system when executing external programs like a limited command line length.</p>
<p>An option file contains JSON-formatted data. Its content must be a valid JSON array consisting solely of JSON strings. The file's encoding must be UTF-8. The file should not start with a byte order marker (BOM), but if one exists, it will be skipped.</p>
<p>The rules for escaping special characters inside JSON are the ones in the official JSON specification, <b>RFC 7159</b>[4].</p>
<p>The option file's name itself must be specified as a command line argument prefixed with a '@' character.</p>
<p>The command line '<b>mkvmerge -o &quot;my file.mkv&quot; -A &quot;a movie.avi&quot; sound.ogg</b>' could be converted into the following JSON option file called e.g. 'options.json':</p>
 <pre>[
  &quot;-o&quot;,
  &quot;c:\\Matroska\\my file.mkv&quot;,
  &quot;--title&quot;,
  &quot;#65&quot;,
  &quot;-A&quot;,
  &quot;a movie.avi&quot;,
  &quot;sound.ogg&quot;
]</pre> <p>The corresponding command would then be '<b>mkvmerge @options.json</b>'.</p> <h2>FILE LINKING</h2>
<p>Matroska supports file linking which simply says that a specific file is the predecessor or successor of the current file. To be precise, it's not really the files that are linked but the Matroska segments. As most files will probably only contain one Matroska segment the following explanations use the term 'file linking' although 'segment linking' would be more appropriate.</p>
<p>Each segment is identified by a unique 128 bit wide segment UID. This UID is automatically generated by <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1). The linking is done primarily via putting the segment UIDs (short: SID) of the previous/next file into the segment header information. <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1) prints these SIDs if it finds them.</p>
<p>If a file is split into several smaller ones and linking is used then the timestamps will not start at 0 again but will continue where the last file has left off. This way the absolute time is kept even if the previous files are not available (e.g. when streaming). If no linking is used then the timestamps should start at 0 for each file. By default <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) does not use file linking. If you want that you can turn it on with the <b>--link</b> option. This option is only useful if splitting is activated as well.</p>
<p>Regardless of whether splitting is active or not the user can tell <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) to link the produced files to specific SIDs. This is achieved with the options <b>--link-to-previous</b> and <b>--link-to-next</b>. These options accept a segment SID in the format that <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1) outputs: 16 hexadecimal numbers between <b>0x00</b> and <b>0xff</b> prefixed with '0x' each, e.g. '0x41 0xda 0x73 0x66 0xd9 0xcf 0xb2 0x1e 0xae 0x78 0xeb 0xb4 0x5e 0xca 0xb3 0x93'. Alternatively a shorter form can be used: 16 hexadecimal numbers between <b>0x00</b> and <b>0xff</b> without the '0x' prefixes and without the spaces, e.g. '41da7366d9cfb21eae78ebb45ecab393'.</p>
<p>If splitting is used then the first file is linked to the SID given with <b>--link-to-previous</b> and the last file is linked to the SID given with <b>--link-to-next</b>. If splitting is not used then the one output file will be linked to both of the two SIDs.</p> <h2>DEFAULT VALUES</h2>
<p>The Matroska specification states that some elements have a default value. Usually an element is not written to the file if its value is equal to its default value in order to save space. The elements that the user might miss in <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1)'s output are the <i>language</i> and the <i>default track flag</i> elements. The default value for the <i>language</i> is English ('eng'), and the default value for the <i>default track flag</i> is <i>true</i>. Therefore if you used <b>--language 0:eng</b> for a track then it will not show up in <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1)'s output.</p> <h2>ATTACHMENTS</h2>
<p>Maybe you also want to keep some photos along with your Matroska file, or you're using SSA subtitles and need a special TrueType font that's really rare. In these cases you can attach those files to the Matroska file. They will not be just appended to the file but embedded in it. A player can then show those files (the 'photos' case) or use them to render the subtitles (the 'TrueType fonts' case).</p>
<p>Here's an example how to attach a photo and a TrueType font to the output file:</p>
 <pre>$ mkvmerge -o output.mkv -A video.avi sound.ogg \
  --attachment-description &quot;Me and the band behind the stage in a small get-together&quot; \
  --attachment-mime-type image/jpeg \
  --attach-file me_and_the_band.jpg \
  --attachment-description &quot;The real rare and unbelievably good looking font&quot; \
  --attachment-mime-type application/octet-stream \
  --attach-file really_cool_font.ttf</pre> <p>If a Matroska containing attachments file is used as an input file then <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will copy the attachments into the new file. The selection which attachments are copied and which are not can be changed with the options <b>--attachments</b> and <b>--no-attachments</b>.</p> <h2>CHAPTERS</h2>
<p>The Matroska chapter system is more powerful than the old known system used by OGM files. The full specifications can be found at <b>the Matroska website</b>[1].</p>
<p><b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) supports two kinds of chapter files as its input. The first format, called 'simple chapter format', is the same format that the OGM tools expect. The second format is a XML based chapter format which supports all of Matroska's chapter functionality.</p>
<p>Apart from dedicated chapter files <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) can also read chapters from other file formats (e.g. MP4, Ogg, Blu-rays or DVDs).</p> <h3>The simple chapter format</h3>
<p>This format consists of pairs of lines that start with 'CHAPTERxx=' and 'CHAPTERxxNAME=' respectively. The first one contains the start timestamp while the second one contains the title. Here's an example:</p>
 <pre>CHAPTER01=00:00:00.000
CHAPTER01NAME=Intro
CHAPTER02=00:02:30.000
CHAPTER02NAME=Baby prepares to rock
CHAPTER03=00:02:42.300
CHAPTER03NAME=Baby rocks the house</pre> <p><b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will transform every pair or lines into one Matroska ChapterAtom. It does not set any ChapterTrackNumber which means that all chapters apply to all tracks in the file.</p>
<p>As this is a text file character set conversion may need to be done. See the section about text files and character sets for an explanation how <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) converts between character sets.</p> <h3>The XML based chapter format</h3>
<p>The XML based chapter format looks like this example:</p>
 <pre>&lt;?xml version=&quot;1.0&quot; encoding=&quot;ISO-8859-1&quot;?&gt;
&lt;!DOCTYPE Chapters SYSTEM &quot;matroskachapters.dtd&quot;&gt;
&lt;Chapters&gt;
  &lt;EditionEntry&gt;
    &lt;ChapterAtom&gt;
      &lt;ChapterTimeStart&gt;00:00:30.000&lt;/ChapterTimeStart&gt;
      &lt;ChapterTimeEnd&gt;00:01:20.000&lt;/ChapterTimeEnd&gt;
      &lt;ChapterDisplay&gt;
        &lt;ChapterString&gt;A short chapter&lt;/ChapterString&gt;
        &lt;ChapterLanguage&gt;eng&lt;/ChapterLanguage&gt;
      &lt;/ChapterDisplay&gt;
      &lt;ChapterAtom&gt;
        &lt;ChapterTimeStart&gt;00:00:46.000&lt;/ChapterTimeStart&gt;
        &lt;ChapterTimeEnd&gt;00:01:10.000&lt;/ChapterTimeEnd&gt;
        &lt;ChapterDisplay&gt;
          &lt;ChapterString&gt;A part of that short chapter&lt;/ChapterString&gt;
          &lt;ChapterLanguage&gt;eng&lt;/ChapterLanguage&gt;
        &lt;/ChapterDisplay&gt;
      &lt;/ChapterAtom&gt;
    &lt;/ChapterAtom&gt;
  &lt;/EditionEntry&gt;
&lt;/Chapters&gt;</pre> <p>With this format three things are possible that are not possible with the simple chapter format:</p>

<p>1.The timestamp for the end of the chapter can be set,</p>

<p>2.chapters can be nested,</p>

<p>3.the language and country can be set.</p>
<p>The mkvtoolnix distribution contains some sample files in the doc subdirectory which can be used as a basis.</p>
<p>The following lists the supported XML tags, their data types and, where appropriate, the valid range for their values:</p>
 <pre>Chapters (master)
  EditionEntry (master)
    EditionUID (unsigned integer, valid range: 1 &lt;= value)
    EditionFlagHidden (unsigned integer, valid range: 0 &lt;= value &lt;= 1)
    EditionFlagDefault (unsigned integer, valid range: 0 &lt;= value &lt;= 1)
    EditionFlagOrdered (unsigned integer, valid range: 0 &lt;= value &lt;= 1)
    ChapterAtom (master)
      ChapterAtom (master)
      ChapterUID (unsigned integer, valid range: 1 &lt;= value)
      ChapterTimeStart (unsigned integer)
      ChapterTimeEnd (unsigned integer)
      ChapterFlagHidden (unsigned integer, valid range: 0 &lt;= value &lt;= 1)
      ChapterFlagEnabled (unsigned integer, valid range: 0 &lt;= value &lt;= 1)
      ChapterSegmentUID (binary, valid range: 1 &lt;= length in bytes)
      ChapterSegmentEditionUID (unsigned integer, valid range: 1 &lt;= value)
      ChapterPhysicalEquiv (unsigned integer)
      ChapterTrack (master)
        ChapterTrackNumber (unsigned integer, valid range: 1 &lt;= value)
      ChapterDisplay (master)
        ChapterString (UTF-8 string)
        ChapterLanguage (UTF-8 string)
        ChapterCountry (UTF-8 string)
      ChapterProcess (master)
        ChapterProcessCodecID (unsigned integer)
        ChapterProcessPrivate (binary)
        ChapterProcessCommand (master)
          ChapterProcessTime (unsigned integer)
          ChapterProcessData (binary)</pre> <h3>Reading chapters from Blu-rays</h3>
<p><b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) can read chapters from unencrypted Blu-rays. For that you can use the path to one of the MPLS play lists with the <i>--chapters</i> parameter.</p>
<p>Example: --chapters /srv/blurays/BigBuckBunny/BDMV/PLAYLIST/00001.mpls</p> <h3>Reading chapters from DVDs</h3>
<p>When MKVToolNix is compiled with the libdvdread library, <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) can read chapters from DVDs. For that you can use the path to one of the folders or files on the DVD with the <i>--chapters</i> parameter. As DVDs can contain more than one title and each title has its own set of chapters, you can append a colon and the desired title number to the end of the file name argument. The title number defaults to 1.</p>
<p>Example: --chapters /srv/dvds/BigBuckBunny/VIDEO_TS:2</p> <h3>General notes</h3>
<p>When splitting files <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will correctly adjust the chapters as well. This means that each file only includes the chapter entries that apply to it, and that the timestamps will be offset to match the new timestamps of each output file.</p>
<p><b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) is able to copy chapters from Matroska source files unless this is explicitly disabled with the <b>--no-chapters</b> option. The chapters from all sources (Matroska files, Ogg files, MP4 files, chapter text files) are usually not merged but end up in separate ChapterEditions. Only if chapters are read from several Matroska or XML files that share the same edition UIDs will chapters be merged into a single ChapterEdition. If such a merge is desired in other situations as well then the user has to extract the chapters from all sources with <b><a href="/docs/linux/man/1-mkvextract/">mkvextract</a></b>(1) first, merge the XML files manually and mux them afterwards.</p> <h2>TAGS</h2> <h3>Introduction</h3>
<p>Matroska's tag system is similar to that of other containers: a set of <i>KEY=VALUE</i> pairs. However, in Matroska these tags can also be nested, and both the <i>KEY</i> and the <i>VALUE</i> are elements of their own. The example file example-tags-2.xml shows how to use this system.</p> <h3>Scope of the tags</h3>
<p>Matroska tags do not automatically apply to the complete file. They can, but they also may apply to different parts of the file: to one or more tracks, to one or more chapters, or even to a combination of both. The <b>Matroska specification</b>[5] gives more details about this fact.</p>
<p>One important fact is that tags are linked to tracks or chapters with the Targets Matroska tag element, and that the UIDs used for this linking are <i>not</i> the track IDs <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) uses everywhere. Instead the numbers used are the UIDs which <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) calculates automatically (if the track is taken from a file format other than Matroska) or which are copied from the source file if the track's source file is a Matroska file. Therefore it is difficult to know which UIDs to use in the tag file before the file is handed over to <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1).</p>
<p><b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) knows two options with which you can add tags to Matroska files: The <b>--global-tags</b> and the <b>--tags</b> options. The difference is that the former option, <b>--global-tags</b>, will make the tags apply to the complete file by removing any of those Targets elements mentioned above. The latter option, <b>--tags</b>, automatically inserts the UID that <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) generates for the tag specified with the <i>TID</i> part of the <b>--tags</b> option.</p> <h3>Example</h3>
<p>Let's say that you want to add tags to a video track read from an AVI. <b>mkvmerge --identify file.avi</b> tells you that the video track's ID (do not mix this ID with the UID!) is 0. So you create your tag file, leave out all Targets elements and call <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1):</p>
 <pre>$ mkvmerge -o file.mkv --tags 0:tags.xml file.avi</pre> <h3>Tag file format</h3>
<p><b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) supports a XML based tag file format. The format is very closely modeled after the <b>Matroska specification</b>[5]. Both the binary and the source distributions of MKVToolNix come with a sample file called example-tags-2.xml which simply lists all known tags and which can be used as a basis for real life tag files.</p>
<p>The basics are:</p>

<p>•The outermost element must be &lt;Tags&gt;.</p>

<p>•One logical tag is contained inside one pair of &lt;Tag&gt; XML tags.</p>

<p>•White spaces directly before and after tag contents are ignored.</p> <h3>Data types</h3>
<p>The new Matroska tagging system only knows two data types, a UTF-8 string and a binary type. The first is used for the tag's name and the &lt;String&gt; element while the binary type is used for the &lt;Binary&gt; element.</p>
<p>As binary data itself would not fit into a XML file <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) supports two other methods of storing binary data. If the contents of a XML tag starts with '@' then the following text is treated as a file name. The corresponding file's content is copied into the Matroska element.</p>
<p>Otherwise the data is expected to be Base64 encoded. This is an encoding that transforms binary data into a limited set of ASCII characters and is used e.g. in email programs. <b><a href="/docs/linux/man/1-mkvextract/">mkvextract</a></b>(1) will output Base64 encoded data for binary elements.</p>
<p>The deprecated tagging system knows some more data types which can be found in the official Matroska tag specs. As <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) does not support this system anymore these types aren't described here.</p> <h3>Known tags for the XML file format</h3>
<p>The following lists the supported XML tags, their data types and, where appropriate, the valid range for their values:</p>
 <pre>Tags (master)
  Tag (master)
    Targets (master)
      TargetTypeValue (unsigned integer)
      TargetType (UTF-8 string)
      TrackUID (unsigned integer)
      EditionUID (unsigned integer)
      ChapterUID (unsigned integer)
      AttachmentUID (unsigned integer)
    Simple (master)
      Simple (master)
      Name (UTF-8 string)
      TagLanguage (UTF-8 string)
      DefaultLanguage (unsigned integer)
      String (UTF-8 string)
      Binary (binary)</pre> <h2>SEGMENT INFORMATION</h2>
<p>With a segment info XML file it is possible to set certain values in the &quot;segment information&quot; header field of a Matroska file. All of these values cannot be set via other command line options.</p>
<p>Other &quot;segment information&quot; header fields can be set via command line options but not via the XML file. This includes e.g. the <b>--title</b> and the <b>--timestamp-scale</b> options.</p>
<p>There are other elements that can be set neither via command line options nor via the XML files. These include the following elements: <i>DateUTC</i> (also known as the &quot;muxing date&quot;), <i>MuxingApp</i>, <i>WritingApp</i> and <i>Duration</i>. They're always set by <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) itself.</p>
<p>The following lists the supported XML tags, their data types and, where appropriate, the valid range for their values:</p>
 <pre>Info (master)
  SegmentUID (binary, valid range: length in bytes == 16)
  SegmentFilename (UTF-8 string)
  PreviousSegmentUID (binary, valid range: length in bytes == 16)
  PreviousSegmentFilename (UTF-8 string)
  NextSegmentUID (binary, valid range: length in bytes == 16)
  NextSegmentFilename (UTF-8 string)
  SegmentFamily (binary, valid range: length in bytes == 16)
  ChapterTranslate (master)
    ChapterTranslateEditionUID (unsigned integer)
    ChapterTranslateCodec (unsigned integer)
    ChapterTranslateID (binary)</pre> <h2>MATROSKA FILE LAYOUT</h2>
<p>The Matroska file layout is quite flexible. <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) will render a file in a predefined way. The resulting file looks like this:</p>
<p>[EBML head] [segment {meta seek #1} [segment information] [track information] {attachments} {chapters} [cluster 1] {cluster 2} ... {cluster n} {cues} {meta seek #2} {tags}]</p>
<p>The elements in curly braces are optional and depend on the contents and options used. A couple of notes:</p>

<p>•meta seek #1 includes only a small number of level 1 elements, and only if they actually exist: attachments, chapters, cues, tags, meta seek #2. Older versions of <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) used to put the clusters into this meta seek element as well. Therefore some imprecise guessing was necessary to reserve enough space. It often failed. Now only the clusters are stored in meta seek #2, and meta seek #1 refers to the meta seek element #2.</p>

<p>•Attachment, chapter and tag elements are only present if they were added.</p>
<p>The shortest possible Matroska file would look like this:</p>
<p>[EBML head] [segment [segment information] [track information] [cluster 1]]</p>
<p>This might be the case for audio-only files.</p> <h2>EXTERNAL TIMESTAMP FILES</h2>
<p><b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) allows the user to chose the timestamps for a specific track himself. This can be used in order to create files with variable frame rate video or include gaps in audio. A frame in this case is the unit that <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) creates separately per Matroska block. For video this is exactly one frame, for audio this is one packet of the specific audio type. E.g. for AC-3 this would be a packet containing <b>1536</b> samples.</p>
<p>Timestamp files that are used when tracks are appended to each other must only be specified for the first part in a chain of tracks. For example if you append two files, v1.avi and v2.avi, and want to use timestamps then your command line must look something like this:</p>
 <pre>$ mkvmerge ... --timestamps 0:my_timestamps.txt v1.avi +v2.avi</pre> <p>There are four formats that are recognized by <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1). The first line always contains the version number. Empty lines, lines containing only whitespace and lines beginning with '#' are ignored.</p> <h3>Timestamp file format v1</h3>
<p>This format starts with the version line. The second line declares the default number of frames per second. All following lines contain three numbers separated by commas: the start frame (<b>0</b> is the first frame), the end frame and the number of frames in this range. The FPS is a floating point number with the dot '.' as the decimal point. The ranges can contain gaps for which the default FPS is used. An example:</p>
 <pre># timestamp format v1
assume 27.930
800,1000,25
1500,1700,30</pre> <h3>Timestamp file format v2</h3>
<p>In this format each line contains a timestamp for the corresponding frame. This timestamp must be given in millisecond precision. It can be a floating point number, but it doesn't have to be. You <i>have to</i> give at least as many timestamp lines as there are frames in the track. The timestamps in this file must be sorted. Example for 25fps:</p>
 <pre># timestamp format v2
0
40
80</pre> <h3>Timestamp file format v3</h3>
<p>In this format each line contains a duration in seconds followed by an optional number of frames per second. Both can be floating point numbers. If the number of frames per second is not present the default one is used. For audio you should let the codec calculate the frame timestamps itself. For that you should be using <b>0.0</b> as the number of frames per second. You can also create gaps in the stream by using the 'gap' keyword followed by the duration of the gap. Example for an audio file:</p>
 <pre># timestamp format v3
assume 0.0
25.325
7.530,38.236
gap, 10.050
2.000,38.236</pre> <h3>Timestamp file format v4</h3>
<p>This format is identical to the v2 format. The only difference is that the timestamps do not have to be sorted. This format should almost never be used.</p> <h2>EXIT CODES</h2>
<p><b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) exits with one of three exit codes:</p>

<p>•<b>0</b> -- This exit code means that muxing has completed successfully.</p>

<p>•<b>1</b> -- In this case <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) has output at least one warning, but muxing did continue. A warning is prefixed with the text 'Warning:'. Depending on the issues involved the resulting file might be ok or not. The user is urged to check both the warning and the resulting file.</p>

<p>•<b>2</b> -- This exit code is used after an error occurred. <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) aborts right after outputting the error message. Error messages range from wrong command line arguments over read/write errors to broken files.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) uses the default variables that determine the system's locale (e.g. <i>LANG</i> and the <i>LC_*</i> family). Additional variables:</p>
<p><i>MKVMERGE_DEBUG</i>, <i>MKVTOOLNIX_DEBUG</i> and its short form <i>MTX_DEBUG</i></p>
<p>The content is treated as if it had been passed via the <b>--debug</b> option.</p>
<p><i>MKVMERGE_ENGAGE</i>, <i>MKVTOOLNIX_ENGAGE</i> and its short form <i>MTX_ENGAGE</i></p>
<p>The content is treated as if it had been passed via the <b>--engage</b> option.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1), <b><a href="/docs/linux/man/1-mkvextract/">mkvextract</a></b>(1), <b><a href="/docs/linux/man/1-mkvpropedit/">mkvpropedit</a></b>(1), <b>mkvtoolnix-gui</b>(1)</p> <h2>WWW</h2>
<p>The latest version can always be found at <b>the MKVToolNix homepage</b>[6].</p> <h2>AUTHOR</h2>
<p><b>Moritz Bunkus</b> &lt;moritz@bunkus.org&gt;</p>
<p>Developer</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>the Matroska website</dd>
</dl>
<p>https://www.matroska.org/</p>
<dl> 
<dt> 2.</dt> 
<dd>the IANA homepage</dd>
</dl>
<p>https://www.iana.org/assignments/media-types/</p>
<dl> 
<dt> 3.</dt> 
<dd>mkvmerge-identification-output-schema-v20.json</dd>
</dl>
<p>https://mkvtoolnix.download/doc/mkvmerge-identification-output-schema-v20.json</p>
<dl> 
<dt> 4.</dt> 
<dd>RFC 7159</dd>
</dl>
<p>https://tools.ietf.org/html/rfc7159</p>
<dl> 
<dt> 5.</dt> 
<dd>Matroska specification</dd>
</dl>
<p>https://www.matroska.org/technical/specs/index.html</p>
<dl> 
<dt> 6.</dt> 
<dd>the MKVToolNix homepage</dd>
</dl>
<p>https://mkvtoolnix.download/</p>
