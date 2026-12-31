---

title: "gaupol(1)"
name: "gaupol"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gaupol/"
description: "gaupol – editor for text-based subtitle files"
---

<p>gaupol – editor for text-based subtitle files</p> <h2>SYNOPSIS</h2>
<pre><code>gaupol [OPTION...] [FILE...] [+[NUM]]</code></pre><h2>DESCRIPTION</h2>
<p><b>gaupol</b> is an editor for text-based subtitle files. It supports multiple subtitle file formats and provides means of creating subtitles, editing texts and timing subtitles to match video.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show command line options.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version number.</dd> 
<dt><b>-e</b>, <b>--encoding</b>=<i>ENCODING</i></dt> 
<dd>Set the character encoding to use for opening files.</dd> 
<dt><b>--list-encodings</b></dt> 
<dd>List possible character encodings to use with <b>--encoding</b>.</dd> 
<dt><b>+[NUM]</b></dt> 
<dd>Go to subtitle number NUM in the opened file. If NUM is missing go to the last subtitle.</dd> 
<dt><b>-t</b>, <b>--translation-file</b>=<i>FILE</i></dt> 
<dd>Open translation file.</dd> 
<dt><b>-a</b>, <b>--align-method</b>=<i>METHOD</i></dt> 
<dd>Method used to align translation file's subtitle texts with main document's subtitles. Possible values are 'number' and 'position'. The default is 'position', which compares the positions in the main document and the translation file and inserts the translation texts so that those positions match. Existing subtitles are skipped and new ones inserted as needed. 'number' discards position information and inserts the N translation texts into the first N subtitles.</dd> 
<dt><b>-v</b>, <b>--video-file</b>=<i>FILE</i></dt> 
<dd>Load video file.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Osmo Salomaa &lt;otsaloma@iki.fi&gt;.</p>
