---
title: "Audio::Scan(3)"
name: "audio-scan"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-scan/"
description: "Audio::Scan – Fast C metadata and tag reader for all common audio file formats"
---

<p>Audio::Scan – Fast C metadata and tag reader for all common audio file formats</p> <h2>SYNOPSIS</h2>
<pre><code>    use Audio::Scan;
    my $data = Audio::Scan-&gt;scan('/path/to/file.mp3');
    # Just file info
    my $info = Audio::Scan-&gt;scan_info('/path/to/file.mp3');
    # Just tags
    my $tags = Audio::Scan-&gt;scan_tags('/path/to/file.mp3');
    # Scan without reading (possibly large) artwork into memory.
    # Instead of binary artwork data, the size of the artwork will be returned instead.
    {
        local $ENV{AUDIO_SCAN_NO_ARTWORK} = 1;
        my $data = Audio::Scan-&gt;scan('/path/to/file.mp3');
    }
    # Scan a filehandle
    open my $fh, '&lt;', 'my.mp3';
    my $data = Audio::Scan-&gt;scan_fh( mp3 =&gt; $fh );
    close $fh;
    # Scan and compute an audio MD5 checksum
    my $data = Audio::Scan-&gt;scan( '/path/to/file.mp3', { md5_size =&gt; 100 * 1024 } );
    my $md5 = $data-&gt;{info}-&gt;{audio_md5};</code></pre><h2>DESCRIPTION</h2>
<p>Audio::Scan is a C-based scanner for audio file metadata and tag information. It currently supports MP3, MP4, Ogg Vorbis, FLAC, ASF, WAV, AIFF, Musepack, Monkey's Audio, and WavPack.</p>
<p>See below for specific details about each file format.</p> <h2>METHODS</h2> <h3>scan( $path, [ \%OPTIONS ] )</h3>
<p>Scans $path for both metadata and tag information. The type of scan performed is determined by the file's extension. Supported extensions are:</p>

<pre>    MP3:  mp3, mp2
    MP4:  mp4, m4a, m4b, m4p, m4v, m4r, k3g, skm, 3gp, 3g2, mov
    AAC (ADTS): aac
    Ogg:  ogg, oga
    FLAC: flc, flac, fla
    ASF:  wma, wmv, asf
    Musepack:  mpc, mpp, mp+
    Monkey's Audio:  ape, apl
    WAV: wav
    AIFF: aiff, aif
    WavPack: wv
</pre>
<p>This method returns a hashref containing two other hashrefs: info and tags. The contents of the info and tag hashes vary depending on file format, see below for details.</p>
<p>An optional hashref may be provided with the following values:</p>

<pre>    md5_size =&gt; $audio_bytes_to_checksum
</pre>
<p>An MD5 will be computed of the first N audio bytes. Any tags in the file are automatically skipped, so this is a useful way of determining if a file's audio content is the same even if tags may have been changed. The hex MD5 value is returned in the $info-&gt;{audio_md5} key. This option will reduce performance, so choose a small enough size that works for you, you should probably avoid using more than 64K for example.</p>
<p>For FLAC files that already contain an MD5 checksum, this value will be used instead of calculating a new one.</p>

<pre>    md5_offset =&gt; $offset
</pre>
<p>Begin computing the audio_md5 value starting at $offset. If this value is not specified, $offset defaults to a point in the middle of the file.</p> <h3>scan_info( $path, [ \%OPTIONS ] )</h3>
<p>If you only need file metadata and don't care about tags, you can use this method.</p> <h3>scan_tags( $path, [ \%OPTIONS ] )</h3>
<p>If you only need the tags and don't care about the metadata, use this method.</p> <h3>scan_fh( $type =&gt; $fh, [ \%OPTIONS ] )</h3>
<p>Scans a filehandle. $type is the type of file to scan as, i.e. &quot;mp3&quot; or &quot;ogg&quot;. Note that FLAC does not support reading from a filehandle.</p> <h3>find_frame( $path, $timestamp_in_ms )</h3>
<p>Returns the byte offset to the first audio frame starting from the given timestamp (in milliseconds).</p>
<dl> 
<dt>MP3, Ogg, FLAC, ASF, MP4</dt> 
<dd>The byte offset to the data packet containing this timestamp will be returned. For file formats that don't provide timestamp information such as MP3, the best estimate for the location of the timestamp will be returned. This will be more accurate if the file has a Xing header or is CBR for example.</dd> 
<dt>WAV, AIFF, Musepack, Monkey's Audio, WavPack</dt> 
<dd>Not yet supported by find_frame.</dd>
</dl> <h3>find_frame_return_info( $path, $timestamp_in_ms )</h3>
<p>The header of an MP4/OggFlac file contains various metadata that refers to the structure of the audio data, making seeking more difficult to perform. This method will return the usual $info hash with 2 additional keys:</p>

<pre>    seek_offset - The seek offset in bytes
    seek_header - A rewritten MP4/OggFlac header that can be prepended to the audio data
                  found at seek_offset to construct a valid bitstream. Specifically, for MP4
                  the following boxes are rewritten: stts, stsc, stsz, stco. For FLAC, the
                  number of samples and md5 in STREAMINFO are zero'd
</pre>
<p>For example, to seek 30 seconds into a file and write out a new MP4 file seeked to this point:</p>

<pre>    my $info = Audio::Scan-&gt;find_frame_return_info( $file, 30000 );
    open my $f, '&lt;', $file;
    sysseek $f, $info-&gt;{seek_offset}, 1;
    open my $fh, '&gt;', 'seeked.m4a';
    print $fh $info-&gt;{seek_header};
    while ( sysread( $f, my $buf, 65536 ) ) {
        print $fh $buf;
    }
    close $f;
    close $fh;
</pre> <h3>find_frame_fh( $type =&gt; $fh, $offset )</h3>
<p>Same as &quot;find_frame&quot;, but with a filehandle.</p> <h3>find_frame_fh_return_info( $type =&gt; $fh, $offset )</h3>
<p>Same as &quot;find_frame_return_info&quot;, but with a filehandle.</p> <h3><b>has_flac()</b></h3>
<p>Deprecated. Always returns 1 now that FLAC is always enabled.</p> <h3>is_supported( $path )</h3>
<p>Returns 1 if the given path can be scanned by Audio::Scan, or 0 if not.</p> <h3><b>get_types()</b></h3>
<p>Returns an array of strings of the file types supported by Audio::Scan.</p> <h3>extensions_for( $type )</h3>
<p>Returns an array of strings of the file extensions that are considered to be the file type <i>$type</i><i></i>.</p> <h3>type_for( $extension )</h3>
<p>Returns file type for a given extension. Returns <i>undef</i> for unsupported extensions.</p> <h2>SKIPPING ARTWORK</h2>
<p>To save memory while reading tags, you can opt to skip potentially large embedded artwork. To do this, set the environment variable AUDIO_SCAN_NO_ARTWORK:</p>

<pre>    local $ENV{AUDIO_SCAN_NO_ARTWORK} = 1;
    my $tags = Audio::Scan-&gt;scan_tags($file);
</pre>
<p>This will return the length of the embedded artwork instead of the actual image data. In some cases it will also return a byte offset to the image data, which can be used to extract the image using more efficient means. Note that the offset is not always returned so if you want to use this data make sure to check for offset. If offset is not present, the only way to get the image data is to perform a normal tag scan without the environment variable set.</p>
<p>One limitation that currently exists is that memory for embedded images is still allocated for ASF and Ogg Vorbis files.</p>
<p>This information is returned in different ways depending on the format:</p>
<p>ID3 (MP3, AAC, WAV, AIFF):</p>

<pre>    $tags-&gt;{APIC}-&gt;[3]: image length
    $tags-&gt;{APIC}-&gt;[4]: image offset (unless APIC would need unsynchronization)
</pre>
<p>MP4:</p>

<pre>    $tags-&gt;{COVR}: image length
    $tags-&gt;{COVR_offset}: image offset (always available)
</pre>
<p>Ogg Vorbis:</p>

<pre>    $tags-&gt;{ALLPICTURES}-&gt;[0]-&gt;{image_data}: image length
    Image offset is not supported with Vorbis because the data is always base64-encoded.
</pre>
<p>FLAC:</p>

<pre>    $tags-&gt;{ALLPICTURES}-&gt;[0]-&gt;{image_data}: image length
    $tags-&gt;{ALLPICTURES}-&gt;[0]-&gt;{offset}: image offset (always available)
</pre>
<p>ASF:</p>

<pre>    $tags-&gt;{'WM/Picture'}-&gt;{image}: image length
    $tags-&gt;{'WM/Picture'}-&gt;{offset}: image offset (always available)
</pre>
<p>APE, Musepack, WavPack, MP3 with APEv2:</p>

<pre>    $tags-&gt;{'COVER ART (FRONT)'}: image length
    $tags-&gt;{'COVER ART (FRONT)_offset'}: image offset (always available)
</pre> <h2>MP3</h2> <h3>INFO</h3>
<p>The following metadata about a file may be returned:</p>

<pre>    id3_version (i.e. &quot;ID3v2.4.0&quot;)
    id3_was_unsynced (if a v2.2/v2.3 file needed whole-tag unsynchronization)
    song_length_ms (duration in milliseconds)
    layer (i.e. 3)
    stereo
    samples_per_frame
    padding
    audio_size (size of all audio frames)
    audio_offset (byte offset to first audio frame)
    bitrate (in bps, determined using Xing/LAME/VBRI if possible, or average in the worst case)
    samplerate (in kHz)
    vbr (1 if file is VBR)
    dlna_profile (if file is compliant)
    If a Xing header is found:
    xing_frames
    xing_bytes
    xing_quality
    If a VBRI header is found:
    vbri_delay
    vbri_frames
    vbri_bytes
    vbri_quality
    If a LAME header is found:
    lame_encoder_version
    lame_tag_revision
    lame_vbr_method
    lame_lowpass
    lame_replay_gain_radio
    lame_replay_gain_audiophile
    lame_encoder_delay
    lame_encoder_padding
    lame_noise_shaping
    lame_stereo_mode
    lame_unwise_settings
    lame_source_freq
    lame_surround
    lame_preset
</pre> <h3>TAGS</h3>
<p>Raw tags are returned as found. This means older tags such as ID3v1 and ID3v2.2/v2.3 are converted to ID3v2.4 tag names. Multiple instances of a tag in a file will be returned as arrays. Complex tags such as APIC and COMM are returned as arrays. All tag fields are converted to upper-case. All text is converted to UTF-8.</p>
<p>Sample tag data:</p>

<pre>    tags =&gt; {
          ALBUMARTISTSORT =&gt; &quot;Solar Fields&quot;,
          APIC =&gt; [ &quot;image/jpeg&quot;, 3, &quot;&quot;, &lt;binary data snipped&gt; ],
          CATALOGNUMBER =&gt; &quot;INRE 017&quot;,
          COMM =&gt; [&quot;eng&quot;, &quot;&quot;, &quot;Amazon.com Song ID: 202981429&quot;],
          &quot;MUSICBRAINZ ALBUM ARTIST ID&quot; =&gt; &quot;a2af1f31-c9eb-4fff-990c-c4f547a11b75&quot;,
          &quot;MUSICBRAINZ ALBUM ID&quot; =&gt; &quot;282143c9-6191-474d-a31a-1117b8c88cc0&quot;,
          &quot;MUSICBRAINZ ALBUM RELEASE COUNTRY&quot; =&gt; &quot;FR&quot;,
          &quot;MUSICBRAINZ ALBUM STATUS&quot; =&gt; &quot;official&quot;,
          &quot;MUSICBRAINZ ALBUM TYPE&quot; =&gt; &quot;album&quot;,
          &quot;MUSICBRAINZ ARTIST ID&quot; =&gt; &quot;a2af1f31-c9eb-4fff-990c-c4f547a11b75&quot;,
          &quot;REPLAYGAIN_ALBUM_GAIN&quot; =&gt; &quot;-2.96 dB&quot;,
          &quot;REPLAYGAIN_ALBUM_PEAK&quot; =&gt; &quot;1.045736&quot;,
          &quot;REPLAYGAIN_TRACK_GAIN&quot; =&gt; &quot;+3.60 dB&quot;,
          &quot;REPLAYGAIN_TRACK_PEAK&quot; =&gt; &quot;0.892606&quot;,
          TALB =&gt; &quot;Leaving Home&quot;,
          TCOM =&gt; &quot;Magnus Birgersson&quot;,
          TCON =&gt; &quot;Ambient&quot;,
          TCOP =&gt; &quot;2005 ULTIMAE RECORDS&quot;,
          TDRC =&gt; &quot;2004-10&quot;,
          TIT2 =&gt; &quot;Home&quot;,
          TPE1 =&gt; &quot;Solar Fields&quot;,
          TPE2 =&gt; &quot;Solar Fields&quot;,
          TPOS =&gt; &quot;1/1&quot;,
          TPUB =&gt; &quot;Ultimae Records&quot;,
          TRCK =&gt; &quot;1/11&quot;,
          TSOP =&gt; &quot;Solar Fields&quot;,
          UFID =&gt; [
                &quot;http://musicbrainz.org&quot;,
                &quot;1084278a-2254-4613-a03c-9fed7a8937ca&quot;,
          ],
    },
</pre> <h2>MP4</h2> <h3>INFO</h3>
<p>The following metadata about a file may be returned:</p>

<pre>    audio_offset (byte offset to start of mdat)
    audio_size
    compatible_brands
    file_size
    leading_mdat (if file has mdat before moov)
    major_brand
    minor_version
    song_length_ms
    timescale
    dlna_profile (if file is compliant)
    tracks (array of tracks in the file)
        Each track may contain:
        audio_type
        avg_bitrate
        bits_per_sample
        channels
        duration
        encoding
        handler_name
        handler_type
        id
        max_bitrate
        samplerate
</pre> <h3>TAGS</h3>
<p>Tags are returned in a hash with all keys converted to upper-case. Keys starting with 0xA9 (copyright symbol) will have this character stripped out. Sample tag data:</p>

<pre>    tags =&gt; {
       AART              =&gt; &quot;Album Artist&quot;,
       ALB               =&gt; &quot;Album&quot;,
       ART               =&gt; &quot;Artist&quot;,
       CMT               =&gt; &quot;Comments&quot;,
       COVR              =&gt; &lt;binary data snipped&gt;,
       CPIL              =&gt; 1,
       DAY               =&gt; 2009,
       DESC              =&gt; &quot;Video Description&quot;,
       DISK              =&gt; &quot;1/2&quot;,
       &quot;ENCODING PARAMS&quot; =&gt; &quot;vers\0\0\0\1acbf\0\0\0\2brat\0\1w\0cdcv\0\1\6\5&quot;,
       GNRE              =&gt; &quot;Jazz&quot;,
       GRP               =&gt; &quot;Grouping&quot;,
       ITUNNORM          =&gt; &quot; 00000000 00000000 00000000 00000000 00000000 00000000 00000000 00000000 00000000 00000000&quot;,
       ITUNSMPB          =&gt; &quot; 00000000 00000840 000001E4 00000000000001DC 00000000 00000000 00000000 00000000 00000000 00000000 00000000 00000000&quot;,
       LYR               =&gt; &quot;Lyrics&quot;,
       NAM               =&gt; &quot;Name&quot;,
       PGAP              =&gt; 1,
       SOAA              =&gt; &quot;Sort Album Artist&quot;,
       SOAL              =&gt; &quot;Sort Album&quot;,
       SOAR              =&gt; &quot;Sort Artist&quot;,
       SOCO              =&gt; &quot;Sort Composer&quot;,
       SONM              =&gt; &quot;Sort Name&quot;,
       SOSN              =&gt; &quot;Sort Show&quot;,
       TMPO              =&gt; 120,
       TOO               =&gt; &quot;iTunes 8.1.1, QuickTime 7.6&quot;,
       TRKN              =&gt; &quot;1/10&quot;,
       TVEN              =&gt; &quot;Episode ID&quot;,
       TVES              =&gt; 12,
       TVSH              =&gt; &quot;Show&quot;,
       TVSN              =&gt; 12,
       WRT               =&gt; &quot;Composer&quot;,
    },
</pre> <h2>AAC (ADTS)</h2> <h3>INFO</h3>
<p>The following metadata about a file is returned:</p>

<pre>    audio_offset
    audio_size
    bitrate (in bps)
    channels
    file_size
    profile (Main, LC, or SSR)
    samplerate (in kHz)
    song_length_ms (duration in milliseconds)
    dlna_profile (if file is compliant)
</pre> <h2>OGG VORBIS</h2> <h3>INFO</h3>
<p>The following metadata about a file is returned:</p>

<pre>    version
    channels
    stereo
    samplerate (in kHz)
    bitrate_average (in bps)
    bitrate_upper
    bitrate_nominal
    bitrate_lower
    blocksize_0
    blocksize_1
    audio_offset (byte offset to audio)
    audio_size
    song_length_ms (duration in milliseconds)
</pre> <h3>TAGS</h3>
<p>Raw Vorbis comments are returned. All comment keys are capitalized.</p> <h2>FLAC</h2> <h3>INFO</h3>
<p>The following metadata about a file is returned:</p>

<pre>    channels
    samplerate (in kHz)
    bitrate (in bps)
    file_size
    audio_offset (byte offset to first audio frame)
    audio_size
    song_length_ms (duration in milliseconds)
    bits_per_sample
    frames
    minimum_blocksize
    maximum_blocksize
    minimum_framesize
    maximum_framesize
    audio_md5
    total_samples
</pre> <h3>TAGS</h3>
<p>Raw FLAC comments are returned. All comment keys are capitalized. Some data returned is special:</p>
<p>APPLICATION</p>

<pre>    Each application block is returned in the APPLICATION tag keyed by application ID.
</pre>
<p>CUESHEET_BLOCK</p>

<pre>    The CUESHEET_BLOCK tag is an array containing each line of the cue sheet.
</pre>
<p>ALLPICTURES</p>

<pre>    Embedded pictures are returned in an ALLPICTURES array.  Each picture has the following metadata:
        mime_type
        description
        width
        height
        depth
        color_index
        image_data
        picture_type
</pre> <h2>ASF (Windows Media Audio/Video)</h2> <h3>INFO</h3>
<p>The following metadata about a file may be returned. Reading the ASF spec is encouraged if you want to find out more about any of these values.</p>

<pre>    audio_offset (byte offset to first data packet)
    audio_size
    broadcast (boolean, whether the file is a live broadcast or not)
    codec_list (array of information about codecs used in the file)
    creation_date (UNIX timestamp when file was created)
    data_packets
    drm_key
    drm_license_url
    drm_protection_type
    drm_data
    file_id (unique file ID)
    file_size
    index_blocks
    index_entry_interval (in milliseconds)
    index_offsets (byte offsets for each second of audio, per stream. Useful for seeking)
    index_specifiers (indicates which stream a given index_offset points to)
    language_list (array of languages referenced by the file's metadata)
    lossless (boolean)
    max_bitrate
    max_packet_size
    min_packet_size
    mutex_list (mutually exclusive stream information)
    play_duration_ms
    preroll
    script_commands
    script_types
    seekable (boolean, whether the file is seekable or not)
    send_duration_ms
    song_length_ms (the actual length of the audio, in milliseconds)
    dlna_profile (if file is compliant)
</pre>
<p>STREAMS</p>
<p>The streams array contains metadata related to an individul stream within the file. The following metadata may be returned:</p>

<pre>    DeviceConformanceTemplate
    IsVBR
    alt_bitrate
    alt_buffer_fullness
    alt_buffer_size
    avg_bitrate (most accurate bitrate for this stream)
    avg_bytes_per_sec (audio only)
    bitrate
    bits_per_sample (audio only)
    block_alignment (audio only)
    bpp (video only)
    buffer_fullness
    buffer_size
    channels (audio only)
    codec_id (audio only)
    compression_id (video only)
    encode_options
    encrypted (boolean)
    error_correction_type
    flag_seekable (boolean)
    height (video only)
    index_type
    language_index (offset into language_list array)
    max_object_size
    samplerate (in kHz) (audio only)
    samples_per_block
    stream_number
    stream_type
    super_block_align
    time_offset
    width (video only)
</pre> <h3>TAGS</h3>
<p>Raw tags are returned. Tags that occur more than once are returned as arrays. In contrast to the other formats, tag keys are NOT capitalized. There is one special key:</p>
<p>WM/Picture</p>
<p>Pictures are returned as a hash with the following keys:</p>

<pre>    image_type (numeric type, same as ID3v2 APIC)
    mime_type
    description
    image
</pre> <h2>WAV</h2> <h3>INFO</h3>
<p>The following metadata about a file may be returned.</p>

<pre>    audio_offset
    audio_size
    bitrate (in bps)
    bits_per_sample
    block_align
    channels
    dlna_profile (if file is compliant)
    file_size
    format (WAV format code, 1 == PCM)
    id3_version (if an ID3v2 tag is found)
    samplerate (in kHz)
    song_length_ms
</pre> <h3>TAGS</h3>
<p>WAV files can contain several different types of tags. &quot;Native&quot; WAV tags found in a LIST block may include these and others:</p>

<pre>    IARL - Archival Location
    IART - Artist
    ICMS - Commissioned
    ICMT - Comment
    ICOP - Copyright
    ICRD - Creation Date
    ICRP - Cropped
    IENG - Engineer
    IGNR - Genre
    IKEY - Keywords
    IMED - Medium
    INAM - Name (Title)
    IPRD - Product (Album)
    ISBJ - Subject
    ISFT - Software
    ISRC - Source
    ISRF - Source Form
    TORG - Label
    LOCA - Location
    TVER - Version
    TURL - URL
    TLEN - Length
    ITCH - Technician
    TRCK - Track
    ITRK - Track
</pre>
<p>ID3v2 tags can also be embedded within WAV files. These are returned exactly as for MP3 files.</p> <h2>AIFF</h2> <h3>INFO</h3>
<p>The following metadata about a file may be returned.</p>

<pre>    audio_offset
    audio_size
    bitrate (in bps)
    bits_per_sample
    block_align
    channels
    compression_name (if AIFC)
    compression_type (if AIFC)
    dlna_profile (if file is compliant)
    file_size
    id3_version (if an ID3v2 tag is found)
    samplerate (in kHz)
    song_length_ms
</pre> <h3>TAGS</h3>
<p>ID3v2 tags can be embedded within AIFF files. These are returned exactly as for MP3 files.</p> <h2>MONKEY'S AUDIO (APE)</h2> <h3>INFO</h3>
<p>The following metadata about a file may be returned.</p>

<pre>    audio_offset
    audio_size
    bitrate (in bps)
    channels
    compression
    file_size
    samplerate (in kHz)
    song_length_ms
    version
</pre> <h3>TAGS</h3>
<p>APEv2 tags are returned as a hash of key/value pairs.</p> <h2>MUSEPACK</h2> <h3>INFO</h3>
<p>The following metadata about a file may be returned.</p>

<pre>    audio_offset
    audio_size
    bitrate (in bps)
    channels
    encoder
    file_size
    profile
    samplerate (in kHz)
    song_length_ms
</pre> <h3>TAGS</h3>
<p>Musepack uses APEv2 tags. They are returned as a hash of key/value pairs.</p> <h2>WAVPACK</h2> <h3>INFO</h3>
<p>The following metadata about a file may be returned.</p>

<pre>    audio_offset
    audio_size
    bitrate (in bps)
    bits_per_sample
    channels
    encoder_version
    file_size
    hybrid (1 if file is lossy) (v4 only)
    lossless (1 if file is lossless) (v4 only)
    samplerate
    song_length_ms
    total_samples
</pre> <h3>TAGS</h3>
<p>WavPack uses APEv2 tags. They are returned as a hash of key/value pairs.</p> <h2>DSF</h2> <h3>INFO</h3>
<p>The following metadata about a file may be returned.</p>

<pre>    audio_offset
    audio_size
    bits_per_sample
    channels
    song_length_ms
    samplerate
    block_size_per_channel
</pre> <h3>TAGS</h3>
<p>ID3v2 tags can be embedded within DSF files. These are returned exactly as for MP3 files.</p> <h2>DSDIFF (DFF)</h2> <h3>INFO</h3>
<p>The following metadata about a file may be returned.</p>

<pre>    audio_offset
    audio_size
    bits_per_sample
    channels
    song_length_ms
    samplerate
    tag_diti_title
    tag_diar_artist
</pre> <h3>TAGS</h3>
<p>No separate tags are supported by the DSDIFF format.</p> <h2></h2> <h2>THANKS</h2>
<p>Logitech &amp; Slim Devices, for letting us release so much of our code to the world. Long live Squeezebox!</p>
<p>Kimmo Taskinen, Adrian Smith, Clive Messer, and Jurgen Kramer for DSF/DSDIFF support and various other fixes.</p>
<p>Some code from the Rockbox project was very helpful in implementing ASF and MP4 seeking.</p>
<p>Some of the file format parsing code was derived from the mt-daapd project, and adapted by Netgear. It has been heavily rewritten to fix bugs and add more features.</p>
<p>The source to the original Netgear C scanner for SqueezeCenter is located at &lt;http://svn.slimdevices.com/repos/slim/7.3/trunk/platforms/readynas/contrib/scanner&gt;</p>
<p>The audio MD5 feature uses an MD5 implementation by L. Peter Deutsch, &lt;ghost@aladdin.com&gt;.</p> <h2>SEE ALSO</h2>
<p>ASF Spec &lt;http://www.microsoft.com/windows/windowsmedia/forpros/format/asfspec.aspx&gt;</p>
<p>MP4 Info: &lt;http://standards.iso.org/ittf/PubliclyAvailableStandards/c051533_ISO_IEC_14496-12_2008.zip&gt; &lt;http://www.geocities.com/xhelmboyx/quicktime/formats/mp4-layout.txt&gt;</p> <h2>AUTHORS</h2>
<p>Andy Grundman, &lt;andy@hybridized.org&gt;</p>
<p>Dan Sully, &lt;daniel@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010-2011 Logitech, Inc.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
