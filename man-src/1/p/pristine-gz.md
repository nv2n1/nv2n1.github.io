---
title: "pristine-gz(1)"
name: "pristine-gz"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pristine-gz/"
description: "pristine-gz – regenerate pristine gz files"
---

<p>pristine-gz – regenerate pristine gz files</p> <h2>SYNOPSIS</h2>
<p>pristine-gz [OPTIONS] gendelta file.gz delta</p><p>pristine-gz [OPTIONS] gengz delta file</p><h2>DESCRIPTION</h2>
<p>This is a complement to the <b>pristine-tar</b>(1) command. Normally you don't need to run it by hand, since pristine-tar calls it as necessary to handle .tar.gz files.</p>
<p>pristine-gz gendelta takes the specified <i>gz</i> file, and generates a small binary <i>delta</i> file that can later be used by pristine-gz gengz to recreate the original file.</p>
<p>pristine-gz gengz takes the specified <i>delta</i> file, and compresses the specified input <i>file</i> (which must be identical to the contents of the original gz file). The resulting file will be identical to the original gz file used to create the delta.</p>
<p>The approach used to regenerate the original gz file is to figure out how it was produced -- what compression level was used, whether it was built with GNU <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1) or with a library or BSD version, whether the --rsyncable option was used, etc, and to reproduce this build environment when regenerating the gz.</p>
<p>This approach will work for about 99.5% of cases. One example of a case it cannot currently support is a gz file that has been produced by appending together multiple gz files.</p>
<p>For the few where it doesn't work, a binary diff will be included in the delta between the closest regneratable gz file and the original. In the worst case, the diff will include the entire content of the original gz file, resulting in a larger than usual delta. If the delta is much larger than usual, pristine-gz will print a warning.</p>
<p>If the delta filename is &quot;-&quot;, pristine-gz reads or writes it to stdio.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-v</dt> 
 
<dt>--verbose</dt> 
<dd>Verbose mode, show each command that is run.</dd> 
<dt>-d</dt> 
 
<dt>--debug</dt> 
<dd>Debug mode.</dd> 
<dt>-k</dt> 
 
<dt>--keep</dt> 
<dd>Don't clean up the temporary directory on exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>TMPDIR</b></dt> 
<dd>Specifies a location to place temporary files, other than the default.</dd>
</dl> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;, Faidon Liambotis &lt;paravoid@debian.org&gt; Josh Triplett &lt;josh@joshtriplett.org&gt;</p>
<p>Licensed under the GPL, version 2.</p>
