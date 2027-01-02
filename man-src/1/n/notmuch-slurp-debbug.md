---
title: "notmuch-slurp-debbug(1)"
name: "notmuch-slurp-debbug"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notmuch-slurp-debbug/"
description: "notmuch-slurp-debbug – add messages from a Debian bug to notmuch"
---

<p>notmuch-slurp-debbug – add messages from a Debian bug to notmuch</p> <h2>SYNOPSIS</h2>
<pre><code>notmuch-slurp-debbug [--bts-server=SERVER] BUGNUMBER</code></pre><h2>DESCRIPTION</h2>
<p><b>notmuch-slurp-debbug</b> adds to your notmuch database any messages from a given Debian bug that the database does not already contain.</p>
<p>The script adds the messages to your maildir, and then calls <b>notmuch</b> <b>new</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--bts-server=</b><i>SERVER</i></dt> 
<dd>Passed straight through to <b>bts</b>; see <b><a href="/docs/linux/man/1-bts/">bts</a></b>(1).</dd>
</dl> <h2>CONFIGURATION</h2>
<p><b>notmuch-slurp-debbug</b> tries to read configuration from the file <b>$XDG_CONFIG_HOME</b><b>/mailscripts/notmuch-slurp-debbug</b>, or if XDG_CONFIG_HOME is not set, it falls back to trying to read <b>~/.config/mailscripts/notmuch-slurp-debbug</b>.</p>
<p>The format is <i>key = value</i>, one per line. The following configuration key is supported:</p>
<dl> 
<dt><b>maildir</b></dt> 
<dd>The full path to a maildir indexed by notmuch into which <b>notmuch-slurp-debbug</b> will insert new messages. Defaults to the &quot;inbox&quot; subdirectory of the <b>database.path</b> key in your notmuch configuration.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bts/">bts</a></b>(1), <b>notmuch</b>(1)</p> <h2>AUTHOR</h2>
<p><b>notmuch-slurp-debbug</b> was written by Sean Whitton &lt;spwhitton@spwhitton.name&gt;.</p>
