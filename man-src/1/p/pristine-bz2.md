---
title: "pristine-bz2(1)"
name: "pristine-bz2"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pristine-bz2/"
description: "pristine-bz2 – regenerate pristine bz2 files"
---

<p>pristine-bz2 – regenerate pristine bz2 files</p> <h2>SYNOPSIS</h2>
<p>pristine-bz2 [OPTIONS] gendelta file.bz2 delta</p><p>pristine-bz2 [OPTIONS] genbz2 delta file</p><h2>DESCRIPTION</h2>
<p>This is a complement to the <b>pristine-tar</b>(1) command. Normally you don't need to run it by hand, since pristine-tar calls it as necessary to handle .tar.bz2 files.</p>
<p>pristine-bz2 gendelta takes the specified <i>bz2</i> file, and generates a small binary <i>delta</i> file that can later be used by pristine-bz2 genbz2 to recreate the original file.</p>
<p>pristine-bz2 genbz2 takes the specified <i>delta</i> file, and compresses the specified input <i>file</i> (which must be identical to the contents of the original bz2 file). The resulting file will be identical to the original gz file used to create the delta.</p>
<p>The approach used to regenerate the original bz2 file is to figure out how it was produced -- what compression level was used, whether it was built with <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1) or with <b><a href="/docs/linux/man/1-pbzip2/">pbzip2</a></b>(1).</p>
<p>Note that other tools exist, like bzip2smp or dbzip2, but they are said to be bit-identical with bzip2. Anyway, bzip2 looks like the most widespread implementation, so it's hard to find bzip2 files that make pristine-bz2 fail. Please report!</p>
<p>The deprecated bzip1 compression method hasn't been implemented.</p>
<p>If the delta filename is &quot;-&quot;, pristine-bz2 reads or writes it to stdio.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-v</dt> 
<dd>Verbose mode, show each command that is run.</dd> 
<dt>-d</dt> 
<dd>Debug mode.</dd> 
<dt>-k</dt> 
<dd>Don't clean up the temporary directory on exit.</dd> 
<dt>-t</dt> 
<dd>Try harder to determine how to generate deltas of difficult bz2 files.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>TMPDIR</b></dt> 
<dd>Specifies a location to place temporary files, other than the default.</dd>
</dl> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;, Faidon Liambotis &lt;paravoid@debian.org&gt;, Cyril Brulebois &lt;cyril.brulebois@enst-bretagne.fr&gt;</p>
<p>Licensed under the GPL, version 2.</p>
