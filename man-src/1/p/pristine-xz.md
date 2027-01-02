---
title: "pristine-xz(1)"
name: "pristine-xz"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pristine-xz/"
description: "pristine-xz – regenerate pristine xz files"
---

<p>pristine-xz – regenerate pristine xz files</p> <h2>SYNOPSIS</h2>
<p>pristine-xz [OPTIONS] gendelta file.xz delta</p><p>pristine-xz [OPTIONS] genxz delta file</p><h2>DESCRIPTION</h2>
<p>This is a complement to the <b>pristine-tar</b>(1) command. Normally you don't need to run it by hand, since pristine-tar calls it as necessary to handle .tar.xz files.</p>
<p>pristine-xz gendelta takes the specified <i>xz</i> file, and generates a small binary <i>delta</i> file that can later be used by pristine-xz genxz to recreate the original file.</p>
<p>pristine-xz genxz takes the specified <i>delta</i> file, and compresses the specified input <i>file</i> (which must be identical to the contents of the original xz file). The resulting file will be identical to the original gz file used to create the delta.</p>
<p>The approach used to regenerate the original xz file is to figure out how it was produced -- what compression level was used, etc. Currently support is poor for xz files produced with unusual compression options.</p>
<p>If the delta filename is &quot;-&quot;, pristine-xz reads or writes it to stdio.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-v</dt> 
<dd>Verbose mode, show each command that is run.</dd> 
<dt>-d</dt> 
<dd>Debug mode.</dd> 
<dt>-k</dt> 
<dd>Don't clean up the temporary directory on exit.</dd> 
<dt>-t</dt> 
<dd>Try harder to determine how to generate deltas of difficult xz files.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>TMPDIR</b></dt> 
<dd>Specifies a location to place temporary files, other than the default.</dd>
</dl> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;, Faidon Liambotis &lt;paravoid@debian.org&gt;, Cyril Brulebois &lt;cyril.brulebois@enst-bretagne.fr&gt;</p>
<p>Licensed under the GPL, version 2.</p>
