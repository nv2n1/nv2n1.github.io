---
title: "wvtag(1)"
name: "wvtag"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wvtag/"
description: "wvtag – manipulate wavpack metadata"
---

<p><code>wvtag</code> – manipulate wavpack metadata</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>wvtag</code></td> <td>[<code>-options</code>] <var>file ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>wvtag</code> applies the specified metadata operations to each of the specified WavPack source files in this order: clean, import, delete, write, extract, list. Note that WavPack metadata is stored in APEv2 tags, and <code>wvtag</code> will automatically import from an ID3v1 tag if it is the only tag present in the source file, and that ID3v1 tag will be deleted and replaced with an APEv2 tag if an edit is requested.</p> <h3>OPTIONS</h3>
<dl> 
<dt><code>--allow-huge-tags</code></dt> 
<dd>allow tag data up to 16 MB. Embedding &gt; 1 MB is not recommended for portable devices and may not work with some programs, including older versions of WavPack.</dd> 
<dt><code>-c</code></dt> 
<dd>extract cuesheet only to stdout (equivalent to <code>-x</code> “cuesheet”)</dd> 
<dt><code>-cc</code></dt> 
<dd>extract cuesheet to source-name.cue file in same directory as source file (equivalent to <code>-xx</code> “cuesheet=%a.cue”)</dd> 
<dt><code>--clean</code>, <code>--clear</code></dt> 
<dd>clean all items from tag (done first)</dd> 
<dt><code>-d</code> “<var>Field</var>”</dt> 
<dd>delete specified metadata item (text or binary)</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>display this help</dd> 
<dt><code>--import-file</code> <var>infile.wv</var></dt> 
<dd>Import all tag items from the specified WavPack file into the APEv2 tag. Note that imported tag items are added to any existing tag items unless <code>--clean</code> is included. If there are &gt; 1 MB cover images present, add <code>--allow-huge-tags</code> to include them.</dd> 
<dt><code>--import-id3</code></dt> 
<dd>Import applicable tag items from ID3v2.3 tag present in DSF and possibly other files into the APEv2 tag. Note that imported tag items are added to any existing tag items unless <code>--clean</code> is included. If there are &gt; 1 MB cover images present, add <code>--allow-huge-tags</code> to include them.</dd> 
<dt><code>-l</code>, <code>--list</code></dt> 
<dd>list all tag items (done last)</dd> 
<dt><code>--no-utf8-convert</code></dt> 
<dd>don't recode passed tags from local encoding to UTF-8, assume they are in UTF-8 already</dd> 
<dt><code>-q</code></dt> 
<dd>Be quiet: keep console output to a minimum.</dd> 
<dt><code>-v</code>, <code>--version</code></dt> 
<dd>Write program version to stdout</dd> 
<dt><code>-w</code> “<var>Field</var>=”</dt> 
<dd>delete specified metadata item (text or binary)</dd> 
<dt><code>-w</code> “<var>Field</var>=<var>Value</var>”</dt> 
<dd>write specified text metadata to APEv2 tag</dd> 
<dt><code>-w</code> “<var>Field</var>=@<var>file.ext</var>”</dt> 
<dd>write specified text metadata from file to APEv2 tag, normally used for embedded cuesheets and logs (field names “Cuesheet” and “Log”)</dd> 
<dt><code>--write-binary-tag</code> “<var>Field</var>=@<var>file.ext</var>”</dt> 
<dd>write the specified binary metadata file to APEv2 tag, normally used for cover art with the specified field name “Cover Art (Front)”</dd> 
<dt><code>-x</code> “<var>Field</var>”</dt> 
<dd>extract the specified tag field only to stdout</dd> 
<dt><code>-xx</code> “<var>Field</var>[=<var>filename</var>]”</dt> 
<dd>extract the specified tag field into a named file in same directory as source file. An optional <var>filename</var> specification may contain ‘%a’ which gets replaced with the audio file base name; ‘%t’ which gets replaced with the tag field name (note that for binary tags, this comes from the data); and ‘%e’ which gets replaced with the extension of the binary tag source file (or “txt” for a text tag).</dd> 
<dt><code>-y</code></dt> 
<dd>yes to all warnings; <b>use with caution!</b></dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-wavpack/">wavpack</a>(1), <a href="/docs/linux/man/1-wvgain/">wvgain</a>(1), <a href="/docs/linux/man/1-wvunpack/">wvunpack</a>(1), <a href="www.wavpack.com">www.wavpack.com</a></p> <h2>AUTHORS</h2>
<p>David Bryant &lt;<a href="mailto:david@wavpack.com">david@wavpack.com</a>&gt; <br/> Jan Starý &lt;<a href="mailto:hans@stare.cz">hans@stare.cz</a>&gt;</p>
