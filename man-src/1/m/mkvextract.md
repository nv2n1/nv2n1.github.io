---

title: "mkvextract(1)"
name: "mkvextract"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkvextract/"
description: "mkvextract – extract tracks from Matroska files into other files"
---

<p>mkvextract – extract tracks from Matroska files into other files</p> <h2>SYNOPSIS</h2>
<pre><code>mkvextract {source-filename} {mode1} [options] [extraction-spec1] [mode2] [options] [extraction-spec2] [...]</code></pre><h2>DESCRIPTION</h2>
<p>This program extracts specific parts from a Matroska file to other useful formats. The first argument is the name of the source file which must be a Matroska file.</p>
<p>All other arguments either switch to a certain extraction mode, change options for the currently active mode or specify what to extract into which file. Multiple modes can be used in the same invocation of mkvextract allowing the extraction of multiple things in a single pass. Most options can only be used in certain modes with a few options applying to all modes.</p>
<p>Currently supported is the extraction of tracks, tags, attachments, chapters, CUE sheets, timestamps and cues.</p> <h3>Common options</h3>
<p>The following options are available in all modes and only described once in this section.</p>
<p><b>-f</b>, <b>--parse-fully</b></p>
<p>Sets the parse mode to 'full'. The default mode does not parse the whole file but uses the meta seek elements for locating the required elements of a source file. In 99% of all cases this is enough. But for files that do not contain meta seek elements or which are damaged the user might have to use this mode. A full scan of a file can take a couple of minutes while a fast scan only takes seconds.</p>
<p><b>--command-line-charset</b> <i>character-set</i></p>
<p>Sets the character set to convert strings given on the command line from. It defaults to the character set given by system's current locale.</p>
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
<p><b>--debug</b> <i>topic</i></p>
<p>Turn on debugging for a specific feature. This option is only useful for developers.</p>
<p><b>--engage</b> <i>feature</i></p>
<p>Turn on experimental features. A list of available features can be requested with <b>mkvextract --engage list</b>. These features are not meant to be used in normal situations.</p>
<p><b>--gui-mode</b></p>
<p>Turns on GUI mode. In this mode specially-formatted lines may be output that can tell a controlling GUI what's happening. These messages follow the format '#GUI#message'. The message may be followed by key/value pairs as in '#GUI#message#key1=value1#key2=value2...'. Neither the messages nor the keys are ever translated and always output in English.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Be verbose and show all the important Matroska elements as they're read.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show usage information and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Show version information and exit.</p>
<p><b>@</b><i>options-file.json</i></p>
<p>Reads additional command line arguments from the file <i>options-file</i>. For a full explanation on the supported formats for such files see the section called &quot;Option files&quot; in the <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) man page.</p> <h3>Track extraction mode</h3>
<p>Syntax: <b>mkvextract </b><b></b><i>source-filename</i><b> </b><b></b><b>tracks</b><b> </b><b>[</b><i>options</i>]<b> </b><b></b><i>TID1:dest-filename1</i><b> </b><b>[</b><i>TID2:dest-filename2</i> ...]</p>
<p>The following command line options are available for each track in the 'tracks' extraction mode. They have to appear in front of the track specification (see below) they should be applied to.</p>
<p><b>-c</b> <i>character-set</i></p>
<p>Sets the character set to convert the next text subtitle track to. Only valid if the next track ID targets a text subtitle track. It defaults to UTF-8.</p>
<p><b>--blockadd</b> <i>level</i></p>
<p>Keep only the BlockAdditions up to this level. The default is to keep all levels. This option only affects certain kinds of codecs like WAVPACK4.</p>
<p><b>--cuesheet</b></p>
<p>Causes <b><a href="/docs/linux/man/1-mkvextract/">mkvextract</a></b>(1) to extract a CUE sheet from the chapter information and tag data for the following track into a file whose name is the track's output name with '.cue' appended to it.</p>
<p><b>--raw</b></p>
<p>Extracts the raw data into a file without any container data around it. Unlike the <b>--fullraw</b> flag this flag does not cause the contents of the CodecPrivate element to be written to the file. This mode works with all CodecIDs, even the ones that <b><a href="/docs/linux/man/1-mkvextract/">mkvextract</a></b>(1) doesn't support otherwise, but the resulting files might not be usable.</p>
<p><b>--fullraw</b></p>
<p>Extracts the raw data into a file without any container data around it. The contents of the CodecPrivate element will be written to the file first if the track contains such a header element. This mode works with all CodecIDs, even the ones that <b><a href="/docs/linux/man/1-mkvextract/">mkvextract</a></b>(1) doesn't support otherwise, but the resulting files might not be usable.</p>
<p><i>TID:outname</i></p>
<p>Causes extraction of the track with the ID <i>TID</i> into the file <i>outname</i> if such a track exists in the source file. This option can be given multiple times. The track IDs are the same as the ones output by <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1)'s <b>--identify</b> option.</p><p>Each output name should be used only once. The exception are RealAudio and RealVideo tracks. If you use the same name for different tracks then those tracks will be saved in the same file. Example:</p>
 <pre>$ mkvextract input.mkv tracks 0:video.h264 2:output-two-vobsub-tracks.idx 3:output-two-vobsub-tracks.idx</pre> <h3>Attachments extraction mode</h3>
<p>Syntax: <b>mkvextract </b><b></b><i>source-filename</i><b> </b><b></b><b>attachments</b><b> </b><b>[</b><i>options</i>]<b> </b><b></b><i>AID1:outname1</i><b> </b><b>[</b><i>AID2:outname2</i> ...]</p>
<p><i>AID</i>:<i>outname</i></p>
<p>Causes extraction of the attachment with the ID <i>AID</i> into the file <i>outname</i> if such an attachment exists in the source file. If the <i>outname</i> is left empty then the name of the attachment inside the source Matroska file is used instead. This option can be given multiple times. The attachment IDs are the same as the ones output by <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1)'s <b>--identify</b> option.</p> <h3>Chapters extraction mode</h3>
<p>Syntax: <b>mkvextract </b><b></b><i>source-filename</i><b> </b><b></b><b>chapters</b><b> </b><b>[</b><i>options</i>]<b> </b><b></b><i>output-filename.xml</i></p>
<p><b>-s</b>, <b>--simple</b></p>
<p>Exports the chapter information in the simple format used in the OGM tools (CHAPTER01=..., CHAPTER01NAME=...). In this mode some information has to be discarded. Default is to output the chapters in XML format.</p>
<p><b>--simple-language</b> <i>language</i></p>
<p>If the simple format is enabled then <b><a href="/docs/linux/man/1-mkvextract/">mkvextract</a></b>(1) will only output a single entry for each chapter atom encountered even if a chapter atom contains more than one chapter name. By default <b><a href="/docs/linux/man/1-mkvextract/">mkvextract</a></b>(1) will use the first chapter name found for each atom regardless of its language.</p><p>Using this option allows the user to determine which chapter names are output if atoms contain more than one chapter name. The <i>language</i> parameter must be an ISO 639-1 or ISO 639-2 code.</p> <p>The chapters are written to specified output file. By default the XML format understood by <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) is used. If no chapters are found in the file, the output file is not created.</p> <h3>Tags extraction mode</h3>
<p>Syntax: <b>mkvextract </b><b></b><i>source-filename</i><b> </b><b></b><b>tags</b><b> </b><b>[</b><i>options</i>]<b> </b><b></b><i>output-filename.xml</i></p>
<p><b>-T</b>, <b>--no-track-tags</b></p>
<p>Exports only tags that aren't track-specific.</p>
<p>The tags are written to specified output file in the XML format understood by <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1). If no tags are found in the file, the output file is not created.</p> <h3>Cue sheet extraction mode</h3>
<p>Syntax: <b>mkvextract </b><b></b><i>source-filename</i><b> </b><b></b><b>cuesheet</b><b> </b><b>[</b><i>options</i>]<b> </b><b></b><i>output-filename.cue</i></p>
<p>The cue sheet is written to specified output file. If no chapters or tags are found in the file, the output file is not created.</p> <h3>Timestamp extraction mode</h3>
<p>Syntax: <b>mkvextract </b><b></b><i>source-filename</i><b> </b><b></b><b>timestamps_v2</b><b> </b><b>[</b><i>options</i>]<b> </b><b></b><i>TID1:dest-filename1</i><b> </b><b>[</b><i>TID2:dest-filename2</i> ...]</p>
<p><i>TID:outname</i></p>
<p>Causes extraction of the timestamps for the track with the ID <i>TID</i> into the file <i>outname</i> if such a track exists in the source file. This option can be given multiple times. The track IDs are the same as the ones output by <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1)'s <b>--identify</b> option.</p><p>Example:</p>
 <pre>$ mkvextract input.mkv timestamps_v2 1:ts-track1.txt 2:ts-track2.txt</pre> <h3>Cues extraction mode</h3>
<p>Syntax: <b>mkvextract </b><b></b><i>source-filename</i><b> </b><b></b><b>cues</b><b> </b><b>[</b><i>options</i>]<b> </b><b></b><i>TID1:dest-filename1</i><b> </b><b>[</b><i>TID2:dest-filename2</i> ...]</p>
<p><i>TID:dest-filename</i></p>
<p>Causes extraction of the cues for the track with the ID <i>TID</i> into the file <i>outname</i> if such a track exists in the source file. This option can be given multiple times. The track IDs are the same as the ones output by <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1)'s <b>--identify</b> option and not the numbers contained in the CueTrack element.</p>
<p>The format output is a simple text format: one line per CuePoint element with key=value pairs. If an optional element is not present in a CuePoint (e.g. CueDuration) then a dash will be output as the value.</p>
<p>Example:</p>
 <pre>timestamp=00:00:13.305000000 duration=- cluster_position=757741 relative_position=11</pre> <p>The possible keys are:</p>
<p>timestamp</p>
<p>The cue point's timestamp with nanosecond precision. The format is HH:MM:SS.nnnnnnnnn. This element is always set.</p>
<p>duration</p>
<p>The cue point's duration with nanosecond precision. The format is HH:MM:SS.nnnnnnnnn.</p>
<p>cluster_position</p>
<p>The absolute position in bytes inside the Matroska file where the cluster containing the referenced element starts.</p>
<p><br/>
<b>Note</b>
<br/>
Inside the Matroska file the CueClusterPosition is relative to the segment's data start offset. The value output by <b><a href="/docs/linux/man/1-mkvextract/">mkvextract</a></b>(1)'s cue extraction mode, however, contains that offset already and is an absolute offset from the beginning of the file.</p> <p>relative_position</p>
<p>The relative position in bytes inside the cluster where the BlockGroup or SimpleBlock element the cue point refers to starts.</p>
<p><br/>
<b>Note</b>
<br/>
Inside the Matroska file the CueRelativePosition is relative to the cluster's data start offset. The value output by <b><a href="/docs/linux/man/1-mkvextract/">mkvextract</a></b>(1)'s cue extraction mode, however, is relative to the cluster's ID. The absolute position inside the file can be calculated by adding cluster_position and relative_position.</p> <p>Example:</p>
 <pre>$ mkvextract input.mkv cues 1:cues-track1.txt 2:cues-track2.txt</pre> <h2>EXAMPLES</h2>
<p>Extracting both chapters and tags in their respective XML formats at the same time:</p>
 <pre>$ mkvextract movie.mkv chapters movie-chapters.xml tags movie-tags.xml</pre> <p>Extracting a couple of tracks and their respective timestamps at the same time:</p>
 <pre>$ mkvextract &quot;Another Movie.mkv&quot; tracks 0:video.h265 &quot;1:main audio.aac&quot; &quot;2:director's comments.aac&quot; timestamps_v2 &quot;0:timestamps video.txt&quot; &quot;1:timestamps main audio.txt&quot; &quot;2:timestamps director's comments.txt&quot;</pre> <p>Extracting chapters in the Ogg/OGM format and re-encoding a text subtitle track to another character set:</p>
 <pre>$ mkvextract &quot;My Movie.mkv&quot; chapters --simple &quot;My Chapters.txt&quot; tracks -c MS-ANSI &quot;2:My Subtitles.srt&quot;</pre> <h2>TEXT FILES AND CHARACTER SET CONVERSIONS</h2>
<p>For an in-depth discussion about how all tools in the MKVToolNix suite handle character set conversions, input/output encoding, command line encoding and console encoding please see the identically-named section in the <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) man page.</p> <h2>OUTPUT FILE FORMATS</h2>
<p>The decision about the output format is based on the track type, not on the extension used for the output file name. The following track types are supported at the moment:</p>
<p>A_AAC/MPEG2/*, A_AAC/MPEG4/*, A_AAC</p>
<p>All AAC files will be written into an AAC file with ADTS headers before each packet. The ADTS headers will not contain the deprecated emphasis field.</p>
<p>A_AC3, A_EAC3</p>
<p>These will be extracted to raw AC-3 files.</p>
<p>A_ALAC</p>
<p>ALAC tracks are written to CAF files.</p>
<p>A_DTS</p>
<p>These will be extracted to raw DTS files.</p>
<p>A_FLAC</p>
<p>FLAC tracks are written to raw FLAC files.</p>
<p>A_MPEG/L2</p>
<p>MPEG-1 Audio Layer II streams will be extracted to raw MP2 files.</p>
<p>A_MPEG/L3</p>
<p>These will be extracted to raw MP3 files.</p>
<p>A_OPUS</p>
<p>Opus tracks are written to OggOpus files.</p>
<p>A_PCM/INT/LIT, A_PCM/INT/BIG</p>
<p>Raw PCM data will be written to a WAV file. Big-endian integer data will be converted to little-endian data in the process.</p>
<p>A_REAL/*</p>
<p>RealAudio tracks are written to RealMedia files.</p>
<p>A_TRUEHD, A_MLP</p>
<p>These will be extracted to raw TrueHD/MLP files.</p>
<p>A_TTA1</p>
<p>TrueAudio tracks are written to TTA files. Please note that due to Matroska's limited timestamp precision the extracted file's header will be different regarding two fields: <i>data_length</i> (the total number of samples in the file) and the CRC.</p>
<p>A_VORBIS</p>
<p>Vorbis audio will be written into an OggVorbis file.</p>
<p>A_WAVPACK4</p>
<p>WavPack tracks are written to WV files.</p>
<p>S_HDMV/PGS</p>
<p>PGS subtitles will be written as SUP files.</p>
<p>S_HDMV/TEXTST</p>
<p>TextST subtitles will be written as a special file format invented for <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) and <b><a href="/docs/linux/man/1-mkvextract/">mkvextract</a></b>(1).</p>
<p>S_KATE</p>
<p>Kate streams will be written within an Ogg container.</p>
<p>S_TEXT/SSA, S_TEXT/ASS, S_SSA, S_ASS</p>
<p>SSA and ASS text subtitles will be written as SSA/ASS files respectively.</p>
<p>S_TEXT/UTF8, S_TEXT/ASCII</p>
<p>Simple text subtitles will be written as SRT files.</p>
<p>S_VOBSUB</p>
<p>VobSub subtitles will be written as SUB files along with the respective index files, as IDX files.</p>
<p>S_TEXT/USF</p>
<p>USF text subtitles will be written as USF files.</p>
<p>S_TEXT/WEBVTT</p>
<p>WebVTT text subtitles will be written as WebVTT files.</p>
<p>V_MPEG1, V_MPEG2</p>
<p>MPEG-1 and MPEG-2 video tracks will be written as MPEG elementary streams.</p>
<p>V_MPEG4/ISO/AVC</p>
<p>H.264 / AVC video tracks are written to H.264 elementary streams which can be processed further with e.g. MP4Box from the GPAC package.</p>
<p>V_MPEG4/ISO/HEVC</p>
<p>H.265 / HEVC video tracks are written to H.265 elementary streams which can be processed further with e.g. MP4Box from the GPAC package.</p>
<p>V_MS/VFW/FOURCC</p>
<p>Fixed FPS video tracks with this CodecID are written to AVI files.</p>
<p>V_REAL/*</p>
<p>RealVideo tracks are written to RealMedia files.</p>
<p>V_THEORA</p>
<p>Theora streams will be written within an Ogg container</p>
<p>V_VP8, V_VP9</p>
<p>VP8 / VP9 tracks are written to IVF files.</p>
<p>Tags</p>
<p>Tags are converted to a XML format. This format is the same that <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) supports for reading tags.</p>
<p>Attachments</p>
<p>Attachments are written to the output file as they are. No conversion whatsoever is done.</p>
<p>Chapters</p>
<p>Chapters are converted to a XML format. This format is the same that <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1) supports for reading chapters. Alternatively a stripped-down version can be output in the simple OGM style format.</p>
<p>Timestamps</p>
<p>Timestamps are first sorted and then output as a timestamp v2 format compliant file ready to be fed to <b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1). The extraction to other formats (v1, v3 and v4) is not supported.</p> <h2>EXIT CODES</h2>
<p><b><a href="/docs/linux/man/1-mkvextract/">mkvextract</a></b>(1) exits with one of three exit codes:</p>

<p>•<b>0</b> -- This exit code means that extraction has completed successfully.</p>

<p>•<b>1</b> -- In this case <b><a href="/docs/linux/man/1-mkvextract/">mkvextract</a></b>(1) has output at least one warning, but extraction did continue. A warning is prefixed with the text 'Warning:'. Depending on the issues involved the resulting files might be ok or not. The user is urged to check both the warning and the resulting files.</p>

<p>•<b>2</b> -- This exit code is used after an error occurred. <b><a href="/docs/linux/man/1-mkvextract/">mkvextract</a></b>(1) aborts right after outputting the error message. Error messages range from wrong command line arguments over read/write errors to broken files.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b><a href="/docs/linux/man/1-mkvextract/">mkvextract</a></b>(1) uses the default variables that determine the system's locale (e.g. <i>LANG</i> and the <i>LC_*</i> family). Additional variables:</p>
<p><i>MKVEXTRACT_DEBUG</i>, <i>MKVTOOLNIX_DEBUG</i> and its short form <i>MTX_DEBUG</i></p>
<p>The content is treated as if it had been passed via the <b>--debug</b> option.</p>
<p><i>MKVEXTRACT_ENGAGE</i>, <i>MKVTOOLNIX_ENGAGE</i> and its short form <i>MTX_ENGAGE</i></p>
<p>The content is treated as if it had been passed via the <b>--engage</b> option.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mkvmerge/">mkvmerge</a></b>(1), <b><a href="/docs/linux/man/1-mkvinfo/">mkvinfo</a></b>(1), <b><a href="/docs/linux/man/1-mkvpropedit/">mkvpropedit</a></b>(1), <b>mkvtoolnix-gui</b>(1)</p> <h2>WWW</h2>
<p>The latest version can always be found at <b>the MKVToolNix homepage</b>[1].</p> <h2>AUTHOR</h2>
<p><b>Moritz Bunkus</b> &lt;moritz@bunkus.org&gt;</p>
<p>Developer</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>the MKVToolNix homepage</dd>
</dl>
<p>https://mkvtoolnix.download/</p>
