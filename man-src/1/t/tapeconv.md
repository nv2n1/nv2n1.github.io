---

title: "tapeconv(1)"
name: "tapeconv"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tapeconv/"
description: "tapeconv – Sinclair ZX Spectrum tape file converter"
---

<p>tapeconv – Sinclair ZX Spectrum tape file converter</p> <h2>SYNOPSIS</h2>
<pre><code>tapeconv [ -a archive info TZX ] [ -b ] [ -s SCR loading screen ] [ -i JPG or GIF inlay image ] infile outfile</code></pre><h2>DESCRIPTION</h2>
<p>tapeconv converts between ZX Spectrum tape images.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-a <i>archive info TZX</i></dt> 
<dd>causes the TZX supplied to be scanned for a Archive Info block containing author, year of release etc. information about the file and then added to the output TZX.</dd> 
<dt>[ -b ]</dt> 
<dd>causes the output TZX to be stripped of any concatenation blocks that get created when appending TZX files.</dd> 
<dt>[ -s <i>SCR loading screen</i> ]</dt> 
<dd>causes the supplied .scr format file to be attached to the TZX as a Custom Info block marked as a loading screen.</dd> 
<dt>[ -i <i>JPG or GIF inlay image</i> ]</dt> 
<dd>causes the supplied .gif or .jpg format file to be attached to the TZX as a Custom Info block marked as a cassette inlay.</dd> 
<dt>-h, --help</dt> 
<dd>give brief usage help, listing available options.</dd> 
<dt>-V, --version</dt> 
<dd>output version information.</dd> 
<dt><i>infile</i></dt> 
<dd>specifies the tape file to be converted. This file can be in any of the tape formats supported by <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3).</dd> 
<dt><i>outfile</i></dt> 
<dd>specifies the output tape file. The format will be determined by the file extension and can be in any of the formats <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3) supports for output.</dd>
</dl> <h2>BUGS</h2>
<p>None known.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-fuse/">fuse</a></i>(1), <i><a href="/docs/linux/man/1-fuse-utils/">fuse-utils</a></i>(1), <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3), <i><a href="/docs/linux/man/1-listbasic/">listbasic</a></i>(1), <i>tape2pulses</i>(1) <i><a href="/docs/linux/man/1-tape2wav/">tape2wav</a></i>(1) <i><a href="/docs/linux/man/1-tzxlist/">tzxlist</a></i>(1)</p>
<p>The comp.sys.sinclair Spectrum FAQ, at <br/> <i>http://www.worldofspectrum.org/faq/index.html</i>.</p> <h2>AUTHOR</h2>
<p>Philip Kendall (philip-fuse@shadowmagic.org.uk).</p>
