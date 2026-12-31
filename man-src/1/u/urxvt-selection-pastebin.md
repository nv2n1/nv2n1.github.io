---

title: "urxvt-selection-pastebin(1)"
name: "urxvt-selection-pastebin"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urxvt-selection-pastebin/"
description: "selection-pastebin – automatic pastebin upload"
---

<p>selection-pastebin – automatic pastebin upload</p> <h2>EXAMPLES</h2>
<pre>  URxvt.keysym.C-M-e: selection-pastebin:remote-pastebin
</pre> <h2>DESCRIPTION</h2>
<p>This is a little rarely useful extension that uploads the selection as textfile to a remote site (or does other things). (The implementation is not currently secure for use in a multiuser environment as it writes to <i>/tmp</i> directly.).</p>
<p>It listens to the &quot;selection-pastebin:remote-pastebin&quot; action, which, when activated, runs a command with &quot;%&quot; replaced by the name of the textfile. This command can be set via a resource:</p>

<pre>   URxvt.selection-pastebin.cmd: rsync -apP % ruth:/var/www/www.ta-sa.org/files/txt/.
</pre>
<p>And the default is likely not useful to anybody but the few people around here :)</p>
<p>The name of the textfile is the hex encoded md5 sum of the selection, so the same content should lead to the same filename.</p>
<p>After a successful upload the selection will be replaced by the text given in the &quot;selection-pastebin-url&quot; resource (again, the % is the placeholder for the filename):</p>

<pre>   URxvt.selection-pastebin.url: http://www.ta-sa.org/files/txt/%
</pre>
<p><i>Note to xrdb users:</i> xrdb uses the C preprocessor, which might interpret the double &quot;/&quot; characters as comment start. Use &quot;\057\057&quot; instead, which works regardless of whether xrdb is used to parse the resource file or not.</p>
