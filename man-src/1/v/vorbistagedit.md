---
title: "vorbistagedit(1)"
name: "vorbistagedit"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vorbistagedit/"
description: "vorbistagedit – allows batch editing of vorbis comments with an editor"
---

<p>vorbistagedit – allows batch editing of vorbis comments with an editor</p>
 <h2>SYNOPSIS</h2>
<p>vorbistagedit file1 [file2 [file3 ...]]</p><p>vorbistagedit [--version|-V|-v]</p><p>vorbistagedit [--help|-h]</p><h2>DESCRIPTION</h2>
<p><b>vorbistagedit</b> allows batch editing of vorbis comments with an editor. If more than one OGG Vorbis file is specified, <b>vorbistagedit</b> opens a unique editor for all files given. The supported file extensions for <b>vorbistagedit</b> are .oga, .ogg, .ogv, .ogx, and .spx.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v, -V, --version </b></dt> 
<dd>Show the version of <b>vorbistagedit</b>.   </dd> 
<dt><b>-h, --help </b></dt> 
<dd>Show a short help message.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-vorbiscomment/">vorbiscomment</a></i>(1), <i><a href="/docs/linux/man/1-ogginfo/">ogginfo</a></i>(1)</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>EDITOR</b></dt> 
<dd>Defines the default editor. If it's not defined, then <i><a href="/docs/linux/man/1-sensible-editor/">sensible-editor</a></i>(1) is used.  </dd>
</dl> <h2>AUTHOR</h2>
<p><b>vorbistagedit</b> was written by Martin F. Krafft &lt;vorbistagedit@pobox.madduck.net&gt;.</p>

<p>This manual page was written by Francois Wendling &lt;frwendling@free.fr&gt; for the Debian project (but may be used by others).</p>
