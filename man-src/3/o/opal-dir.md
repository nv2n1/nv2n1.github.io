---
title: "OpaL::dir(3)"
name: "opal-dir"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opal-dir/"
description: "OpaL::dir – Perl extension for directory access."
---

<p>OpaL::dir – Perl extension for directory access.</p> <h2>SYNOPSIS</h2>
<pre><code>  use OpaL::dir qw(getdirlist);
  @list = getdirlist($directory);</code></pre><h2>DESCRIPTION</h2>
<p>OpaL::dir is a module for directory access in a bit more advanced manner than the ordinary perl module for directory access.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>getdirlist</b></dt> 
<dd>Returns a list containing all files in the directory you have specified. It will look for all files recursivly. <p>It will also exclude all CVS/* files, &quot;.&quot; and &quot;..&quot; directories.</p> <p>USAGE: <br/> @list = &quot;getdirlist&quot;($directoryname);</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Ola Lundqvist &lt;ola@inguza.com&gt;</p> <h2>REQUIRES</h2>
<p>This package requires OpaL::action so you have to make sure that that perl module is installed.</p> <h2>SEE ALSO</h2>
<p>OpaL::action</p>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
