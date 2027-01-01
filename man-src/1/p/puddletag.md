---

title: "puddletag(1)"
name: "puddletag"
section: "1"
letter: "p"
url: "/docs/linux/man/1-puddletag/"
description: "puddletag – puddletag"
---

<p>puddletag – puddletag</p> <h2>SYNOPSIS</h2>
<pre><code>puddletag [options] [file/directory paths...]</code></pre><h2>DESCRIPTION</h2>
<p>puddletag is an audio tag editor (primarily created) for GNU/Linux similar to the Windows program, Mp3tag. Unlike most taggers for GNU/Linux, it uses a spreadsheet-like layout so that all the tags you want to edit by hand are visible and easily editable.</p>
<p>The usual tag editor features are supported like extracting tag information from filenames, renaming files based on their tags by using patterns and basic tag editing.</p>
<p>Then there're Functions, which can do things like replace text, trim it, do case conversions, etc. Actions can automate repetitive tasks. You can import your QuodLibet library, lookup tags using Amazon (including cover art), Discogs (does cover art too!), FreeDB and MusicBrainz. There's quite a bit more, but I've reached my comma quota.</p>
<p>Supported formats: ID3v1, ID3v2 (mp3), MP4 (mp4, m4a, etc.), VorbisComments (ogg, flac), Musepack (mpc), Monkey's Audio (.ape) and WavPack (wv).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>file/directory paths...</b></dt> 
<dd>Paths to any files or directories which'll be loaded on startup.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help message and exit.</dd> 
<dt><b>--langfile</b>=<i>LANGFILE</i></dt> 
<dd>Path to a translation (.qm) file. If valid, this file'll be used to translate puddletag. Otherwise the last translation chosen will be used.</dd> 
<dt><b>--fontsize</b>=<i>FONTSIZE</i></dt> 
<dd>Default font size to use (in points). All UI elements except the file-view will use this font size.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Show (useless) debug messages. Do not use.</dd>
</dl> <h2>INTEGRATION WITH CMUS</h2>
<dl> 
<dt>To launch puddletag from cmus, loading all the marked files, set up a keybinding like this:</dt> 
<dd> <p><b>bind common ^T run puddletag {}</b></p> </dd> 
<dt>in a configuration file such as <i>~/.config/cmus/rc</i></dt> 

</dl> <h2>SEE ALSO</h2>
<p>The puddletag website ( <b>http://puddletag.sourceforge.net</b> ) contains more info. It is also the best place to get help.</p>
