---

title: "zipmerge(1)"
name: "zipmerge"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zipmerge/"
description: "zipmerge – merge zip archives"
---

<p><code>zipmerge</code> – merge zip archives</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zipmerge</code></td> <td>[<code>-DhIiSsV</code>] <var>target-zip</var> <var>source-zip</var> [<var>source-zip ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>zipmerge</code> copies files from the source zip archives <var>source-zip</var> to the target zip archive <var>target-zip</var>. By default, files in the source zip archives overwrite existing files of the same name in the target zip archive. By default, compressed files in the source archive are copied directly without recompression, uncompressed files are compressed using the default compression algorithm.</p>
<p>Supported options:</p>
<dl> 
<dt><code>-D</code></dt> 
<dd>Ignore directory components in file name comparisons. This option is slow for archives with many files.</dd> 
<dt><code>-h</code></dt> 
<dd>Display a short help message and exit.</dd> 
<dt><code>-I</code></dt> 
<dd>Ignore case in file name comparisons This option is slow for archives with many files.</dd> 
<dt><code>-i</code></dt> 
<dd>Ask before overwriting files. See also <code>-s</code>.</dd> 
<dt><code>-k</code></dt> 
<dd>Do not compress files that were uncompressed in <var>source-zip</var>, otherwise they are compressed with the default compression method.</dd> 
<dt><code>-S</code></dt> 
<dd>Do not overwrite files that have the same name, size, and CRC32 in both the source and target archives.</dd> 
<dt><code>-s</code></dt> 
<dd>When <code>-i</code> is given, do not ask before overwriting files that have the same name, size, and CRC32.</dd> 
<dt><code>-V</code></dt> 
<dd>Display version information and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><code>zipmerge</code> exits 0 on success and &gt;1 if an error occurred.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-zipcmp/">zipcmp</a>(1), ziptool(1), libzip(3)</p> <h2>HISTORY</h2>
<p><code>zipmerge</code> was added in libzip 0.6.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p> <h2>CAVEATS</h2>
<p><code>zipmerge</code> uses one open file descriptor per zip archive. If you need to merge a lot of zip archives, check your shell's file descriptor ulimit and either increase it or run <code>zipmerge</code> multiple times with e.g. 1000 source zip archives each time.</p>
