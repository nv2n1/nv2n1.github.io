---

title: "rredtool(1)"
name: "rredtool"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rredtool/"
description: "rredtool – merge or apply a very restricted subset of ed patches"
---

<p>rredtool – merge or apply a very restricted subset of ed patches</p> <h2>SYNOPSIS</h2>
<p>rredtool --help</p><p>rredtool [ options ] --merge patches...</p><p>rredtool [ options ] --patch file-to-patch patches...</p><p>rredtool directory newfile oldfile mode</p><h2>DESCRIPTION</h2>
<p>rredtool is a tool to handle a subset of ed patches in a safe way. It is especially targeted at ed patches as used in Packages.diff and Sources.diff. Is also has a mode supposed to be called from reprepro as Index Hook to generate and update a <b>Packages.diff/Index</b> file.</p> <h2>MODI</h2>
<p>One of the following has to be given, so that rredtool know that to do.</p>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the version of this tool (or rather the version of reprepro which it is coming with).</dd> 
<dt><b>--help</b></dt> 
<dd>Print a short overview of the modi.</dd> 
<dt><b>--patch</b></dt> 
<dd>The first argument of rredtool is the file to patch, the other arguments are ed patches to apply on this one.</dd> 
<dt><b>--merge</b></dt> 
<dd>The arguments are treated as ed patches, which are merged into a single one.</dd> 
<dt><b>--reprepro-hook</b> (or no other mode flag)</dt> 
<dd>Act as reprepro index hook to manage a <b>Packages.diff/index</b> file. That means it expects to get exactly 4 arguments and writes the names of files to place into filedescriptor 3. <p>If neither --patch nor --merge is given, this mode is used, so you can just put</p> <p> <br/> <b>DebIndices: Packages Release . .gz /usr/bin/rredtool</b></p> <p>into reprepro's <b>conf/distributions</b> file to have a Packages.diff directory generated. (Note that you have to generate an uncompressed file (the single dot). You will need to have patch, gzip and gunzip available in your path.)</p>  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--debug</b></dt> 
<dd>Print intermediate results or other details that might be interesting when trying to track down bugs in rredtool but not intresting otherwise.</dd> 
<dt><b>--max-patch-count=<i>count</i></b></dt> 
<dd>When generating a <i>Packages</i><b>.diff/Index</b> file, put at most <i>count</i> patches in it (not counting possible apt workaround patches).</dd> 
<dt><b>-o</b>|<b>--output</b></dt> 
<dd>Not yet implemented.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>TMPDIR</b>, <b>TEMPDIR</b></dt> 
<dd>temporary files are created in $<i>TEMPDIR</i> if set, otherwise in $<i>TMPDIR</i> if set, otherwise in <b>/tmp/</b>.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs or wishlist requests the Debian BTS (e.g. by using <b>reportbug reperepro</b>) or directly to &lt;brlink@debian.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009 Bernhard R. Link <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
