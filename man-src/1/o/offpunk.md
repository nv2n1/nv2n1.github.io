---
title: "offpunk(1)"
name: "offpunk"
section: "1"
letter: "o"
url: "/docs/linux/man/1-offpunk/"
description: "offpunk – command line gemini client"
---

<p><code>offpunk</code> – command line gemini client</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>offpunk</code></td> <td>[<code>--bookmarks</code>] [<code>--config-file</code> <var>FILE</var>] [<code>--command</code> <var>COMMAND</var>] [<code>--sync</code>] [<code>--assume-yes</code>] [<code>--disable-http</code>] [<code>--fetch-later</code>] [<code>--depth</code> <var>DEPTH</var>] [<code>--images-mode</code> <var>IMAGES_MODE</var>] [<code>--cache-validity</code> <var>CACHE_VALIDITY</var>] [<var>URL ...</var>]</td> </tr>
</table><table> <tr> <td><code>offpunk</code></td> <td><code>-h</code> | <code>--help</code></td> </tr>
</table><table> <tr> <td><code>offpunk</code></td> <td><code>--version</code></td> </tr>
</table><table> <tr> <td><code>offpunk</code></td> <td><code>--features</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Offpunk is a command-line browser and feed reader dedicated to browsing the Web, Gemini, Gopher and Spartan. Thanks to its permanent cache, it is optimised to be used offline with rare connections but works as well when connected.</p>
<p>Offpunk is optimised for reading and supports readability mode, displaying pictures, subscribing to pages or RSS feeds, managing complex lists of bookmarks. Its integrated help and easy commands make it a perfect tool for command-line novices while power-users will be amazed by its shell integration.</p> <h3>Positional arguments</h3> <dl> 
<dt>URL</dt> 
<dd>start with this URL</dd>
</dl> <h3>Keyword arguments</h3> <dl> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Show a help message and exit</dd> 
<dt><code>--bookmarks</code></dt> 
<dd>start with your list of bookmarks</dd> 
<dt><code>--config-file</code> <var>FILE</var></dt> 
<dd>use this particular config file instead of default</dd> 
<dt><code>--command</code> <var>COMMAND</var></dt> 
<dd>launch this or those command(s) after startup (including config file).</dd> 
<dt><code>--sync</code></dt> 
<dd>run non-interactively to build cache by exploring bookmarks</dd> 
<dt><code>--assume-yes</code></dt> 
<dd>assume-yes when asked questions about certificates/redirections during sync (lower security)</dd> 
<dt><code>--disable-http</code></dt> 
<dd>do not try to get http(s) links (but already cached will be displayed)</dd> 
<dt><code>--fetch-later</code></dt> 
<dd>run non-interactively with an URL as argument to fetch it later</dd> 
<dt><code>--depth</code> <var>DEPTH</var></dt> 
<dd>depth of the cache to build. Default is 1. More is crazy. Use at your own risks!</dd> 
<dt><code>--images-mode</code> <var>IMAGES_MODE</var></dt> 
<dd>the mode to use to choose which images to download in a HTML page. one of (None, readable, full). Warning: full will slowdown your sync.</dd> 
<dt><code>--cache-validity</code> <var>CACHE_VALIDITY</var></dt> 
<dd>duration for which a cache is valid before sync (seconds)</dd> 
<dt><code>--version</code></dt> 
<dd>display version information and quit</dd> 
<dt><code>--features</code></dt> 
<dd>display available features and dependencies then quit</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>offpunk</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>ansicat(1), migrate-offpunk-cache(1), netcache(1), openk(1), <a href="https://offpunk.net/">https://offpunk.net/</a></p> <h2>HISTORY</h2>
<p><code>offpunk</code> is a fork of the original AV-98 by Solderpunk and was originally called AV-98-offline as an experimental branch.</p> <h2>AUTHORS</h2>
<p>Lionel Dricot (Ploum) &lt;<a href="mailto:offpunk2">offpunk2</a> <a href="mailto:at">at</a> <a href="mailto:ploum.eu">ploum.eu</a>&gt;</p>
