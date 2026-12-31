---

title: "transmission-create(1)"
name: "transmission-create"
section: "1"
letter: "t"
url: "/docs/linux/man/1-transmission-create/"
description: "transmission-create – command-line utility to create .torrent files"
---

<p><code>transmission-create</code> – command-line utility to create .torrent files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>transmission-create</code></td> <td>[<code>-h</code>] [<code>-p</code>] [<code>-o</code> <var>file</var>] [<code>-c</code> <var>comment</var>] [<code>-t</code> <var>tracker</var>] [<code>-s</code> <var>piece-size-KiB</var>] [<var>source file or directory</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>transmission-create</code> creates BitTorrent .torrent files from the command line</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-h</code> <code>--help</code></dt> 
<dd>Show a short help page and exit.</dd> 
<dt><code>-o</code> <code>--outfile</code></dt> 
<dd>Save the generated .torrent to this filename.</dd> 
<dt><code>-p</code> <code>--private</code></dt> 
<dd>Flag the torrent as intended for use on private trackers.</dd> 
<dt><code>-c</code> <code>--comment</code></dt> 
<dd>Add a comment to the torrent file.</dd> 
<dt><code>-s</code> <code>--piecesize</code></dt> 
<dd>Set how many KiB each piece should be, overriding the preferred default</dd> 
<dt><code>-r</code> <code>--source</code></dt> 
<dd>Set the torrent's source for private trackers</dd> 
<dt><code>-t</code> <code>--tracker</code></dt> 
<dd>Add a tracker's <var>announce URL</var> to the .torrent. Most torrents will have at least one <var>announce URL.</var> To add more than one, use this option multiple times.</dd> 
<dt><code>--anonymize</code></dt> 
<dd>Omit the optional &quot;created by&quot; and &quot;created date&quot; keys from the generated torrent which otherwise default to the Transmission version number and the current date.</dd>
</dl> <h2>AUTHORS</h2>
<p>Charles Kerr and Mike Gelfand.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-transmission-create/">transmission-create</a>(1), <a href="/docs/linux/man/1-transmission-daemon/">transmission-daemon</a>(1), <a href="/docs/linux/man/1-transmission-edit/">transmission-edit</a>(1), <a href="/docs/linux/man/1-transmission-gtk/">transmission-gtk</a>(1), <a href="/docs/linux/man/1-transmission-qt/">transmission-qt</a>(1), <a href="/docs/linux/man/1-transmission-remote/">transmission-remote</a>(1), <a href="/docs/linux/man/1-transmission-show/">transmission-show</a>(1)</p>
<p>https://transmissionbt.com/</p>
