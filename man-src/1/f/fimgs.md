---
title: "fimgs(1)"
name: "fimgs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fimgs/"
description: "fimgs – poor man's [http://]PostScript/pdf/dvi/cbr/rar/cbz/zip viewer based on fim"
---

<p>fimgs – poor man's [http://]PostScript/pdf/dvi/cbr/rar/cbz/zip viewer based on fim</p> <h2>SYNOPSIS</h2>
<pre><code>fimgs [ {fimgs-options} ] file [-- [{fim-options}]]</code></pre><h2>DESCRIPTION</h2>
<p><b>fimgs</b> is a wrapper script which takes a PostScript or pdf or .cbr or .rar or .cbz or .zip or .dvi or any of the above prefixed with http:// or https:// or ssh: as input, renders the pages using ghostscript into a temporary directory and finally calls <b> fim</b> to display them.</p>
<p>In case of compressed archives (in ZIP or RAR formats), the images are decompressed into a directory and displayed using <b> fim</b>. In this case, only images contained in the archive will be displayed (no nested archives or pdf's or ps's or dvi's).</p>
<p>The temporary directory name will be of the form $TMPDIR/fbps-$$. If the $TMPDIR environment variable is unset, /dev/shm and /var/tmp will be checked for existence and permissions. The $$ above is the script process ID. The script deletes the temporary directory when <b> fim</b> terminates.</p>
<p>In order to uncompress RAR archives, fimgs will use 'unrar-nonfree' or 'rar' or 'unrar-free'.</p>
<p>In order to uncompress ZIP archives, fimgs will use 'zip'.</p>
<p>In order to uncompress BZ2 files, 'bunzip2' will be used, if present.</p>
<p>In order to uncompress TAR.GZ or TAR.BZ2 or TAR.XZ archives, fimgs will use 'tar'.</p>
<p>In order to fetch http:// or https:// prefixed URLS, 'wget' will be used, if present.</p>
<p>In order to fetch ssh: prefixed host:path locations, 'scp' will be used.</p>
<p>In case of a CBZ, CBR, PDF, PS, or DVI file, will invoke <b> fim</b> with '--autotop --autowidth'.</p>
 <h2>OPTIONS</h2>
<p>To pass through options to <b> fim</b>, you may specify them after &quot;--&quot;.</p>
<p>Default options are '--autozoom'.</p>
<p><b>-r {resolution}</b> Specify resolution for the 'gs' -r option (e.g.: 96x96; default 120x120).</p>
<dl> 
<dt><b>-m</b></dt> 
<dd>Dump a man page for fimgs.</dd> 
<dt><b>-p {password}</b></dt> 
<dd>Specify password for the 'gs' -p (password) option.</dd> 
<dt><b>-h</b></dt> 
<dd>Will display a help message.</dd>
</dl> <h2>SEE ALSO</h2>
<p>fim(1), fimrc(1), <a href="/docs/linux/man/1-gs/">gs</a>(1), <a href="/docs/linux/man/1-fbi/">fbi</a>(1), <a href="/docs/linux/man/1-fbgs/">fbgs</a>(1), <a href="/docs/linux/man/1-bash/">bash</a>(1) ,<a href="/docs/linux/man/1-zip/">zip</a>(1), rar(1), rar-free(1), unrar-free(1), <a href="/docs/linux/man/1-tar/">tar</a>(1), <a href="/docs/linux/man/1-gzip/">gzip</a>(1)</p> <h2>AUTHOR</h2>
<p>Michele Martone &lt;dezperado _ GUESS _ autistici.org&gt;.</p>
