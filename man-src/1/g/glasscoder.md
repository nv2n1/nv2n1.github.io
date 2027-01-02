---
title: "glasscoder(1)"
name: "glasscoder"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glasscoder/"
description: "glasscoder – Minimalist audio encoder for live streaming"
---

<p>glasscoder – Minimalist audio encoder for live streaming</p>

 <h2>SYNOPSIS</h2>
<pre><code>glasscoder [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>glasscoder</b>(1) is an audio encoder that is capable of generating live streams using a variety of formats and sending them to an Icecast or Shoutcast audio streaming server or posting them as HTTP Live Streams [HLS]. It is also capable of acting as an Icecast-compatible server in its own right, serving streams directly to client players and thus eliminating the need for an intervening Icecast server instance.</p>

<p><b>glasscoder</b>(1) has no GUI or configuration file components at all; its sole 'user interface' being its command-line invocation. As such, it is particularly well suited for being driven by an external process or controller such as <b>glassgui</b>(1) or <b>glasscommander</b>(1).</p>

 <h2>OPTIONS</h2>
<p><b>--audio-atomic-frames</b></p> 

<p>Emit a stream consisting of self-contained frames --e.g. by disabling the MPEG-1 bit reservoir. Useful mostly for debugging.</p>

 
<p><b>--audio-bitrate=</b><i>kbps</i></p> 

<p>The constant stream data rate in kilobits per second. Default value is <b>128</b>. Use of this option is mutually exclusive with that of the <b>--audio-quality</b> option (see below).</p>

 
<p><b>--audio-channels=</b><i>chans</i></p> 

<p>The number of audio channels to use. Valid values are <b>1</b> or <b>2</b>. Default value is <b>2</b>.</p>

 
<p><b>--audio-device=</b><i>type</i></p> 

<p>The type of audio device to use. The default value is <b>JACK</b>. See the <b>DEVICE OPTIONS</b> section (below) for the options appropriate for each audio device type. Valid values are:</p>

<p><b>ALSA</b></p> 

<p>The Advanced Linux Sound Architecture.</p>

 

<p><b>FILE</b></p> 

<p>Stream directly from a file.</p>

 

<p><b>JACK</b></p> 

<p>The Jack Audio Connection Kit.</p>

 

 
<p><b>--audio-format=</b><i>fmt</i></p> 

<p>The audio encoding format to use. The default value is <b>VORBIS</b>. Valid <i>fmt</i> values are:</p>

<p><b>MP2</b></p> 

<p>MPEG-1/1.5 Layer 2</p>

 

<p><b>MP3</b></p> 

<p>MPEG-1/1.5 Layer 3</p>

 

<p><b>OPUS</b></p> 

<p>Ogg Opus (RFC-6716)</p>

 

<p><b>PCM16</b></p> 

<p>PCM16 Uncompressed</p>

 

<p><b>VORBIS</b></p> 

<p>Ogg Vorbis</p>

 

 
<p><b>--audio-quality=</b><i>qual</i></p> 

<p>Use variable bitrate streaming at the given audio quality. <i>qual</i> can be in the range <b>0.0</b> (lowest quality) to <b>1.0</b> (highest). Use of this option is mutually exclusive with that of the <b>--audio-bitrate</b> option (see above).</p>

 
<p><b>--audio-samplerate=</b><i>rate</i></p> 

<p>The audio sample rate to use for streaming. If the underlying audio layer is operating at a different sample rate, the input will be automatically resampled to this rate. Default value is <b>44100</b>.</p>

 
<p><b>--credentials-file=</b><i>filename</i></p> 

<p>Get the credentials for connecting to the server in the <i>filename</i> file. The contents of the file should be formatted as follows:</p>
 <pre>[Credentials]
Username=&lt;username&gt;
Password=&lt;password&gt;
</pre> 
<p>When using the <b>--ssh-identity</b> option, the passphrase for the specified identity file should be used as the password value.</p>

 
<p><b>--delete-credentials</b></p> 

<p>Delete the file specified by <b>--credentials-file</b> after being read.</p>

 
<p><b>--errors-string=</b><i>string</i></p> 

<p>Prepend <i>string</i> to messages sent to the <b>syslog</b> service (see the <b>--errors-to</b> option, below). Useful for disambiguating messages from multiple <b>glasscoder</b>(1) instances.</p>

 
<p><b>--errors-to=</b><i>dest</i></p> 

<p>Send error messages to <i>dest</i> (default standard error). Valid destinations are:</p>

<p><b>STDERR</b></p> 

<p>Standard error.</p>

 

<p><b>SYSLOG</b></p> 

<p>The system syslog service.</p>

 

<p><b>STDOUT</b></p> 

<p>Standard output,in machine readable format (useful for communication with another 'controller' program). See also the <b>--meter-data</b> option below.</p>

 

 
<p><b>--help</b></p> 

<p>Print a short usage message and exit.</p>

 
<p><b>--list-codecs</b></p> 

<p>Print a list of available codecs and then exit.</p>

 
<p><b>--list-devices</b></p> 

<p>Print a list of available source devices and then exit.</p>

 
<p><b>--metadata-port=</b><i>port</i></p> 

<p>Accept metadata updates via HTTP at port <i>port</i>. Default value is <b>0</b>, which disables metadata updates. See the METADATA section (below) for information regarding the supported update formats.</p>

 
<p><b>--meter-data</b></p> 

<p>Output meter level updates on standard output. Useful for driving an external metering display.</p>

 
<p><b>--server-auth=</b>[<i>username</i>][<b>:</b><i>password</i>] (DEPRECATED)</p> 

<p>The authentication parameters to use. This parameter has no default.</p>

<p>NEVER USE THIS OPTION! It allows credentials to be seen by other users on the system. Use the <b>--credentials-file</b> option to specify server credentials instead.</p>

 
<p><b>--server-exit-on-last</b></p> 

<p>Exit the program upon closure of the last player connection. This setting is used only by the IceStreamer server.</p>

 
<p><b>--server-max-connections=</b><i>conns</i></p> 

<p>Allow a maximum of <i>conns</i> simultaneous player connections. Players beyond this maximum attempting to connect will receive an immediate TCP disconnect before the HTTP handshake. This setting is used only by the IceStreamer server.</p>

 
<p><b>--server-no-deletes</b></p> 

<p>Do not clean up or delete content previously posted to the publishing point. This setting is used only by the HLS server type.</p>

 
<p><b>--server-pipe=</b><i>pathname</i></p> 

<p>Location to create a UNIX socket for piping connection socket descriptors. Useful for implementing proxy connectors for the IceStreamer server. For further details about this feature, see the Proxy Connections section of the <b>glasscoder-ipc</b>(7) man page. The default is to create no UNIX socket. This setting is used only by the IceStreamer server.</p>

 
<p><b>--server-script-down=</b><i>cmd</i></p> 

<p>Run the command <i>cmd</i> when the connection enters the disconnected state.</p>

 
<p><b>--server-script-up=</b><i>cmd</i></p> 

<p>Run the command <i>cmd</i> when the connection enters the connected state.</p>

 
<p><b>--server-start-connections=</b><i>conns</i></p> 

<p>Do not start the audio transport until at least <i>conns</i> connections have been established. Used only by the IceStreamer server in conjunction with the <b>FILE</b> audio device. Default value is <b>0</b> --i.e. start the transport immediately.</p>

 
<p><b>--server-type=</b><i>type</i></p> 

<p>The type of streaming server to use (default is <b>Icecast2</b>). Valid values for <i>type</i> are:</p>

<p><b>FILE</b></p> 

<p>Local file</p>

 
<p><b>FILEARCHIVE</b></p> 

<p>Local file archive. Stream to a set of files on the local system, starting a new file at the beginning of each hour.</p>

 
<p><b>HLS</b></p> 

<p>HLS/HTTP Live Streaming</p>

 
<p><b>IceCast2</b></p> 

<p>IceCast v2</p>

 
<p><b>IceOut</b></p> 

<p>Output an Icecast-compatible stream on standard output.</p>

 
<p><b>IceStreamer</b></p> 

<p>Stream directly to players using the internal Icecast-compatible server.</p>

 
<p><b>Shout1</b></p> 

<p>Shoutcast v1</p>

 
<p><b>Shout2</b></p> 

<p>Shoutcast v2</p>

 

 
<p><b>--server-url=</b><i>url</i></p> 

<p>The URL describing the server resource to stream to. See the SUPPORTED URL SCHEMES section (below) for a list of what URL schemes are appropriate for which server types.</p>

<p>When used with a <b>--server-type</b> of <b>IceStreamer</b>, the host part of the URL is used to specify the address of the network interface to use for streaming (use <b>0.0.0.0</b> to indicate ALL interfaces). This parameter has no default.</p>

 
<p><b>--server-user-agent=</b><i>agent-string</i></p> 

<p>The User-Agent header value to use when connecting to external servers. Default value is <b>GlassCoder/2.1.1</b>. This setting is used only by <b>IceCast2</b> and <b>HLS</b> servers.</p>

 
<p><b>--ssh-identity=</b><i>filename</i></p> 

<p>The path to the file containing an <a href="/docs/linux/man/1-ssh/">ssh</a>(1) identity to use when connecting via SFTP. When using this option, the passphrase for the identity file should be provided as the server password. See the <b>--credentials-file</b> option for details.</p>

 
<p><b>--stream-aim=</b><i>aim</i></p> 

<p>The AOL Instant Messenger ID to associate with the stream. There is no default value. This setting is used only by Shoutcast servers.</p>

 
<p><b>--stream-description=</b><i>string</i></p> 

<p>The string to show as the stream description. There is no default value. This setting is used only by Icecast servers.</p>

 
<p><b>--stream-genre=</b><i>string</i></p> 

<p>The string to show as the stream genre. There is no default value. This setting is used only by Icecast and Shoutcast servers.</p>

 
<p><b>--stream-icq=</b><i>icq</i></p> 

<p>The ICQ ID to associate with the stream. There is no default value. This setting is used only by Shoutcast servers.</p>

 
<p><b>--stream-irc=</b><i>irc</i></p> 

<p>The Internet Relay Chat ID to associate with the stream. There is no default value. This setting is used only by Shoutcast servers.</p>

 
<p><b>--stream-name=</b><i>string</i></p> 

<p>The string to show as the stream name. There is no default value. This setting is used only by Icecast and Shoutcast servers.</p>

 
<p><b>--stream-timestamp-offset=</b><i>offset</i></p> 

<p>The offset to add to the value of stream timestamps, in seconds. Default value is <b>0</b>. This setting is used only for HLS streams.</p>

 
<p><b>--stream-url=</b><i>url</i></p> 

<p>The URL to show for a page giving more information about the stream. There is no default value. This setting is used only by Icecast and Shoutcast servers, but is ignored by Shoutcast v2 servers.</p>

 
<p><b>--verbose</b></p> 

<p>Increase verbosity level of information printed to standard error. WARNING: this may cause cleartext passwords to printed!</p>

 
<p><b>--version</b></p> 

<p>Output version information and exit.</p>

 
 <h2>DEVICE OPTIONS</h2>
<p><b>Advanced Linux Sound Architecture</b> (<b>--audio-device=</b><b>ALSA</b>)</p> 

<p><b>--alsa-device=</b><i>dev</i></p> 

<p>The name of the ALSA device to use. If no <b>--audio-device</b> option is given, then the <b>hw:0</b> device will be used.</p>

 

 
<p><b>Direct File Streaming</b> (<b>--audio-device=</b><b>FILE</b>)</p> 

<p><b>--file-name=</b><i>name</i></p> 

<p>The name of the file to stream. If no <b>--file-name</b> option is given, then the name of the file will be read from standard input.</p>

 

 
<p><b>The Jack Audio Connection Kit</b> (<b>--audio-device=</b><b>JACK</b>)</p> 

<p><b>--jack-client-name=</b><i>name</i></p> 

<p>The name of the JACK client to use. Default is <b>glasscoder</b>.</p>

 <p><b>--jack-gain=</b><i>gain</i></p> 

<p>Apply a fixed gain of <i>gain</i> dB before encoding. Default is <b>0</b> dB.</p>

 <p><b>--jack-server-name=</b><i>name</i></p> 

<p>The name of the JACK server instance to use.</p>

 

 

 <h2>SUPPORTED URL SCHEMES</h2>
<p>Not all URL schemes are supported by all server types. The following chart breaks down the options.</p>
<p><b>Table 1. Supported URL Schemes by Server Type</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>Server Type</b></td> <td style="text-align: center;"><b>FILE://</b></td> <td style="text-align: center;"><b>HTTP://</b></td> <td style="text-align: center;"><b>SFTP://</b></td> </tr> <tr> <td>FILE</td> <td style="text-align: center;">Yes</td> <td style="text-align: center;">No</td> <td style="text-align: center;">No</td> </tr> <tr> <td>FILEARCHIVE</td> <td style="text-align: center;">Yes</td> <td style="text-align: center;">No</td> <td style="text-align: center;">No</td> </tr> <tr> <td>HLS</td> <td style="text-align: center;">Yes</td> <td style="text-align: center;">Yes [1]</td> <td style="text-align: center;">Yes</td> </tr> <tr> <td>IceCast2</td> <td style="text-align: center;">No</td> <td style="text-align: center;">Yes [2]</td> <td style="text-align: center;">No</td> </tr> <tr> <td>IceOut</td> <td style="text-align: center;">No</td> <td style="text-align: center;">Yes</td> <td style="text-align: center;">No</td> </tr> <tr> <td>IceStreamer</td> <td style="text-align: center;">No</td> <td style="text-align: center;">Yes</td> <td style="text-align: center;">No</td> </tr> <tr> <td>Shout1</td> <td style="text-align: center;">No</td> <td style="text-align: center;">Yes [2]</td> <td style="text-align: center;">No</td> </tr> <tr> <td>Shout2</td> <td style="text-align: center;">No</td> <td style="text-align: center;">Yes [2]</td> <td style="text-align: center;">No</td> </tr> <tr> <td colspan="4">[1] Utilizes the HTTP <i>PUT</i> and <i>DELETE</i> methods</td> </tr> <tr> <td colspan="4">[2] Utilizes the HTTP <i>GET</i> method</td> </tr>
</table>

 <h2>METADATA</h2>
<p>GlassCoder supports the notion of two types of metadata: &quot;channel-based&quot; metadata, which applies to the stream as a whole and does not change for the duration of an encoding session; and &quot;timed&quot; metadata, which can be changed in synchronization with the content of the audio stream. Channel-based metadata can be specified by means of options given to <b>glasscoder</b>(1) and will be covered in detail in the sections devoted to specific server types (below).</p>
<p>The primary mechanism for supplying timed metadata in GlassCoder is by means of a JSON document containing the desired metadata, sent to the target <b>glasscoder</b>(1) instance at the port specified by the <b>--metadata-port</b> option by means of an HTTP <i>POST</i> operation. The basic format of the JSON document is as follows:</p>

 <pre>{
&quot;Metadata&quot;: {
&quot;Field1&quot;: &quot;Some value&quot;,
&quot;Field2&quot;: &quot;Some other value&quot;
}
}</pre> <p>Not all server types support metadata, and those that do utilize wildly different schemas. Following is a breakdown of the available metadata options by server type:</p> <h3>IceCast2</h3>
<p><b>Channel Metadata</b> <br/>
</p> <p>IceCast2 supports the following channel metadata fields:</p>

<p>Name</p> 

<p>Specified by the <b>--stream-name</b> option.</p>

 <p>Description</p> 

<p>Specified by the <b>--stream-description</b> option.</p>

 <p>URL</p> 

<p>Should be a link to content related to the stream. Specified by the <b>--stream-url</b> option.</p>

 <p>Genre</p> 

<p>Should be a single word describing the nature of the stream content. Specified by the <b>--stream-genre</b> option.</p>

 <p><b>Timed Metadata</b> <br/>
</p> <p>IceCast2 provides one field of text, called StreamTitle, which can be dynamically updated to reflect the content currently playing on the stream. By convention, this is usually formatted as '<b>Artist</b> - <b>Title</b>' on streams containing musical content.</p>
<p>For example, to set the StreamTitle field to <b>The Beatles - Hey Jude</b>, the following JSON could be used:</p>
 <pre>{
&quot;Metadata&quot;: {
&quot;StreamTitle&quot;: &quot;The Beatles - Hey Jude&quot;
}
}
</pre> 
 <p><b>Legacy Interface</b> <br/>
</p> 

<p>In addition to the primary JSON interface, the StreamTitle can be set by sending an HTTP <i>GET</i> request to a running <b>glasscoder</b>(1) instance, using the TCP port specified in the <b>--metadata-port=</b><i>port</i> option. The request must be in the following format:</p>

 <pre>http://<i>hostname</i>:<i>tcp-port</i>/admin/metadata?mount=<i>mount-point</i>&amp;mode=updinfo&amp;song=<i>string</i>
</pre> 

<p>Where:</p>

<p><i>hostname</i> - The hostname or IP address of the system running <b>glasscoder</b>(1)</p>

<p><i>tcp-port</i> - The TCP port number specified in the <b>--metadata-port</b> option to <b>glasscoder</b>(1)</p>

<p><i>mount-point</i> - The mountpoint of the stream</p>

<p><i>string</i> - The string to set, encoded as specified in Section 2 of RFC3986</p>

<p>For example, to set a string of &quot;The Beatles - Hey Jude&quot; via a <b>glasscoder</b>(1) instance running at <b>encoder.example.com</b> with a <b>--metadata-port</b> value of <b>1234</b> for a mountpoint of <b>MyStream</b>, the URL would be:</p>

<p><b> http://encoder.example.com:1234/admin/metadata?mount=MyStream&amp;mode=updinfo&amp;song=The%20Beatles%20-%20Hey%20Jude </b></p>  <h3>ShoutCast</h3>
<p><b>Channel Metadata</b> <br/>
</p> <p>ShoutCast supports the following channel metadata fields:</p>

<p>Name</p> 

<p>Specified by the <b>--stream-name</b> option.</p>

 <p>URL</p> 

<p>Should be a link to content related to the stream. Specified by the <b>--stream-url</b> option.</p>

 <p>Genre</p> 

<p>Should be a single word describing the nature of the stream content. Specified by the <b>--stream-genre</b> option.</p>

 <p>ICQ ID</p> 

<p>Should be User Identification Number for an ICQ user associated with the stream content. Specified by the <b>--stream-icq</b> option.</p>

 <p>AOL Instant Messenger ID</p> 

<p>Should be an ID for an AOL Instant Messenger user associated with the stream content. Specified by the <b>--stream-aim</b> option.</p>

 <p>IRC ID</p> 

<p>Should be an ID for an Internet Relay Chat channel associated with the stream content. Specified by the <b>--stream-irc</b> option.</p>

 <p><b>Timed Metadata</b> <br/>
</p> <p>ShoutCast provides two fields of text which can be dynamically updated to reflect the content currently playing on the stream, called StreamTitle and StreamUrl. By convention, the StreamTitle is usually formatted as '<b>Artist</b> - <b>Title</b>' on streams containing musical content, while StreamUrl is used to provide a URL whence stream specific content --e.g. album cover art -- can be retrieved.</p>
<p>For example, to set the StreamTitle field to <b>The Beatles - Hey Jude</b> and the StreamUrl field to <b>http://images.example.com/1234.png</b>, the following JSON could be used:</p>
 <pre>{
&quot;Metadata&quot;: {
&quot;StreamTitle&quot;: &quot;The Beatles - Hey Jude&quot;,
&quot;StreamUrl&quot;: &quot;http://images.example.com/1234.png&quot;
}
}
</pre> 

<p><br/>
<b>Note</b></p><p>The use of either of these fields is optional in any given metadata update. If only one field is given, the other will remain unchanged.</p>
 <p><b>Legacy Interface</b> <br/>
</p> 

<p>In addition to the primary JSON interface, the StreamTitle and StreamUrl fields can be set by sending an HTTP <i>GET</i> request to a running <b>glasscoder</b>(1) instance, using the TCP port specified in the <b>--metadata-port=</b><i>port</i> option. The request must be in the following format:</p>

 <pre>http://<i>hostname</i>:<i>tcp-port</i>/admin.cgi?pass=<i>password</i>&amp;mode=updinfo&amp;song=<i>stream-title</i>&amp;url=<i>stream-url</i>
</pre> 

<p>Where:</p>

<p><i>hostname</i> - The hostname or IP address of the system running <b>glasscoder</b>(1)</p>

<p><i>tcp-port</i> - The TCP port number specified in the <b>--metadata-port</b> option to <b>glasscoder</b>(1)</p>

<p><i>password</i> - The ShoutCast password, encoded as specified in Section 2 of RFC3986</p>

<p><i>stream-title</i> - The string to set for StreamTitle, encoded as specified in Section 2 of RFC3986</p>

<p><i>stream-url</i> - The string to set for StreamUrl, encoded as specified in Section 2 of RFC3986</p>

<p>For example, to set a StreamTitle of &quot;The Beatles - Hey Jude&quot; and a StreamUrl of &quot;http://image.example.com/1234.png&quot; with a password of &quot;MyPassword&quot; via a <b>glasscoder</b>(1) instance running at <b>encoder.example.com</b> with a <b>--metadata-port</b> value of <b>1234</b>, the URL would be:</p>

<p><b> http://encoder.example.com:1234/admin.cgi?pass=MyPassword&amp;mode=updinfo&amp;song=The%20Beatles%20-%20Hey%20Jude&amp;url=http://image.example.com/1234.png </b></p>  <h3>HTTP Live Streams (HLS)</h3>
<p><b>Timed Metadata</b> <br/>
</p> <p>HLS supports timed metadata in the form of embedded ID3v2.4 tags. Available fields thus include the entire set of text tags defined in the ID3v2.4 frame specification (available at http://id3.org/id3v2.4.0-frames).</p>
<p>For example, a typical metadata update could use the following JSON:</p>
 <pre>{
&quot;Metadata&quot;: {
&quot;TIT2&quot;: &quot;Hey Jude&quot;,
&quot;TPE1&quot;: &quot;The Beatles&quot;,
&quot;TALB&quot;: &quot;The White Album&quot;,
&quot;TRSO&quot;: &quot;WXYZ Radio&quot;
}
}
</pre> 

<p>A user defined text information frame (<b>TXXX</b>) can be sent by using the following special notation for the field identifier:</p>
<p>TXXX<i>desc</i></p>
<p>Where:</p>

<p><i>desc</i> - The TXXX Description string (see Section 4.2.6 of the ID3v2.4 Frame Specification)</p>

<p>For example:</p>

 <pre>{
&quot;Metadata&quot;: {
&quot;TIT2&quot;: &quot;Hey Jude&quot;,
&quot;TPE1&quot;: &quot;The Beatles&quot;,
&quot;TALB&quot;: &quot;The White Album&quot;,
&quot;TRSO&quot;: &quot;WXYZ Radio&quot;,
&quot;TXXXxyz&quot;: &quot;TXXX frame with a description string of \&quot;xyz\&quot;&quot;
}
}
</pre>  
 <h2>NOTES</h2>
<p>The Debian version of GlassCoder does not support the MPEG-4 HE-AAC+ encoding, as it is non-free. The AudioScience HPI source device is excluded for the same reason.</p>

 <h2>BUGS</h2>
<p>Never use the <b>--server-auth</b> option; it allows credentials to be seen by other users on the system. Use the <b>--credentials-file</b> option to specify server credentials instead.</p>
<p>Ogg metadata support is still missing.</p>

 <h2>AUTHOR</h2>
<p>Fred Gleason &lt;fredg@paravelsystems.com&gt;</p>

 <h2>SEE ALSO</h2>
<p><b>glasscoder-ipc</b>(7), <b>glasscommander</b>(1), <b>glassgui</b>(1), <b><a href="/docs/linux/man/1-jackd/">jackd</a></b>(1)</p>
<p>RFC3986 - Uniform Resource Identifier (URI): Generic Syntax</p>
<p>ID3v2.4 Native Frame Specification (http://id3.org/id3v2.4.0-frames)</p>
 <h2>AUTHOR</h2>
<p><b>Fred Gleason</b> &lt;fredg@paravelsystems.com&gt;</p>
<p>Application Author</p>
