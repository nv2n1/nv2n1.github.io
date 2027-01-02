---
title: "Imager::ExtUtils(3)"
name: "imager-extutils"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-extutils/"
description: "Imager::ExtUtils – functions handy in writing Imager extensions"
---

<p>Imager::ExtUtils – functions handy in writing Imager extensions</p> <h2>SYNOPSIS</h2>
<pre><code>  # make Imager easier to use with Inline
  # perldoc Imager::Inline
  use Inline with =&gt; 'Imager';</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>base_dir</dt> 
<dd>Returns the base directory where Imager is installed.</dd> 
<dt>inline_config</dt> 
<dd>Implements Imager's Inline::C &quot;with&quot; hook.</dd> 
<dt>includes</dt> 
<dd>Returns -I options suitable for use with ExtUtils::MakeMaker's INC option.</dd> 
<dt>typemap</dt> 
<dd>Returns the full path to Imager's installed typemap.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;</p> <h2>REVISION</h2>
<p>$Revision$</p> <h2>SEE ALSO</h2>
<p>Imager, Imager::API, Imager::Inline, Imager::APIRef.</p>
