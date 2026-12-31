---

title: "toc2cue(1)"
name: "toc2cue"
section: "1"
letter: "t"
url: "/docs/linux/man/1-toc2cue/"
description: "toc2cue – converts a TOC files of cdrdao(1) into a .cue file"
---

<p>toc2cue – converts a TOC files of <i><a href="/docs/linux/man/1-cdrdao/">cdrdao</a>(1)</i> into a .cue file</p>
 <h2>SYNOPSIS</h2>
<p>toc2cue [-v verbosity_level] input_toc_file output_cue_file</p><p>toc2cue [-V]</p><h2>DESCRIPTION</h2>
<p><b>toc2cue</b> converts a TOC file of <i><a href="/docs/linux/man/1-cdrdao/">cdrdao</a>(1)</i> into a .cue file.</p>
<p>Please note that the resulting cue file is only valid if the toc-file was created with <i><a href="/docs/linux/man/1-cdrdao/">cdrdao</a>(1)</i> using the commands 'read-toc' or 'read-cd'. For manually created or edited toc-files the cue file may not be correct. This program just checks for the most obvious toc-file features that cannot be converted to a cue file. Furthermore, if the toc-file contains audio tracks the byte order of the image file will be wrong. This will result in static noise when the cue file is used for recording (even with <i><a href="/docs/linux/man/1-cdrdao/">cdrdao</a>(1)</i> itself).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v </b><i>verbosity_level</i></dt> 
<dd>Sets the verbosity level to use, can be a integer between 1 and 3. By default, only fatal errors are displayed. A verbosity level of 1 shows warnings, 2 warnings and errors, 3 warnings, errors and internal errors.</dd> 
<dt><b>-V</b></dt> 
<dd>Prints the version of toc2cue.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-cdrdao/">cdrdao</a>(1)</i></p>
 <h2>AUTHOR</h2>
<p><b>toc2cue</b> was written by Andreas Mueller &lt;andreas@daneb.de&gt; and is part of <i><a href="/docs/linux/man/1-cdrdao/">cdrdao</a>(1).</i></p>
<p>This manual page was written by Francois Wendling &lt;frwendling@free.fr&gt; and revised by Daniel Baumann &lt;daniel@debian.org&gt;, for the Debian project (but may be used by others).</p>
