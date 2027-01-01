---

title: "rhythmbox(1)"
name: "rhythmbox"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rhythmbox/"
description: "rhythmbox – music player and library for tagged files using GStreamer"
---

<p>rhythmbox – music player and library for tagged files using GStreamer</p> <h2>SYNOPSIS</h2>
<pre><code>rhythmbox [option...]</code></pre><h2>DESCRIPTION</h2>
<p><b>rhythmbox</b> is a very easy to use music playing and management program which supports a wide range of audio formats (including mp3 and ogg). Originally inspired by Apple's iTunes, the current version also supports Internet Radio and Last.fm integration, iPod syncing and generic portable audio player support. Audio CD playback, ripping and encoding, music sharing, and Podcasts.</p>
<p>For performance reasons, the remote control abilities have been moved from the rhythmbox binary to a separate program. See <b>rhythmbox-client</b> and the corresponding man page for documentation.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d, --debug</b></dt> 
<dd>Enable debug output</dd> 
<dt><b>-D, --debug-match=</b><i>match</i></dt> 
<dd>Enable debug output matching a specified string</dd> 
<dt><b>--no-update</b></dt> 
<dd>Do not update the library with file changes</dd> 
<dt><b>-n, --no-registration</b></dt> 
<dd>Do not register the shell</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Don't save any data permanently (implies --no-registration)</dd> 
<dt><b>--rhythmdb-file=</b><i>file</i></dt> 
<dd>Path for database file to use</dd> 
<dt><b>--playlists-file=</b><i>file</i></dt> 
<dd>Path for playlists file to use</dd> 
<dt><b>--display=</b><i>DISPLAY</i></dt> 
<dd>X display to use</dd> 
<dt><b>-?, --help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-gst</b></dt> 
<dd>Show GStreamer Options</dd> 
<dt><b>--help-gtk</b></dt> 
<dd>Show GTK+ Options</dd> 
<dt><b>--help-sm-client</b></dt> 
<dd>Show session management options</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Sven Arvidsson &lt;sa@whiz.se&gt;, for the Debian system (but may be used by others).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rhythmbox-client/">rhythmbox-client</a></b>(1).</p>
<p>The online documentation available through the program's <i>Help</i> menu.</p>
