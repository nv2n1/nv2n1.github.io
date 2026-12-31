---

title: "ezstream(1)"
name: "ezstream"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ezstream/"
description: "ezstream – source client for Icecast with external de-/encoder support"
---

<p><code>ezstream</code> – source client for Icecast with external de-/encoder support</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ezstream</code></td> <td>[<code>-hqrVv</code>] <code>-c</code> <var>configfile</var> [<code>-p</code> <var>pidfile</var>]</td> </tr>
</table><table> <tr> <td><code>ezstream</code></td> <td><code>-s</code> <var>file</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ezstream</code> is a command line source client for media streams, primarily for streaming to Icecast servers.</p>
<p>It allows the creation of media streams based on input from files or standard input that is piped through an optional external de- and encoder. As every part of this chain is highly configurable, ezstream can be useful in a large number of streaming setups.</p> <h3>Command line arguments</h3>
<dl> 
<dt><code>-c</code> <var>configfile</var></dt> 
<dd>Use the XML configuration in <var>configfile</var>.</dd> 
<dt><code>-h</code></dt> 
<dd>Print a summary of available command line arguments with short descriptions and exit.</dd> 
<dt><code>-p</code> <var>pidfile</var></dt> 
<dd>Write the <code>ezstream</code> process ID (a single number) to <var>pidfile</var>. The file will be written even when it already exists. A file lock is maintained until the main <code>ezstream</code> process terminates. If the file cannot be written for any reason, <code>ezstream</code> will log this, but not consider it a fatal error.</dd> 
<dt><code>-q</code></dt> 
<dd>Be more quiet. Suppress the output that external programs send to standard error.</dd> 
<dt><code>-r</code></dt> 
<dd>Maintain a line of real-time status information about the stream on standard output. (Implies <code>-q</code>.)</dd> 
<dt><code>-s</code> <var>file</var></dt> 
<dd>Run <code>ezstream</code> as a line-based shuffling utility. If a <var>playlist</var> argument of “-” is given, a list of media file names is read from standard input instead of an input file. After successfully reading the entire list, it is shuffled and printed to standard output, and <code>ezstream</code> will exit.</dd> 
<dt><code>-V</code></dt> 
<dd>Print the <code>ezstream</code> version number and exit.</dd> 
<dt><code>-v</code></dt> 
<dd>Increase logging verbosity. May be used up to three times to also include debug logging output.</dd>
</dl> <h3>Runtime control</h3>
<p><code>Ezstream</code> offers limited runtime control via signals. By sending a signal to the ezstream process, e.g. with the <a href="/docs/linux/man/1-kill/">kill</a>(1) utility, a certain action will be triggered.</p>
<dl> 
<dt><code>SIGHUP</code></dt> 
<dd>Rereads the playlist file after the track that is currently streamed. If the playlist is not to be shuffled, <code>ezstream</code> attempts to find the previously streamed file and continue with the one following it, or restarts from the beginning of the list otherwise.</dd> 
<dt><code>SIGUSR1</code></dt> 
<dd>Skips the currently playing track and moves on to the next in playlist mode, or restarts the current track when streaming a single file.</dd> 
<dt><code>SIGUSR2</code></dt> 
<dd>Triggers rereading of metadata for the stream by running the configured program or script. This is the only meaningful signal when streaming from standard input.</dd>
</dl> <h2>CONFIGURATION FILE SYNTAX</h2>
<p>The <code>ezstream</code> utility uses a simple XML configuration file format. It has a tree-like structure and is made up of <i>XML elements</i>. Of all the possible XML features, only regular elements that contain text or other elements, and comments, appear in an <code>ezstream</code> configuration file.</p>
<p>Each element in the configuration file consists of a <i>start tag</i>, its content, and an <i>end tag</i>. For example:</p>

<p><code>&lt;filename&gt;playlist.m3u&lt;/filename&gt;</code></p>
<p><code>&lt;!-- XML comments look like this. --&gt;</code></p> <h2>XML CONFIGURATION</h2>
<p>In this section, each available element is listed and described. Note that for this purpose, elements are introduced in their short, i.e. empty form. In the configuration file, they need to be used as <i>start tag + content + end tag</i>, like in the introductory example shown above.</p> <h3>Root element</h3>
<dl> 
<dt><b>&lt;ezstream /&gt;</b></dt> 
<dd>(Mandatory.) The configuration file's root element. It contains all other configuration elements.</dd>
</dl> <h3>Servers block</h3>
<dl> 
<dt><b>&lt;servers /&gt;</b></dt> 
<dd>This element contains all server blocks as child elements. Its parent is the <b>&lt;ezstream /&gt;</b> element. <p>A configuration file may contain multiple named server configurations. The stream configuration determines what server configuration should be used.</p> </dd>
</dl> <h3>Server block</h3>
<dl> 
<dt><b>&lt;server /&gt;</b></dt> 
<dd>(Mandatory.) This element contains a complete server configuration as child elements. Its parent is the <b>&lt;servers /&gt;</b> element.</dd>
</dl> <h3>Server configuration</h3>
<dl> 
<dt><b>&lt;name /&gt;</b></dt> 
<dd>Set the name of the server configuration. This may be referenced in a <b>&lt;stream /&gt;</b>. <p>The name is case-aware, but not case-sensitive.</p> <p>Default: <var>default</var></p> </dd> 
<dt><b>&lt;protocol /&gt;</b></dt> 
<dd>Transport protocol used to stream to the server:  <dl> 
<dt><var>HTTP</var></dt> 
<dd>Plain-text HTTP. The &lt;tls /&gt; option defines, if TLS via RFC2817 or RFC2818 is also attempted.</dd> 
<dt><var>HTTPS</var></dt> 
<dd>HTTP over TLS. This option implies that &lt;tls /&gt; is set to &quot;required&quot;.</dd> 
<dt><var>ICY</var></dt> 
<dd>ICY streaming protocol</dd> 
<dt><var>RoarAudio</var></dt> 
<dd>RoarAudio streaming protocol</dd> </dl> <p>Default: <var>HTTP</var></p> </dd> 
<dt><b>&lt;hostname /&gt;</b></dt> 
<dd>(Mandatory.) The FQDN host name or IP address of the server.</dd> 
<dt><b>&lt;port /&gt;</b></dt> 
<dd>Port number on which the server is listening. <p>Default: <var>8000</var></p> </dd> 
<dt><b>&lt;user /&gt;</b></dt> 
<dd>User to authenticate as on the server. <p>Default: <var>source</var></p> </dd> 
<dt><b>&lt;password /&gt;</b></dt> 
<dd>(Mandatory.) Password to authenticate with on the server.</dd> 
<dt><b>&lt;reconnect_attempts /&gt;</b></dt> 
<dd>Number of reconnect attempts in case of connection issues with the server, or 0 (zero) for trying indefinitely. <p>Default: <var>0</var></p> </dd> 
<dt><b>&lt;tls /&gt;</b></dt> 
<dd>Configure the TLS encryption requirement for the server connection. Possible values are:  <dl> 
<dt><var>None</var></dt> 
<dd>No TLS encryption will be attempted.</dd> 
<dt><var>May</var></dt> 
<dd>Opportunistic TLS encryption may be used, if the server supports it</dd> 
<dt><var>Required</var></dt> 
<dd>TLS encryption is required. This is the only setting that is providing security against both passive and active attackers.</dd> </dl> <p>Default: <var>May</var></p> <p>This option is ignored when &lt;protocol /&gt; is set to <var>HTTPS</var>, which implies a value of <var>Required</var>.</p> </dd> 
<dt><b>&lt;tls_cipher_suite /&gt;</b></dt> 
<dd>Configure allowed cipher suites for TLS. <p>For example (modern cipher suites, PFS, TLS 1.2 or better): <b>HIGH:!RSA:!SHA:!DH:!aNULL:!eNULL:!TLSv1</b>.</p> <p>Default: <i>libshout default cipher suite</i></p> </dd> 
<dt><b>&lt;ca_dir /&gt;</b></dt> 
<dd>Directory in which OpenSSL finds root CA certificates for validating the <var>HTTPS</var> server identity. <p>Default: <i>system default</i></p> </dd> 
<dt><b>&lt;ca_file /&gt;</b></dt> 
<dd>Path of a root CA bundle file for validating the <var>HTTPS</var> server identity. <p>Default: <i>system default</i></p> </dd> 
<dt><b>&lt;client_cert /&gt;</b></dt> 
<dd>X.503 client certificate and key (in PEM format containing both certificate and key in the same file) for authentication on an <var>HTTPS</var> server. <p>Default: <i>no client certificate authentication</i></p> </dd>
</dl> <h3>Streams block</h3>
<dl> 
<dt><b>&lt;streams /&gt;</b></dt> 
<dd>This element contains all stream blocks as child elements. Its parent is the <b>&lt;ezstream /&gt;</b> element. <p><i>Note:</i> While multiple stream configurations are supported by the file format, only the one configuration with the name <var>default</var> will be used by <code>ezstream</code>.</p> </dd>
</dl> <h3>Stream block</h3>
<dl> 
<dt><b>&lt;stream /&gt;</b></dt> 
<dd>(Mandatory.) This element contains the entire stream configuration as child elements. Its parent is the <b>&lt;streams /&gt;</b> element.</dd>
</dl> <h3>Stream configuration</h3>
<dl> 
<dt><b>&lt;name /&gt;</b></dt> 
<dd>Set the name of the stream configuration. <p>The name is case-aware, but not case-sensitive.</p> <p><i>Note:</i> At this time, only the stream configuration with the default name is used and must be present.</p> <p>Default: <var>default</var></p> </dd> 
<dt><b>&lt;mountpoint /&gt;</b></dt> 
<dd>(Mandatory.) Stream mountpoint on the server.</dd> 
<dt><b>&lt;public /&gt;</b></dt> 
<dd>Boolean setting of whether the broadcast may be listed in a public YP directory, or not.  <dl> 
<dt><var>0|No|False</var></dt> 
<dd>The broadcast is private (the default).</dd> 
<dt><var>1|Yes|True</var></dt> 
<dd>The broadcast is public.</dd> </dl> </dd> 
<dt><b>&lt;intake /&gt;</b></dt> 
<dd>Use the intake (input media) configuration with the provided symbolic name for this stream. <p>Default: <var>default</var></p> </dd> 
<dt><b>&lt;server /&gt;</b></dt> 
<dd>Use the server configuration with the provided symbolic name for this stream. <p>Default: <var>default</var></p> </dd> 
<dt><b>&lt;format /&gt;</b></dt> 
<dd>(Mandatory.) The stream format.  <dl> 
<dt><var>Ogg</var></dt> 
<dd>Ogg media format</dd> 
<dt><var>MP3</var></dt> 
<dd>MP3 audio format</dd> 
<dt><var>WebM</var></dt> 
<dd>WebM media format</dd> 
<dt><var>Matroska</var></dt> 
<dd>Matroska media format</dd> </dl> </dd> 
<dt><b>&lt;encoder /&gt;</b></dt> 
<dd>Use the encoder configuration with the provided symbolic name (see below), for (re)encoding the stream. Not configuring an encoder makes <code>ezstream</code> stream input media files as-is. <p>The configured encoder's output stream format must match what is configured in <b>&lt;format /&gt;</b>.</p> </dd> 
<dt><b>&lt;stream_name /&gt;</b></dt> 
<dd>Informational name of the broadcast. <p>Default: <i>none</i></p> </dd> 
<dt><b>&lt;stream_url /&gt;</b></dt> 
<dd>Informational URL associated with the broadcast, e.g. the web site. <p>Default: <i>none</i></p> </dd> 
<dt><b>&lt;stream_genre /&gt;</b></dt> 
<dd>Informational genre of the broadcast. <p>Default: <i>none</i></p> </dd> 
<dt><b>&lt;stream_description /&gt;</b></dt> 
<dd>Informational description of the broadcast. <p>Default: <i>none</i></p> </dd> 
<dt><b>&lt;stream_quality /&gt;</b></dt> 
<dd>Informational quality setting of the VBR broadcast. <p>Default: <i>none</i></p> </dd> 
<dt><b>&lt;stream_bitrate /&gt;</b></dt> 
<dd>Informational bitrate setting of the CBR broadcast. <p>Default: <i>none</i></p> </dd> 
<dt><b>&lt;stream_samplerate /&gt;</b></dt> 
<dd>Informational sample rate of the broadcast audio. <p>Default: <i>none</i></p> </dd> 
<dt><b>&lt;stream_channels /&gt;</b></dt> 
<dd>Informational number of audio channels of the broadcast. <p>Default: <i>none</i></p> </dd>
</dl> <h3>Intakes block</h3>
<dl> 
<dt><b>&lt;intakes /&gt;</b></dt> 
<dd>This element contains all intake blocks as child elements. Its parent is the <b>&lt;ezstream /&gt;</b> element. <p>A configuration file may contain multiple named intake configurations. The stream configuration determines what intake (media input) configuration should be used.</p> </dd>
</dl> <h3>Intake block</h3>
<dl> 
<dt><b>&lt;intake /&gt;</b></dt> 
<dd>(Mandatory.) This element contains the entire input media configuration as child elements. Its parent is the <b>&lt;intakes /&gt;</b> element.</dd>
</dl> <h3>Intake configuration</h3>
<dl> 
<dt><b>&lt;name /&gt;</b></dt> 
<dd>Set the name of the intake configuration. This may be referenced in a <b>&lt;stream /&gt;</b>. <p>The name is case-aware, but not case-sensitive.</p> <p>Default: <var>default</var></p> </dd> 
<dt><b>&lt;type /&gt;</b></dt> 
<dd>Configure the input media type:  <dl> 
<dt><var>autodetect</var></dt> 
<dd>Attempt to autodetect, whether the input is a playlist, or a single media file. Playlists are detected by their “<code>.m3u</code>” and “<code>.txt</code>” file name extensions. (This is the default.)</dd> 
<dt><var>file</var></dt> 
<dd>The input is one single media file.</dd> 
<dt><var>playlist</var></dt> 
<dd>The input is a playlist. Playlists are a newline-delimited list of media file path names. Comments in playlists are introduced by a ‘<code>#</code>’ sign at the beginning of a line and ignored by <code>ezstream</code>.</dd> 
<dt><var>program</var></dt> 
<dd>The input is an executable “Playlist Program”. See SCRIPTING for more information.</dd> 
<dt><var>stdin</var></dt> 
<dd>The input is read from standard input and streamed as-is without any reencoding.</dd> </dl> </dd> 
<dt><b>&lt;filename /&gt;</b></dt> 
<dd>The input media file name; mandatory for all but the <var>stdin</var> type.</dd> 
<dt><b>&lt;shuffle /&gt;</b></dt> 
<dd>Boolean setting of whether the <var>playlist</var> type media should be shuffled, or not.  <dl> 
<dt><var>0|No|False</var></dt> 
<dd>Stream the playlist content sequentially (the default).</dd> 
<dt><var>1|Yes|True</var></dt> 
<dd>Shuffle the playlist prior to streaming its content.</dd> </dl> </dd> 
<dt><b>&lt;stream_once /&gt;</b></dt> 
<dd>Boolean setting of whether <code>ezstream</code> should exit after streaming its media input, or start over.  <dl> 
<dt><var>0|No|False</var></dt> 
<dd>Attempt to start over whenever the end of the media input is reached (the default).</dd> 
<dt><var>1|Yes|True</var></dt> 
<dd>After streaming all media input, exit.</dd> </dl> </dd>
</dl> <h3>Metadata block</h3>
<dl> 
<dt><b>&lt;metadata /&gt;</b></dt> 
<dd>This element contains the entire metadata configuration as child elements. Its parent is the <b>&lt;ezstream /&gt;</b> element.</dd>
</dl> <h3>Metadata configuration</h3>
<dl> 
<dt><b>&lt;program /&gt;</b></dt> 
<dd>Set an executable “Metadata Program” to be queried for all metadata on <b>SIGUSR2</b> or whenever a new track begins. See SCRIPTING for more information. <p>Default: <i>use metadata as contained in media files</i></p> </dd> 
<dt><b>&lt;format_str /&gt;</b></dt> 
<dd>Set the format of the string that should be used for the ‘<code>@M@</code>’ placeholder, when quering for metadata from an executable. <p>Default: <code>@a@ - @t@</code></p> </dd> 
<dt><b>&lt;refresh_interval /&gt;</b></dt> 
<dd>Configure a time interval for additional metadata updates via a “Metadata Program”:  <dl> 
<dt><var>-1</var></dt> 
<dd>Do not trigger any additional metadata updates (the default).</dd> 
<dt><var>0</var></dt> 
<dd>Trigger metadata updates at the highest reasonable frequency.</dd> 
<dt><var>&gt;0</var></dt> 
<dd>Configure the time (in seconds) in between additional metadata updates.</dd> </dl> </dd> 
<dt><b>&lt;normalize_strings /&gt;</b></dt> 
<dd>Boolean setting of whether metadata strings should have excess whitespace removed, or not.  <dl> 
<dt><var>0|No|False</var></dt> 
<dd>Use metadata strings as-is (the default).</dd> 
<dt><var>1|Yes|True</var></dt> 
<dd>Trim leading and trailing whitespace, as well as remove excess whitespace in case that there is more than one in sequence.</dd> </dl> </dd> 
<dt><b>&lt;no_updates /&gt;</b></dt> 
<dd>Boolean setting of whether metadata updates should be suppressed altogether, or not.  <dl> 
<dt><var>0|No|False</var></dt> 
<dd>Update metadata in the usual manner (the default).</dd> 
<dt><var>1|Yes|True</var></dt> 
<dd>Disable all metadata updates, and keep existing metadata in streams untouched.</dd> </dl> </dd>
</dl> <h3>Decoders block</h3>
<dl> 
<dt><b>&lt;decoders /&gt;</b></dt> 
<dd>This element contains all decoder blocks as child elements. Its parent is the <b>&lt;ezstream /&gt;</b> element.</dd>
</dl> <h3>Decoder block</h3>
<dl> 
<dt><b>&lt;decoder /&gt;</b></dt> 
<dd>This element contains all configuration of a single decoder. Its parent is the <b>&lt;decoders /&gt;</b> element.</dd>
</dl> <h3>Decoder configuration</h3>
<dl> 
<dt><b>&lt;name /&gt;</b></dt> 
<dd>Set the name of the decoder configuration. <p>The name is case-aware, but not case-sensitive.</p> <p>Default: <var>default</var></p> </dd> 
<dt><b>&lt;program /&gt;</b></dt> 
<dd>(Mandatory.) Set the full command line to decode a media input file, represented by the ‘@T@’ placeholder, into a “canonical internal format” on standard output. <p>The canonical format should be the same for all configured decoders, e.g. RAW audio with a specific signedness, bitrate, and samplerate that can be consumed by encoders.</p> <p>For exotic use cases, metadata placeholders may be used here.</p> <p>Example:</p> <p><code>&lt;program&gt;oggdec -R -o - @T@&lt;/program&gt;</code></p> </dd> 
<dt><b>&lt;file_ext /&gt;</b></dt> 
<dd>(Mandatory.) Set a filename extension to be associated with this decoder. <p>It is possible to specify more than one <b>&lt;file_ext /&gt;</b> element per decoder to associate more than one file extension to the same decoder.</p> <p>A filename extension can only be associated with one decoder.</p> </dd>
</dl> <h3>Encoders block</h3>
<dl> 
<dt><b>&lt;encoders /&gt;</b></dt> 
<dd>This element contains all encoder blocks as child elements. Its parent is the <b>&lt;ezstream /&gt;</b> element.</dd>
</dl> <h3>Encoder block</h3>
<dl> 
<dt><b>&lt;encoder /&gt;</b></dt> 
<dd>This element contains all configuration of a single encoder. Its parent is the <b>&lt;encoders /&gt;</b> element.</dd>
</dl> <h3>Encoder configuration</h3>
<dl> 
<dt><b>&lt;name /&gt;</b></dt> 
<dd>(Mandatory.) Set the name of the encoder configuration. This may be referenced in a <b>&lt;stream /&gt;</b> block in case (re)encoding is desired. <p>The name is case-aware, but not case-sensitive.</p> <p>Default: <var>default</var></p> </dd> 
<dt><b>&lt;format /&gt;</b></dt> 
<dd>(Mandatory.) Stream format produced by this encoder. This must be one of the available stream formats as specified for the <b>&lt;stream /&gt;</b> block.</dd> 
<dt><b>&lt;program /&gt;</b></dt> 
<dd>(Mandatory.) Set the full command line to encode the “canonical internal format” from standard input into a supported stream format on standard output. <p>Metadata placeholders may be used here.</p> <p>Example:</p> <p><code>&lt;program&gt;oggenc -r -q 1.5 -t @M@ -&lt;/program&gt;</code></p> </dd>
</dl> <h2>SCRIPTING</h2>
<p>The <code>ezstream</code> utility provides hooks for externally controlled playlist and metadata management. This is done by running external programs or scripts that need to behave in ways explained here.</p> <h3>Common Rules</h3>
<ul> <li>The program must be an executable file.</li> <li>The program must write one line to standard output and exit.</li> <li>The program must not require arbitrary command line options to function. A wrapper script must be used if there is no other way.</li>
</ul> <h3>Playlist Programs</h3>
<ul> <li>The program must return only filenames, with one filename per execution.</li> <li>The program should not return an empty line unless <code>ezstream</code> is supposed to know that the end of the playlist has been reached. This is significant when the <code>&lt;stream_once/&gt;</code> option is enabled.</li>
</ul> <h3>Metadata Programs</h3>
<ul> <li>The program must not return anything (just a newline character is okay) if it is called by <code>ezstream</code> with a command line argument that the program does not support.</li> <li>When called without command line arguments, the program should return a complete string that should be used for metadata.</li> <li>When called with the command line argument &quot;<code>artist</code>&quot;, the program should return only the artist information of the metadata. (Optional.)</li> <li>When called with the command line argument &quot;<code>title</code>&quot;, the program should return only the title information of the metadata. (Optional.)</li> <li>The supplied metadata must be encoded in UTF-8.</li>
</ul> <h2>METADATA</h2>
<p>The main tool for handling metadata with <code>ezstream</code> is placeholders in decoder and encoder commands that are replaced with real content during runtime.</p>
<p><i>Note:</i> All placeholders are replaced with content enclosed in single quotes, with escaped single quote and backslash characters in between, so that interpretation by the shell does not occur. <i>Do not add any additional quoting!</i></p> <h3>Metadata Placeholders</h3>
<dl> 
<dt><b>@T@</b></dt> 
<dd>Replaced with the media file name. Required in <code>/ezstream/decoders/decoder/program</code>. Available in <code>/ezstream/metadata/format_str</code>.</dd> 
<dt><b>@M@</b></dt> 
<dd>Replaced with a metadata string. (See below for a detailed explanation.) Available in <code>/ezstream/decoders/decoder/program</code> and <code>/ezstream/encoders/encoder/program</code>.</dd> 
<dt><b>@a@</b></dt> 
<dd>Replaced with the artist information. Available in <code>/ezstream/decoders/decoder/program</code>, <code>/ezstream/encoders/encoder/program</code> and <code>/ezstream/metadata/format_str</code>.</dd> 
<dt><b>@t@</b></dt> 
<dd>Replaced with the title information. Available in <code>/ezstream/decoders/decoder/program</code>, <code>/ezstream/encoders/encoder/program</code> and <code>/ezstream/metadata/format_str</code>.</dd> 
<dt><b>@b@</b></dt> 
<dd>Replaced with the album information. Available in <code>/ezstream/decoders/decoder/program</code>, <code>/ezstream/encoders/encoder/program</code> and <code>/ezstream/metadata/format_str</code>.</dd> 
<dt><b>@s@</b></dt> 
<dd>Replaced with the string returned by <code>/ezstream/metadata/program</code> when called without any command line arguments. Available only in <code>/ezstream/metadata/format_str</code>.</dd>
</dl> <h3>The @M@ Placeholder</h3>
<p>While all other placeholders are simply replaced with whatever data they are associated with, ‘<code>@M@</code>’ is context-sensitive. The logic used by <code>ezstream</code> is the following:</p> <pre>If ('@M@ is present')
    If (/ezstream/metadata/program AND /ezstream/metadata/format_str)
        Replace with format string result.
    Else
        If (NOT /ezstream/metadata/program AND '@t@ is present')
            Replace with empty string.
        else
            Replace with generated metadata string.
        Endif
    Endif
Endif</pre> <p>The generated metadata string for ‘<code>@M@</code>’ is of the format “<i>Artist - Title</i>”, if both artist and title information is available. If one of the two is missing, the available one is displayed without a leading or trailing dash, e.g. just “<i>Artist</i>”. If neither artist nor title are available, the name of the media file — without its file extension — is used.</p> <h3>Metadata Caveats</h3>
<p>It is possible to generate strange results with odd combinations of placeholders, external metadata programs and updates during runtime via <b>SIGUSR2</b>. If things start to become just confusing, simplify.</p>
<p>Metadata updates during runtime are done with a eccentric feature of libshout. Additional metadata information that is already present in the stream sent via <code>ezstream</code> is usually destroyed and replaced with the new data. It is not possible to properly discern between artist and title information, which means that anything set with the <b>SIGUSR2</b> feature will continue to end up entirely in the &quot;<i>Title</i>&quot; field of a stream.</p>
<p>Additional limitations in Icecast may apply as well, where one historic example is that of all possible Ogg-based streams, only Ogg Vorbis can have its metadata manipulated.</p>
<p>The ID3v1 tags (relevant when streaming in MP3 format) do not specify any character encoding, so <code>ezstream</code> operates in a manner of “best effort”. In case of encoding issues, it may help to explicitly set a codeset to work with via the <code>LC_CTYPE</code> environment variable, as <code>ezstream</code> assumes ID3v1 tags to be in the user's current locale. Note that, even though support for different locales is provided by <code>ezstream</code>, Icecast itself and the listening clients also have a say in the matter. The only way to ensure consistent results with metadata in non-Ogg streams is to use only the characters available in the ISO-8859-1 codeset.</p>
<p>External encoders may put additional, and possibly artificial, restrictions on valid characters in metadata.</p> <h2>FILES</h2>
<dl> 
<dt>/usr/share/doc/ezstream/examples</dt> 
<dd>Directory containing example configuration files for various uses of <code>ezstream</code>, as well as example playlist and metadata scripts.</dd>
</dl> <h2>SEE ALSO</h2>
<p>ezstream-cfgmigrate(1), <a href="/docs/linux/man/1-ezstream-file-sh/">ezstream-file.sh</a>(1)</p> <h2>AUTHORS</h2>
<p><code>ezstream</code> was written by:</p>
<p>Ed Zaleski ⟨oddsock@oddsock.org⟩ <br/> Moritz Grimm ⟨mgrimm@mrsserver.net⟩</p>
<p>This manual was written by Moritz Grimm.</p>
