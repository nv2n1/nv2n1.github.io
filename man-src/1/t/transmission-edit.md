---

title: "transmission-edit(1)"
name: "transmission-edit"
section: "1"
letter: "t"
url: "/docs/linux/man/1-transmission-edit/"
description: "transmission-edit – command-line utility to modify .torrent files' announce URLs"
---

<p><code>transmission-edit</code> – command-line utility to modify .torrent files' announce URLs</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>transmission-edit</code></td> <td>[<code>-h</code>] [<code>-a</code> <var>url</var>] [<code>-d</code> <var>url</var>] [<code>-r</code> <var>search</var> <var>replace</var>] [<code>-s</code> <var>source</var>] <var>torrentfile(s)</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>transmission-edit</code> command-line utility to modify .torrent files' announce URLs</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-h</code> <code>--help</code></dt> 
<dd>Show a short help page and exit.</dd> 
<dt><code>-a</code> <code>--add</code> <var>URL</var></dt> 
<dd>Add an announce URL to the torrent's announce-list if it's not already in the list</dd> 
<dt><code>-d</code> <code>--delete</code> <var>URL</var></dt> 
<dd>Remove an announce URL from the torrent's announce-list</dd> 
<dt><code>-r</code> <code>--replace</code> <var>search</var> <var>replace</var></dt> 
<dd>Substring search-and-replace inside a torrent's announce URLs. This can be used to change an announce URL when the tracker moves or your passcode changes.</dd> 
<dt><code>-s</code> <code>--source</code> <var>source</var></dt> 
<dd>Set the source tag within a torrent</dd>
</dl> <h2>EXAMPLES</h2>
<p>Update a tracker passcode in all your torrents:</p> <pre>$ transmission-edit -r old-passcode new-passcode ~/.config/transmission/torrents/*\.torrent</pre> <h2>AUTHORS</h2>
<p>Charles Kerr and Mike Gelfand.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-transmission-create/">transmission-create</a>(1), <a href="/docs/linux/man/1-transmission-daemon/">transmission-daemon</a>(1), <a href="/docs/linux/man/1-transmission-edit/">transmission-edit</a>(1), <a href="/docs/linux/man/1-transmission-gtk/">transmission-gtk</a>(1), <a href="/docs/linux/man/1-transmission-qt/">transmission-qt</a>(1), <a href="/docs/linux/man/1-transmission-remote/">transmission-remote</a>(1), <a href="/docs/linux/man/1-transmission-show/">transmission-show</a>(1)</p>
<p>https://transmissionbt.com/</p>
