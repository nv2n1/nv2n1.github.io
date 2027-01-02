---
title: "onak(1)"
name: "onak"
section: "1"
letter: "o"
url: "/docs/linux/man/1-onak/"
description: "onak – an OpenPGP compatible keyserver"
---

<p>onak – an OpenPGP compatible keyserver</p> <h2>SYNOPSIS</h2>
<pre><code>onak [ options ] command [ parameters ]</code></pre><h2>DESCRIPTION</h2>
<p>Perform various keyserver actions.</p> <h3>Options</h3>
<dl> 
<dt><b>-b</b></dt> 
<dd>Treat keys on stdin as binary rather than ASCII armoured.</dd> 
<dt><b>-c </b><i>FILE</i></dt> 
<dd>Use <i>FILE</i> as the config file instead of the default.</dd> 
<dt><b>-f</b></dt> 
<dd>Display fingerprints when listing keys.</dd> 
<dt><b>-u</b></dt> 
<dd>Update keys - output changes on stdout.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose; increase loglevel.</dd>
</dl> <h3>Commands</h3>
<dl> 
<dt><b>add</b></dt> 
<dd>Read OpenPGP keys from stdin and add them to the keyserver database.</dd> 
<dt><b>clean</b></dt> 
<dd>Read OpenPGP keys from stdin, run the key cleaning routines against them and dump to stdout.</dd> 
<dt><b>dumpconfig</b></dt> 
<dd>Dump the running config in new .ini format to stdout, or the provided file. Intended to help with migration from old style configuration files - onak can read and parse the old style file and this command will output the equivalent new style configuration.</dd> 
<dt><b>delete</b></dt> 
<dd>Delete a given key from the keyserver.</dd> 
<dt><b>dump</b></dt> 
<dd>Dump all the keys from the keyserver.</dd> 
<dt><b>get</b></dt> 
<dd>Retrieves the requested key from the keyserver.</dd> 
<dt><b>getphoto</b></dt> 
<dd>Retrieves the first photoid on the requested key and dumps to stdout.</dd> 
<dt><b>index</b></dt> 
<dd>Search for a key and list it.</dd> 
<dt><b>vindex</b></dt> 
<dd>Search for a key and list it and its signatures.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>onak index noodles</b></dt> 
<dd>List all keys in the keyserver that contain the word <i>noodles</i>.</dd> 
<dt><b>onak clean &lt; dirty.key &gt; clean.key</b></dt> 
<dd>Clean up one or more PGP keys. Currently this will just dedupe UIDs.</dd> 
<dt><b>gpg --export | onak -b add</b></dt> 
<dd>Export all keys on your gnupg keyring and import them into the keyserver.</dd>
</dl> <h2>FILES</h2>
<pre><i>/etc/onak.ini</i>	default configuration file</pre> <h2>NOTES</h2>
<p>This man page could probably do with some more details.</p> <h2>AUTHOR</h2>
<p>onak was written by Jonathan McDowell &lt;noodles@earth.li&gt;. It can be found at http://www.earth.li/projectpurple/progs/onak.html</p>
