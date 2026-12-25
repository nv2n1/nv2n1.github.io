---
title: "cups-deviced(8)"
name: "cups-deviced"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cups-deviced/"
description: "cupsd-helper – cupsd helper programs (deprecated)"
---

<p>cupsd-helper – cupsd helper programs (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>cups-deviced request-id limit user-id
    options
  
  cups-driverd cat ppd-name
  
  cups-driverd list request_id limit options
  
  cups-exec sandbox-profile [ -g group-id ] [
    -n nice-value ] [ -u user-id ]
    /path/to/program argv0 ... argvN</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cupsd-helper</b> programs perform long-running operations on behalf of the scheduler, <b><a href="/docs/linux/man/8-cupsd/">cupsd</a></b>(8). The <b>cups-deviced</b> helper program runs each CUPS <b><a href="/docs/linux/man/7-backend/">backend</a></b>(7) with no arguments in order to discover the available printers.</p>
<p>The <b>cups-driverd</b> helper program lists all available printer drivers, a subset of &quot;matching&quot; printer drivers, or a copy of a specific driver PPD file.</p>
<p>The <b>cups-exec</b> helper program runs backends, filters, and other programs. On macOS these programs are run in a secure sandbox.</p> <h2>FILES</h2>
<p>The <b>cups-driverd</b> program looks for PPD and driver information files in the following directories:</p>
<pre>    <i>/Library/Printers</i>
    <i>/opt/share/ppd</i>
    <i>/System/Library/Printers</i>
    <i>/usr/local/share/ppd</i>
    <i>/usr/share/cups/drv</i>
    <i>/usr/share/cups/model</i>
    <i>/usr/share/ppd</i></pre>
<p>PPD files can be compressed using the <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1) program or placed in compressed <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1) archives to further reduce their size.</p>
<p>Driver information files must conform to the format defined in <b><a href="/docs/linux/man/5-ppdcfile/">ppdcfile</a></b>(5).</p> <h2>NOTES</h2>
<p>CUPS printer drivers, backends, and PPD files are deprecated and will no longer be supported in a future feature release of CUPS. Printers that do not support IPP can be supported using applications such as <b><a href="/docs/linux/man/1-ippeveprinter/">ippeveprinter</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-backend/">backend</a></b>(7), <b><a href="/docs/linux/man/1-cups/">cups</a></b>(1), <b><a href="/docs/linux/man/8-cupsd/">cupsd</a></b>(8), <b>cupsd.conf</b>(5), <b><a href="/docs/linux/man/7-filter/">filter</a></b>(7), <b><a href="/docs/linux/man/5-ppdcfile/">ppdcfile</a></b>(5), CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>
