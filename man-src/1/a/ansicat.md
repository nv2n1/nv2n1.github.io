---
title: "ansicat(1)"
name: "ansicat"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ansicat/"
description: "ansicat – terminal gemini gemtext renderer for offpunk"
---

<p><code>ansicat</code> – terminal gemini gemtext renderer for offpunk</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ansicat</code></td> <td>[<code>--format</code> <var>RENDERER</var>] [<code>--mime</code> <var>MIME</var>] [<code>--url</code> <var>URL ...</var>] [<code>--mode</code> <var>MODE</var>] [<code>--linkmode</code> <var>LINKMODE</var>] [<var>INPUT ...</var>]</td> </tr>
</table><table> <tr> <td><code>ansicat</code></td> <td><code>-h</code> | <code>--help</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>ansicat is a terminal rendering tool that will render multiple formats (HTML, Gemtext, RSS, Gophermap, Image) into ANSI text and colors. When used on a file, ansicat will try to autodetect the format. When used with standard input, the format must be manually specified. If the content contains links, the original URL of the content can be specified in order to correctly modify relatives links.</p> <h3>Positional arguments</h3> <dl> 
<dt><var>INPUT</var></dt> 
<dd>path to the text to render. It defaults to the standard input.</dd>
</dl> <h3>Keyword arguments</h3> <dl> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>show a help message and exit.</dd> 
<dt><code>--format</code> <var>RENDERER</var></dt> 
<dd>renderer to use. Available renderers are <code>auto</code>, <code>gemtext</code>, <code>html</code>, <code>feed</code>, <code>gopher</code>, <code>image</code>, and <code>folder</code>. The <code>auto</code> renderer will heuristically guess the format, either thanks to the MIME type, or from the file being rendered itself.</dd> 
<dt><code>--mime</code> <var>MIME</var></dt> 
<dd>MIME type of the content to parse.</dd> 
<dt><code>--mode</code> <var>MODE</var></dt> 
<dd>MODE to use to render to choose between normal (default), full or source</dd> 
<dt><code>--linkmode</code> <var>LINKMODE</var></dt> 
<dd>LINKMODE to use to render links. Available are <code>none</code> (default) and <code>end</code>. This option will not effect render mode source.</dd> 
<dt><code>--url</code> <var>URL ...</var></dt> 
<dd>original URL of the content.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>ansicat</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>migrate-offpunk-cache(1), netcache(1), offpunk(1), openk(1), <a href="https://offpunk.net/">https://offpunk.net/</a></p> <h2>AUTHORS</h2>
<p>Lionel Dricot (Ploum) &lt;<a href="mailto:offpunk2">offpunk2</a> <a href="mailto:at">at</a> <a href="mailto:ploum.eu">ploum.eu</a>&gt;</p>
