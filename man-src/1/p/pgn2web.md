---
title: "pgn2web(1)"
name: "pgn2web"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgn2web/"
description: "pgn2web – program to convert PGN chess files to webpages"
---

<p>pgn2web – program to convert PGN chess files to webpages</p> <h2>SYNOPSIS</h2>
<pre><code>pgn2web [options] pgn-file html-file
p2wgui -- graphical frontend to pgn2web</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the <b>pgn2web</b> and <b>p2wgui</b> commands.</p>
<p><b>pgn2web</b> is a program to generate webpages from &quot;portable game notation&quot; <br/> PGN files, that allow the replaying of chess games within a web <br/> browser. It has a commandline client and a gtk graphical user interface <br/> for convenience. The html output is highly customisable, it is using <br/> javascript and is standards compliant to be working with all major <br/> browsers.</p>
 <h2>OPTIONS</h2>
<p>These programs do follow the usual GNU command line syntax, with short options starting with one dash (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-c yes|no</b></dt> 
<dd>include a link to the pgn2web homepage.</dd> 
<dt><b>-p &lt;piece-set&gt;</b></dt> 
<dd>use the &lt;piece-set&gt; pieceset. Available sets are: adventurer alfonso-x cases condal harlequin kingdom leipzig line lucena magnetic mark marroquin maya mediaeval merida motif</dd> 
<dt><b>-s frameset|linked|individual</b></dt> 
<dd>use the specified layout.</dd> 
<dt>Passing no parameters at all will simply launch the GUI version.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>/usr/share/pgn2web/templates,</b></p> <h2>AUTHOR</h2>
<p>pgn2web was written by William Hoggarth &lt;whoggarth@users.sourceforge.net&gt;.</p>
<p>This manual page was written by Oliver Korff &lt;ok@xynyx.de&gt;, for the Debian project (and may be used by others).</p>
