---
title: "sane-lexmark_x2600(5)"
name: "sane-lexmark_x2600"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-lexmark_x2600/"
description: "sane-lexmark_x2600 – SANE backend for Lexmark X2600 Series scanners"
---

<p>sane-lexmark_x2600 – SANE backend for Lexmark X2600 Series scanners</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-lexmark</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to the scanner part of Lexmark X2600 AIOs.</p>
<p>The scanners that should work with this backend are:</p>
 <pre>   Vendor Model           status
----------------------  -----------
  Lexmark X2670           good</pre> <p>The options the backend supports can either be selected through command line options to programs like <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1) or through GUI elements in <b>xscanimage</b>(1) , <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1). or <b><a href="/docs/linux/man/1-simple-scan/">simple-scan</a></b>(1). <br/> If you notice any strange behavior, please report to the backend maintainer or to the SANE mailing list.</p>
 <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-lexmark_x2600.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-lexmark_x2600.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEBUG_LEXMARK_X2600</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. E.g., a value of 255 requests all debug output to be printed. Smaller levels reduce verbosity.  </dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>The backend was originally written by Benoit Juin.</dt> 
<dd>&lt;<i>benoit.juin@gmail.com</i>&gt;  </dd>
</dl> <h2>CREDITS</h2>
<dl> 
<dt>Many thanks go to:</dt> 
<dd>@skelband aka Ralph Little who help me to dive in the sane-backencode and reviewed the sources.</dd>
</dl>
