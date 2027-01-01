---

title: "abcde(1)"
name: "abcde"
section: "1"
letter: "a"
url: "/docs/linux/man/1-abcde/"
description: "abcde – Grab an entire CD and compress it to Ogg/Vorbis, MP3, FLAC, Ogg/Speex, AAC, WavPack, Monkey's Audio (ape), MPP/MP+(Musepack), True Audio (tta), MP2 format and/or AIFF (Audio Interchange File Format)."
---

<p>abcde – Grab an entire CD and compress it to Ogg/Vorbis, MP3, FLAC, Ogg/Speex, AAC, WavPack, Monkey's Audio (ape), MPP/MP+(Musepack), True Audio (tta), MP2 format and/or AIFF (Audio Interchange File Format).</p> <h2>SYNOPSIS</h2>
<pre><code>abcde [options] [tracks]</code></pre><h2>DESCRIPTION</h2>
<p>Ordinarily, the process of grabbing the data off a CD and encoding it, then tagging or commenting it, is very involved. <b>abcde</b> is designed to automate this. It will take an entire CD and convert it into a compressed audio format - Ogg/Vorbis, MPEG Audio Layer III (MP3), Free Lossless Audio Codec (FLAC), Ogg/Speex, MPP/MP+(Musepack), M4A (AAC) wv (WavPack), Monkey's Audio (ape), Opus, True Audio (tta), MPEG Audio Layer II (MP2) or AIFF (Audio Interchange File Format) format(s). With one command, it will:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Do a CDDB or Musicbrainz query over the Internet to look up your CD or use a locally stored CDDB entry, or read CD-TEXT from your CD if it's available</dd> 
<dt><b>*</b></dt> 
<dd>Download the album art appropriate for your music tracks with many user configurable options for download and post download alterations including automated embedding of the album art for some containers</dd> 
<dt><b>*</b></dt> 
<dd>Grab an audio track (or all the audio CD tracks) from your CD</dd> 
<dt><b>*</b></dt> 
<dd>Normalize the volume of the individual file (or the album as a single unit)</dd> 
<dt><b>*</b></dt> 
<dd>Compress to Ogg/Vorbis, MP3, FLAC, Ogg/Speex, MPP/MP+(Musepack), M4A, wv (WavPack), Monkey's Audio (ape), Opus format(s), True Audio (tta), MP2 or AIFF (Audio Interchange File Format) all in one CD read</dd> 
<dt><b>*</b></dt> 
<dd>Comment or ID3/ID3v2 tag</dd> 
<dt><b>*</b></dt> 
<dd>Give an intelligible filename</dd> 
<dt><b>*</b></dt> 
<dd>Calculate replaygain values for the individual file (or the album as a single unit)</dd> 
<dt><b>*</b></dt> 
<dd>Delete the intermediate WAV file (or save it for later use)</dd> 
<dt><b>*</b></dt> 
<dd>Repeat until finished</dd>
</dl>
<p>Alternatively, <b>abcde</b> can also grab a CD and turn it into a single FLAC file with an embedded cuesheet which can be user later on as a source for other formats, and will be treated as if it was the original CD. In a way, <b>abcde</b> can take a compressed backup of your CD collection.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-1</b></dt> 
<dd>Encode the whole CD in a single file. The resulting file uses the CD title for tagging. If the resulting format is a flac file with an embedded cuesheet, the file can be used as a source for creating other formats. Use &quot;-1 -o flac -a default,cue&quot; for obtaining such a file.</dd> 
<dt><b>-a [actions]</b></dt> 
<dd>Comma-delimited list of actions to perform. Can be one or more of: cddb, cue, read, getalbumart, embedalbumart, normalize, encode, tag, move, replaygain, playlist, clean. Normalize and encode imply read. Tag implies cddb, read, encode. Move implies cddb, read, encode, tag. Replaygain implies cddb, read, encode, tag and move. Playlist implies cddb. embedalbumart implies getalbumart. The default is to do all actions except cue, normalize, replaygain, getalbumart, embedalbumart and playlist.</dd> 
<dt><b>-b</b></dt> 
<dd>Enable batch mode normalization. See the BATCHNORM configuration variable.</dd> 
<dt><b>-B</b></dt> 
<dd>Enable automatic embedding of album art with certain containers. As of abcde 2.8.2 supported containers are mp3 (using eyeD3), flac (using metaflac), m4a (using AtomicParsley), WavPack aka wv (using wvtag) and experimental support for ogg (using vorbiscomment). This command line option also calls the getalbumart function. Further details of album art embedding using the embedalbumart function can be found in the abcde FAQ document packaged with abcde.</dd> 
<dt><b>-c [filename]</b></dt> 
<dd>Specifies an additional configuration file to parse. Configuration options in this file override those in <i>/etc/abcde.conf</i> or <i>$HOME/.abcde.conf</i>.</dd> 
<dt><b>-C [discid]</b></dt> 
<dd>Allows you to resume a session for <i>discid</i> when you no longer have the CD available (<b>abcde</b> will automatically resume if you still have the CD in the drive). You must have already finished at least the &quot;read&quot; action during the previous session.</dd> 
<dt><b>-d [devicename | filename]</b></dt> 
<dd>CD-ROM block device that contains audio tracks to be read. Alternatively, a single-track flac file with embedded cuesheet.</dd> 
<dt><b>-D</b></dt> 
<dd>Capture debugging information (you'll want to redirect this - try 'abcde -D 2&gt;logfile')</dd> 
<dt><b>-e</b></dt> 
<dd>Erase information about encoded tracks from the internal status file, to enable other encodings if the wav files have been kept.</dd> 
<dt><b>-f</b></dt> 
<dd>Force the removal of the temporary ABCDETEMPDIR directory, even when we have not finished. For example, one can read and encode several formats, including ´.ogg´, and later on execute a ´move´ action with only one of the given formats. On a normal situation it would erase the rest of those encoded formats. In this case, <b>abcde</b> will refuse to execute such command, except if -f is used.</dd> 
<dt><b>-g</b></dt> 
<dd>Enable lame's --nogap option. See the NOGAP variable. WARNING: lame's --nogap disables the Xing mp3 tag. This tag is required for mp3 players to correctly display track lengths when playing variable-bit-rate mp3 files.</dd> 
<dt><b>-G</b></dt> 
<dd>Download album art using the getalbumart function. This is best done with CDDBMETHOD including musicbrainz and requires the installation of glyrc. ImageMagick is an optional but highly recommended package. Further details of getalbumart can be found in the abcde FAQ document packaged with abcde.</dd> 
<dt><b>-h</b></dt> 
<dd>Get help information.</dd> 
<dt><b>-j [number]</b></dt> 
<dd>Start [number] encoder processes at once. Useful for SMP systems. Overrides the MAXPROCS configuration variable. Set it to &quot;0&quot; when using <b>distmp3</b> to avoid local encoding processes.</dd> 
<dt><b>-k</b></dt> 
<dd>Keep the wav files after encoding.</dd> 
<dt><b>-l</b></dt> 
<dd>Use the low-diskspace algorithm. See the LOWDISK configuration variable.</dd> 
<dt><b>-L</b></dt> 
<dd>Use a local CDDB repository. See CDDBLOCALDIR variable.</dd> 
<dt><b>-m</b></dt> 
<dd>Create DOS-style playlists, modifying the resulting one by adding CRLF line endings. Some hardware players insist on having those to work.</dd> 
<dt><b>-n</b></dt> 
<dd>Do not query CDDB database. Create and use a template. Edit the template to provide song names, artist(s), ...</dd> 
<dt><b>-N</b></dt> 
<dd>Non interactive mode. Do not ask anything from the user. Just go ahead.</dd> 
<dt><b>-o [filetype][:filetypeoptions]</b></dt> 
<dd>Select output type. Can be &quot;vorbis&quot; (or &quot;ogg&quot;), &quot;mp3&quot;, &quot;flac&quot;, &quot;spx&quot;, &quot;mpc&quot;, &quot;m4a&quot;, &quot;wav&quot;, &quot;wv&quot;, &quot;ape&quot;, &quot;opus&quot;, &quot;mka&quot; or &quot;aiff&quot;. Specify a comma-delimited list of output types to obtain all specified types. See the OUTPUTTYPE configuration variable. One can pass options to the encoder for a specific filetype on the command line separating them with a colon. The options must be escaped with double-quotes.</dd> 
<dt><b>-p</b></dt> 
<dd>Pads track numbers with 0´s.</dd> 
<dt><b>-P</b></dt> 
<dd>Use Unix PIPES to read and encode in one step (USEPIPES). This disables multiple encodings, since the WAV audio file is never stored in the disc. For more detail on this option see the FAQ document in the source tarball.</dd> 
<dt><b>-r [hosts...]</b></dt> 
<dd>Remote encode on this comma-delimited list of machines using <b>distmp3</b>. See the REMOTEHOSTS configuration variable.</dd> 
<dt><b>-s [fields...]</b></dt> 
<dd>List, separated by commas, the fields to be shown in the CDDB parsed entries. Right now it only uses &quot;year&quot; and &quot;genre&quot;.</dd> 
<dt><b>-S [speed]</b></dt> 
<dd>Set the speed of the CD drive. Needs CDSPEED and CDSPEEDOPTS set properly and both the program and device must support the capability.</dd> 
<dt><b>-t [number]</b></dt> 
<dd>Start the numbering of the tracks at a given number. It only affects the filenames and the playlist. Internal (tag) numbering remains the same.</dd> 
<dt><b>-T [number]</b></dt> 
<dd>Same as -t but changes also the internal (tag) numbering. Keep in mind that the default TRACK tag for MP3 is $T/$TRACKS so it is changed to simply $T.</dd> 
<dt><b>-U</b></dt> 
<dd>Set CDDBPROTO to version 5, so that we retrieve ISO-8859-15 encoded CDDB information, and we tag and add comments with Latin1 encoding.</dd> 
<dt><b>-v</b></dt> 
<dd>Show the version and exit</dd> 
<dt><b>-V</b></dt> 
<dd>Be more verbose. On slow networks the CDDB requests might give the sensation nothing is happening. Add this more than once to make things even more verbose.</dd> 
<dt><b>-x</b></dt> 
<dd>Eject the CD when all tracks have been read. See the EJECTCD configuration variable.</dd> 
<dt><b>-X [cue2discid]</b></dt> 
<dd>Use an alternative &quot;cue2discid&quot; implementation. The name of the binary must be exactly that. <b>abcde</b> comes with an implementation in python under the examples directory. The special keyword &quot;builtin&quot; forces the usage of the internal (default) implementation in shell script.</dd> 
<dt><b>-w [comment]</b></dt> 
<dd>Add a comment to the tracks ripped from the CD. If you wish to use parentheses, these will need to be escaped. i.e. you have to write &quot;\(&quot; instead of &quot;(&quot;.</dd> 
<dt><b>-W [number]</b></dt> 
<dd>Concatenate CD´s. It uses the number provided to define a comment &quot;CD #&quot; and to modify the numbering of the tracks, starting with &quot;#01&quot;. For Ogg/Vorbis and FLAC files, it also defines a DISCNUMBER tag.</dd> 
<dt><b>-z</b></dt> 
<dd>DEBUG mode: it will rip, using <b>cdparanoia</b>, the very first second of each track and proceed with the actions requested very quickly, also providing some &quot;hidden&quot; information about what happens on the background. CAUTION: IT WILL ERASE ANY EXISTING RIPS WITHOUT WARNING!</dd> 
<dt><b>[tracks]</b></dt> 
<dd>A list of tracks you want <b>abcde</b> to process. If this isn't specified, <b>abcde</b> will process the entire CD. Accepts ranges of track numbers - &quot;abcde 1-5 7 9&quot; will process tracks 1, 2, 3, 4, 5, 7, and 9.</dd>
</dl> <h2>OUTPUT</h2>
<p>Each track is, by default, placed in a separate file named after the track in a subdirectory named after the artist under the current directory. This can be modified using the OUTPUTFORMAT and VAOUTPUTFORMAT variables in your <i>abcde.conf</i>. Each file is given an extension identifying its compression format, 'vorbis' for '.ogg', '.mp3', '.flac', '.spx', '.mpc', '.wav', '.wv', '.ape', '.opus', '.mka' or 'aiff'.</p> <h2>CONFIGURATION</h2>
<p><b>abcde</b> sources two configuration files on startup - <i>/etc/abcde.conf</i> and <i>$HOME/.abcde.conf</i>, in that order.</p>
<p>The configuration options stated in those files can be overridden by providing the appropriate flags at runtime.</p>
<p>The configuration variables have to be set as follows:</p>
<dl> 
<dt><b>VARIABLE=value</b></dt> 
<dd>Except when &quot;value&quot; needs to be quoted or otherwise interpreted. If other variables within &quot;value&quot; are to be expanded upon reading the configuration file, then double quotes should be used. If they are only supposed to be expanded upon use (for example OUTPUTFORMAT) then single quotes must be used.</dd> 
<dt>All shell escaping/quoting rules apply.</dt> 
 
<dt>Here is a list of options <b>abcde</b> recognizes:</dt> 
 
<dt><b>CDDBMETHOD</b></dt> 
<dd>Specifies the methods we want to use to retrieve the track information. Three values are recognized: &quot;cddb&quot;, &quot;musicbrainz&quot; and &quot;cdtext&quot;. List all the methods desired in a comma delimited list and <b>abcde</b> will attempt them all, returning a list of all search results. The &quot;cddb&quot; value needs the CDDBURL and HELLOINFO variables described below. The &quot;musicbrainz&quot; value uses the Perl helper script <b>abcde-musicbrainz-tool</b> to establish a conversation with the Musicbrainz server for information retrieval. &quot;cdtext&quot; needs &quot;icedax&quot; or &quot;cdda2wav&quot; to be installed.</dd> 
<dt><b>CDDBURL</b></dt> 
<dd>Specifies a server to use for CDDB lookups.</dd> 
<dt><b>CDDBPROTO</b></dt> 
<dd>Specifies the protocol version used for the CDDB retrieval of results. Version 6 retrieves CDDB entries in UTF-8 format.</dd> 
<dt><b>HELLOINFO</b></dt> 
<dd>Specifies the Hello information to send to the CDDB server. The CDDB protocol requires you to send a valid username and hostname each time you connect. The format of this is username@hostname.</dd> 
<dt><b>CDDBLOCALDIR</b></dt> 
<dd>Specifies a directory where we store a local CDDB repository. The entries must be standard CDDB entries, with the filename being the DISCID value. Other CD playing and ripping programs (like Grip) store the entries under <i>~/.cddb</i> and we can make use of those entries.</dd> 
<dt><b>CDDBLOCALRECURSIVE</b></dt> 
<dd>Specifies if the CDDBLOCALDIR has to be searched recursively trying to find a match for the CDDB entry. If a match is found and selected, and CDDBCOPYLOCAL is selected, it will be copied to the root of the CDDBLOCALDIR if CDDBLOCALPOLICY is &quot;modified&quot; or &quot;new&quot;. The default &quot;y&quot; is needed for the local CDDB search to work.</dd> 
<dt><b>CDDBLOCALPOLICY</b></dt> 
<dd>Defines when a CDDB entry should be stored in the defined CDDBLOCALDIR. The possible policies are: &quot;net&quot; for a CDDB entry which has been received from the net (overwriting any possible local CDDB entry); &quot;new&quot; for a CDDB entry which was received from the net, but will request confirmation to overwrite a local CDDB entry found in the root of the CDDBLOCALDIR directory; &quot;modified&quot; for a CDDB entry found in the local repository but which has been modified by the user; and &quot;always&quot; which forces the CDDB entry to be stored back in the root of the CDDBLOCALDIR no matter where it was found, and no matter it was not edited. This last option will always overwrite the one found in the root of the local repository (if any). STILL NOT WORKING!!</dd> 
<dt><b>CDDBCOPYLOCAL</b></dt> 
<dd>Store local copies of the CDDB entries under the $CDDBLOCALDIR directory.</dd> 
<dt><b>CDDBUSELOCAL</b></dt> 
<dd>Actually use the stored copies of the CDDB entries. Can be overridden using the &quot;-L&quot; flag (if is CDDBUSELOCAL in &quot;n&quot;). If an entry is found, we always give the choice of retrieving a CDDB entry from the internet.</dd> 
<dt><b>SHOWCDDBFIELDS</b></dt> 
<dd>Coma-separated list of fields we want to parse during the CDDB parsing. Defaults to &quot;year,genre&quot;.</dd> 
<dt><b>OGGENCODERSYNTAX</b></dt> 
<dd>Specifies the style of encoder to use for the Ogg/Vorbis encoder. Valid options are ´oggenc´ (default for Ogg/Vorbis) and ´vorbize´. This affects the default location of the binary, the variable to pick encoder command-line options from, and where the options are given.</dd> 
<dt><b>MP3ENCODERSYNTAX</b></dt> 
<dd>Specifies the style of encoder to use for the MP3 encoder. Valid options are ´lame´ (default for MP3), ´gogo´, ´bladeenc´, ´l3enc´ and ´mp3enc´. Affects the same way as explained above for Ogg/Vorbis.</dd> 
<dt><b>FLACENCODERSYNTAX</b></dt> 
<dd>Specifies the style of encoder to use for the FLAC encoder. At this point only ´flac´ is available for FLAC encoding.</dd> 
<dt><b>MP2ENCODERSYNTAX</b></dt> 
<dd>Specifies the style of encoder to use for the MPEG-1 Audio Layer II (MP2) encoder. At this point both ´twolame´ and ´ffmpeg´ are available for MP2 encoding.</dd> 
<dt><b>SPEEXENCODERSYNTAX</b></dt> 
<dd>Specifies the style of encoder to use for Speex encoder. At this point only ´speexenc´ is available for Ogg/Speex encoding.</dd> 
<dt><b>MPCENCODERSYNTAX</b></dt> 
<dd>Specifies the style of encoder to use for MPP/MP+ (Musepack) encoder. At this point we only have ´mpcenc´ available, from musepack.net.</dd> 
<dt><b>AACENCODERSYNTAX</b></dt> 
<dd>Specifies the style of encoder to use for M4A (AAC) encoder. We support ´fdkaac´ as ´default´ as well as FFmpeg or avconv, neroAacEnc, qaac and fhgaacenc. If qaac, refalac or FFmpeg / avconv are used it is also possible to generate Apple Lossless Audio Codec (alac) files. Note that qaac, refalac and fhgaacenc are Windows applications which require Wine to be installed.</dd> 
<dt><b>TTAENCODERSYNTAX</b></dt> 
<dd>Specifies the style of encoder to use for True Audio (tts) encoding. We support ´tta´ as default but the older ´ttaenc´ can be used as well.</dd> 
<dt><b>WVENCODERSYNTAX</b></dt> 
<dd>Specifies the style of encoder to use for WavPack. We support ´wavpack´ as ´default´ but ´ffmpeg' is the other option (Note that this is for FFmpeg only as avconv does not have a native WavPack encoder).</dd> 
<dt><b>APENCODERSYNTAX</b></dt> 
<dd>Specifies the style of encoder to use for Monkey's Audio (ape). We support ´mac´, Monkey's Audio Console, as ´default´.</dd> 
<dt><b>OPUSENCODERSYNTAX</b></dt> 
<dd>Specifies the style of encoder to use for the Opus encoder. At this point only ´opusenc´ is available for Opus encoding.</dd> 
<dt><b>MKAENCODERSYNTAX</b></dt> 
<dd>Specifies the style of encoder to use for the Matroska or mka container. At this point only ´ffmpeg´ is available to utilise the mka container. Safe audio codecs for mka include Vorbis, MP2, MP3, LC-AAC, HE-AAC, WMAv1, WMAv2, AC3, eAC3 and Opus. See the FAQ document for more information.</dd> 
<dt><b>AIFFENCODERSYNTAX</b></dt> 
<dd>Specifies the style of encoder to use for Audio Interchange File Format (AIFF). At this point only ´ffmpeg´ is available to utilise the AIFF container.</dd> 
<dt><b>NORMALIZERSYNTAX</b></dt> 
<dd>Specifies the style of normalizer to use. Valid options are ´default´ and ´normalize' (and both run ´normalize-audio´), since we only support it, ATM.</dd> 
<dt><b>CDROMREADERSYNTAX</b></dt> 
<dd>Specifies the style of cdrom reader to use. Valid options are ´cdparanoia´, ´libcdio' ´debug´ and ´flac´. It is used for querying the CDROM and obtain a list of valid tracks and DATA tracks. The special ´flac´ case is u sed to &quot;rip&quot; CD tracks from a single-track flac file.</dd> 
<dt><b>CUEREADERSYNTAX</b></dt> 
<dd>Specifies the syntax of the program we use to read the CD CUE sheet. Right now we only support ´mkcue´, but in the future other readers might be used.</dd> 
<dt><b>KEEPWAVS</b></dt> 
<dd>It defaults to no, so if you want to keep those wavs ripped from your CD, set it to &quot;y&quot;. You can use the &quot;-k&quot; switch in the command line. The default behaviour with KEEPWAVS set is to keep the temporary directory and the wav files even you have requested the &quot;clean&quot; action.</dd> 
<dt><b>PADTRACKS</b></dt> 
<dd>If set to &quot;y&quot;, it adds 0's to the file numbers to complete a two-number holder. Useful when encoding tracks 1-9.</dd> 
<dt><b>INTERACTIVE</b></dt> 
<dd>Set to &quot;n&quot; if you want to perform automatic rips, without user intervention.</dd> 
<dt><b>NICE VALUES</b></dt> 
<dd>Define the values for priorities (nice values) for the different CPU-hungry processes: encoding (ENCNICE), CDROM read (READNICE) and distributed encoder with <b>distmp3</b> (DISTMP3NICE).</dd> 
<dt><b>PATHNAMES</b></dt> 
<dd>The following configuration file options specify the pathnames of their respective utilities: LAME, GOGO, BLADEENC, L3ENC, XINGMP3ENC, MP3ENC, VORBIZE, OGGENC, FLAC, SPEEXENC, MPCENC, WAVEPACK, APENC, OPUSENC, ID3, EYED3, METAFLAC, CDPARANOIA, CD_PARANOIA, CDDA2WAV, PIRD, CDDAFS, CDDISCID, CDDBTOOL, EJECT, MD5SUM, DISTMP3, VORBISCOMMENT, NORMALIZE, CDSPEED, MP3GAIN, VORBISGAIN, MPCGAIN, MKCUE, MKTOC, CUE2DISCID (see option &quot;-X&quot;), DIFF, HTTPGET, GLYRC, IDENTIFY, DISPLAYCMD, CONVERT, QAAC, WINE, FHGAACENC, ATOMICPARSLEY, FFMPEG, TWOLAME, MID3V2, TTA and TTAENC.</dd> 
<dt><b>COMMAND-LINE OPTIONS</b></dt> 
<dd>If you wish to specify command-line options to any of the programs <b>abcde</b> uses, set the following configuration file options: LAMEOPTS, GOGOOPTS, AIFFENCOPTS, BLADEENCOPTS, L3ENCOPTS, XINGMP3ENCOPTS, MP3ENCOPTS, VORBIZEOPTS, WAVEPACKENCOPTS, APENCOPTS, OGGENCOPTS, FLACOPTS, SPEEXENCOPTS, MPCENCOPTS, FAACENCOPTS, NEROAACENCOPTS, FDKAACENCOPTS, OPUSENCOPTS, ID3OPTS, EYED3OPTS, MP3GAINOPTS, CDPARANOIAOPTS, CDDA2WAVOPTS, PIRDOPTS, CDDAFSOPTS, CDDBTOOLOPTS, EJECTOPTS, DISTMP3OPTS, NORMALIZEOPTS, CDSPEEDOPTS, MKCUEOPTS, VORBISCOMMMENTOPTS, METAFLACOPTS, DIFFOPTS, FLACGAINOPTS, VORBISGAINOPTS, HTTPGETOPTS, GLYRCOPTS, IDENTIFYOPTS, CONVERTOPTS, DISPLAYCMDOPTS, QAACENCOPTS, FHGAACENCOPTS, ATOMICPARSLEYOPTS, FFMPEGENCOPTS, DAGRABOPTS, TWOLAMENCOPTS and TTAENCOPTS.</dd> 
<dt><b>CDSPEEDVALUE</b></dt> 
<dd>Set the value of the CDROM speed. The default is to read the disc as fast as the reading program and the system permits. The steps are defined as 150kB/s (1x).</dd> 
<dt><b>ACTIONS</b></dt> 
<dd>The default actions to be performed when reading a disc.</dd> 
<dt><b>CDROM</b></dt> 
<dd>If set, it points to the CD-Rom device which has to be used for audio extraction. Abcde tries to guess the right device, but it may fail. The special ´flac´ option is defined to extract tracks from a single-track flac file.</dd> 
<dt><b>CDPARANOIACDROMBUS</b></dt> 
<dd>Defined as &quot;d&quot; when using <b>cdparanoia</b> with an IDE bus and as &quot;g&quot; when using <b>cdparanoia</b> with the ide-scsi emulation layer.</dd> 
<dt><b>OUTPUTDIR</b></dt> 
<dd>Specifies the directory to place completed tracks/playlists in.</dd> 
<dt><b>WAVOUTPUTDIR</b></dt> 
<dd>Specifies the temporary directory to store .wav files in. Abcde may use up to 700MB of temporary space for each session (although it is rare to use over 100MB for a machine that can encode music as fast as it can read it).</dd> 
<dt><b>OUTPUTTYPE</b></dt> 
<dd>Specifies the encoding format to output, as well as the default extension and encoder. Defaults to &quot;vorbis&quot;. Valid settings are &quot;vorbis&quot; (or &quot;ogg&quot;) (Ogg/Vorbis), &quot;mp3&quot; (MPEG-1 Audio Layer III), &quot;flac&quot; (Free Lossless Audio Codec), &quot;mp2&quot; (MPEG-1 Audio Layer III), &quot;spx&quot; (Ogg/Speex), &quot;mpc&quot; (MPP/MP+ (Musepack), &quot;m4a&quot; (AAC or ALAC),&quot;wv&quot; (WavPack&quot;), &quot;wav&quot; (Microsoft Waveform), &quot;opus&quot; (Opus Interactive Audio Codec), &quot;tta&quot; (True Audio), &quot;mka&quot; (Matroska) or &quot;aiff&quot; (Audio Interchange File Format). Values like &quot;vorbis,mp3&quot; encode the tracks in both Ogg/Vorbis and MP3 formats. For example: <br/> OUTPUTTYPE=vorbis,flac <br/> For each value in OUTPUTTYPE, <b>abcde</b> expands a different process for encoding, tagging and moving, so you can use the format placeholder, OUTPUT, to create different subdirectories to hold the different types. The variable OUTPUT will be 'vorbis', 'mp3', 'flac', 'spx', 'mpc', 'm4a', mp2, 'wv', 'ape', 'tta', 'wav', <br/> OUTPUTFORMAT='${OUTPUT}/${ARTISTFILE}/${ALBUMFILE}/${TRACKNUM}._${TRACKFILE}'</dd> 
<dt><b>OUTPUTFORMAT</b></dt> 
<dd>Specifies the format for completed Ogg/Vorbis, MP3, FLAC, Ogg/Speex, MPP/MP+ (Musepack) or M4A filenames. Variables are included using standard shell syntax. Allowed variables are GENRE, ALBUMFILE, ARTISTFILE, TRACKFILE, TRACKNUM, and YEAR. Default is ´${ARTISTFILE}-${ALBUMFILE}/${TRACKNUM}-${TRACKFILE}´. Make sure to use single quotes around this variable. TRACKNUM is automatically zero-padded, when the number of encoded tracks is higher than 9. When lower, you can force with '-p' in the command line.</dd> 
<dt><b>VAOUTPUTFORMAT</b></dt> 
<dd>Just like OUTPUTFORMAT but for Various Artists discs. The default is 'Various-${ALBUMFILE}/${TRACKNUM}.${ARTISTFILE}-${TRACKFILE}'</dd> 
<dt><b>ONETRACKOUTPUTFORMAT</b></dt> 
<dd>Just like OUTPUTFORMAT but for single-track rips (see option &quot;-1&quot;). The default is '${ARTISTFILE}-${ALBUMFILE}/${ALBUMFILE}'</dd> 
<dt><b>VAONETRACKOUTPUTFORMAT</b></dt> 
<dd>Just like ONETRACKOUTPUTFORMAT but for Various Artists discs. The default is 'Various-${ALBUMFILE}/${ALBUMFILE}'</dd> 
<dt><b>MAXPROCS</b></dt> 
<dd>Defines how many encoders to run at once. This makes for huge speedups on SMP systems. You should run one encoder per CPU at once for maximum efficiency, although more doesn't hurt very much. Set it &quot;0&quot; when using mp3dist to avoid getting encoding processes in the local host.</dd> 
<dt><b>LOWDISK</b></dt> 
<dd>If set to y, conserves disk space by encoding tracks immediately after reading them. This is substantially slower than normal operation but requires several hundred MB less space to complete the encoding of an entire CD. Use only if your system is low on space and cannot encode as quickly as it can read. <p>Note that this option may also help when reading a CD with errors. This is because on a scratchy disk reading is quite timing sensitive and this option reduces the background load on the system which allows the ripping program more precise control.</p> </dd> 
<dt><b>BATCHNORM</b></dt> 
<dd>If set to y, enables batch mode normalization, which preserves relative volume differences between tracks of an album. Also enables nogap encoding when using the ´lame´ encoder.</dd> 
<dt><b>NOGAP</b></dt> 
<dd>Activate the lame's --nogap option, that allows files found in CDs with no silence between songs (such as live concerts) to be encoded without noticeable gaps. WARNING: lame's --nogap disables the Xing mp3 tag. This tag is required for mp3 players to correctly display track lengths when playing variable-bit-rate mp3 files.</dd> 
<dt><b>PLAYLISTFORMAT</b></dt> 
<dd>Specifies the format for completed playlist filenames. Works like the OUTPUTFORMAT configuration variable. Default is ´${ARTISTFILE}_-_${ALBUMFILE}.m3u´. Make sure to use single quotes around this variable.</dd> 
<dt><b>PLAYLISTDATAPREFIX</b></dt> 
<dd>Specifies a prefix for filenames within a playlist. Useful for http playlists, etc.</dd> 
<dt><b>DOSPLAYLIST</b></dt> 
<dd>If set, the resulting playlist will have CR-LF line endings, needed by some hardware-based players.</dd> 
<dt><b>COMMENT</b></dt> 
<dd>Specifies a comment to embed in the ID3 or Ogg comment field of each finished track. Can be up to 28 characters long. Supports the same syntax as OUTPUTFORMAT. Does not currently support ID3v2.</dd> 
<dt><b>REMOTEHOSTS</b></dt> 
<dd>Specifies a comma-delimited list of systems to use for remote encoding using <b>distmp3</b>. Equivalent to -r.</dd> 
<dt><b>mungefilename</b></dt> 
<dd>mungefilename() is an <b>abcde</b> shell function that can be overridden via <i>abcde.conf</i>. It takes CDDB data as $1 and outputs the resulting filename on stdout. It defaults to deleting any preceding dots to filename, replacing spaces with an underscore and eating characters which variously Windows and Linux do not permit. <br/> If you modify this function, it is probably a good idea to keep the forward slash munging (UNIX cannot store a file with a '/' char in it) as well as the control character munging (NULs can't be in a filename either, and newlines and such in filenames are typically not desirable). <br/> New to abcde 2.7.3 are the user definable functions mungetrackname, mungeartistname and mungealbumname which default to mungefilename. These permit finer-grained control of track name, artist name and album name for the ultra-fastidious.</dd> 
<dt><b>mungegenre</b></dt> 
<dd>mungegenre () is a shell function used to modify the $GENRE variable. As a default action, it takes $GENRE as $1 and outputs the resulting value to stdout converting all UPPERCASE characters to lowercase.</dd> 
<dt><b>pre_read</b></dt> 
<dd>pre_read () is a shell function which is executed before the CDROM is read for the first time, during <b>abcde</b> execution. It can be used to close the CDROM tray, to set its speed (via &quot;setcd&quot; or via &quot;eject&quot;, if available) and other preparation actions. The default function is empty.</dd> 
<dt><b>post_read</b></dt> 
<dd>post_read () is a shell function which is executed after the CDROM is read (and, if applies, before the CDROM is ejected). It can be used to read a TOC from the CDROM, or to try to read the DATA areas from the CD (if any exist). The default function is empty.</dd> 
<dt><b>post_encode</b></dt> 
<dd>post_encode () is a shell function which is executed after the encoding process. It can be used to move completed files to another location, run any sort of testing on the completed files or embed album art if the built in embedding provided by abcde's embedalbumart function is not to your taste. The default function is empty.</dd> 
<dt><b>EJECTCD</b></dt> 
<dd>If set to &quot;y&quot;, <b>abcde</b> will call <b><a href="/docs/linux/man/1-eject/">eject</a></b>(1) to eject the cdrom from the drive after all tracks have been read. It has no effect when CDROM is set to a flac file.</dd> 
<dt><b>EXTRAVERBOSE</b></dt> 
<dd>If set to &quot;1&quot;, some operations which are usually now shown to the end user are visible, such as CDDB queries. Useful for initial debug and if your network/CDDB server is slow. Set to &quot;2&quot; or more for even more verbose output.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Possible ways one can call <b>abcde</b>:</p>
<dl> 
<dt><b>abcde</b></dt> 
<dd>Will work in most systems</dd> 
<dt><b>abcde -d /dev/cdrom2</b></dt> 
<dd>If the CDROM you are reading from is not the standard <i>/dev/cdrom</i> (in GNU/Linux systems)</dd> 
<dt><b>abcde -o vorbis,flac</b></dt> 
<dd>Will create both Ogg/Vorbis and Ogg/FLAC files.</dd> 
<dt><b>abcde -o vorbis:&quot;-b 192&quot;</b></dt> 
<dd>Will pass &quot;-b 192&quot; to the Ogg/Vorbis encoder, without having to modify the config file</dd> 
<dt><b>abcde -o mp3,flac,m4a,wv,ogg -B</b></dt> 
<dd>abcde will create mp3, flac, m4a, wv and ogg files and also select suitable album art, download and embed the album art into all 5 sets of tracks.</dd> 
<dt><b>abcde -W 1</b></dt> 
<dd>For double+ CD settings: will create the 1st CD starting with the track number 101, and will add a comment &quot;CD 1&quot; to the tracks, the second starting with 201 and so on.</dd> 
<dt><b>abcde -d singletrack.flac -o vorbis:&quot;-q 6&quot;</b></dt> 
<dd>Will extract the files contained in singletrack FLAC file using the embedded cuesheet and then encode the output files to Ogg/Vorbis with a quality setting of 6.</dd>
</dl> <h2>BACKEND TOOLS</h2>
<p><b>abcde</b> requires the following backend tools to work:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>An Ogg/Vorbis, MP3, FLAC, Ogg/Speex, MPP/MP+(Musepack), M4A encoder or Opus encoder (oggenc, vorbize, lame, gogo, bladeenc, l3enc, mp3enc, flac, speexenc, mpcenc, fdkaac, neroAacEnc, faac, wavpack, opusenc).</dd> 
<dt><b>*</b></dt> 
<dd>An audio CD reading utility (cdparanoia, icedax, cdda2wav, libcdio (cd-paranoia), pird, dagrab). To read CD-TEXT information, icedax or cdda2wav will be needed.</dd> 
<dt><b>*</b></dt> 
<dd>cd-discid, a CDDB DiscID reading program.</dd> 
<dt><b>*</b></dt> 
<dd>An HTTP retrieval program: wget, fetch (FreeBSD) or curl (Mac OS X, among others). Alternatively, abcde-musicbrainz-tool (which depends on Perl and some Musicbrainz libraries) can be used to retrieve CDDB information about the CD.</dd> 
<dt><b>*</b></dt> 
<dd>(for MP3s) id3 or eyeD3, id3 v1 and v2 tagging programs.</dd> 
<dt><b>*</b></dt> 
<dd>For Monkey's Audio (ape) tagging Robert Muth's 'apetag' is required.</dd> 
<dt><b>*</b></dt> 
<dd>To retrieve album art a glyrc package is required and optionally the ImageMagick package should be installed.</dd> 
<dt><b>*</b></dt> 
<dd>(optional) distmp3, a client/server for distributed mp3 encoding.</dd> 
<dt><b>*</b></dt> 
<dd>(optional) normalize-audio, a WAV file volume normalizer.</dd> 
<dt><b>*</b></dt> 
<dd>(optional) a replaygain file volume modifier (vorbisgain, metaflac, mp3gain, mpcgain, wvgain),</dd> 
<dt><b>*</b></dt> 
<dd>(optional) mkcue, a CD cuesheet extractor.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cdparanoia/">cdparanoia</a></b>(1), <b><a href="/docs/linux/man/1-cd-paranoia/">cd-paranoia</a></b>(1) <b><a href="/docs/linux/man/1-icedax/">icedax</a></b>(1), <b>cdda2wav</b>(1), <b><a href="/docs/linux/man/1-twolame/">twolame</a></b>(1), <b><a href="/docs/linux/man/1-mid3v2/">mid3v2</a></b>(1), <b>pird</b>(1), <b>dagrab</b>(1), <b>normalize-audio</b>(1), <b><a href="/docs/linux/man/1-oggenc/">oggenc</a></b>(1), <b>vorbize</b>(1), <b><a href="/docs/linux/man/1-flac/">flac</a></b>(1), <b><a href="/docs/linux/man/1-speexenc/">speexenc</a></b>(1), <b>mpcenc</b>(1), <b><a href="/docs/linux/man/1-faac/">faac</a></b>(1), <b>fdkaac</b>(1), <b><a href="/docs/linux/man/1-identify/">identify</a></b>(1), <b><a href="/docs/linux/man/1-display/">display</a></b>(1), <b><a href="/docs/linux/man/1-convert/">convert</a></b>(1), <b><a href="/docs/linux/man/1-wavpack/">wavpack</a></b>(1), <b><a href="/docs/linux/man/1-wvgain/">wvgain</a></b>(1), <b>wvtag</b>(1), <b>id3</b>(1), <b><a href="/docs/linux/man/1-eyed3/">eyeD3</a></b>(1), <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1), <b>fetch</b>(1), <b><a href="/docs/linux/man/1-cd-discid/">cd-discid</a></b>(1), <b>distmp3</b>(1), <b>distmp3host</b>(1), <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1), <b>mkcue</b>(1), <b><a href="/docs/linux/man/1-vorbisgain/">vorbisgain</a></b>(1), <b><a href="/docs/linux/man/1-mp3gain/">mp3gain</a></b>(1)</p>
 <h2>DATA FORMATS</h2>
<p>The CDDB metadata format is used a lot by abcde, both for lookups and internally. It's documented online at http://ftp.freedb.org/pub/freedb/latest/DBFORMAT</p>
 <h2>AUTHORS</h2>
<p>Robert Woodcock &lt;rcw@debian.org&gt;, Jesus Climent &lt;jesus.climent@hispalinux.es&gt;, Colin Tuckley &lt;colint@debian.org&gt;, Steve McIntyre &lt;93sam@debian.org&gt;, Andrew Strong &lt;andrew.david.strong@gmail.com&gt; and contributions from many others.</p>
