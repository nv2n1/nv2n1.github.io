---

title: "zipcmp(1)"
name: "zipcmp"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zipcmp/"
description: "zipcmp – compare contents of zip archives"
---

<p><code>zipcmp</code> – compare contents of zip archives</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zipcmp</code></td> <td>[<code>-ChipqsTtVv</code>] <var>archive1 archive2</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>zipcmp</code> compares the zip archives or directories <var>archive1</var> and <var>archive2</var> and checks if they contain the same files, comparing their names, uncompressed sizes, and CRCs. File order and compressed size differences are ignored.</p>
<p>Supported options:</p>
<dl> 
<dt><code>-C</code></dt> 
<dd>Check consistency of archives. Results in an error if archive is inconsistent or not valid according to the zip specification.</dd> 
<dt><code>-h</code></dt> 
<dd>Display a short help message and exit.</dd> 
<dt><code>-i</code></dt> 
<dd>Compare names ignoring case distinctions.</dd> 
<dt><code>-p</code></dt> 
<dd>Enable paranoid checks. Compares extra fields, comments, and other meta data. (Automatically disabled if one of the archives is a directory.) These checks are skipped for files where the data differs.</dd> 
<dt><code>-q</code></dt> 
<dd>Quiet mode. Compare <code>-v</code>.</dd> 
<dt><code>-s</code></dt> 
<dd>Print a summary of how many files where added and removed.</dd> 
<dt><code>-T</code></dt> 
<dd>Additionally compare the time stamps of the entries.</dd> 
<dt><code>-t</code></dt> 
<dd>Test zip files by comparing the contents to their checksums.</dd> 
<dt><code>-V</code></dt> 
<dd>Display version information and exit.</dd> 
<dt><code>-v</code></dt> 
<dd>Verbose mode. Print details about differences to stdout. (This is the default.)</dd>
</dl> <h2>EXIT STATUS</h2>
<p><code>zipcmp</code> exits 0 if the two archives contain the same files, 1 if they differ, and &gt;1 if an error occurred.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-zipmerge/">zipmerge</a>(1), ziptool(1), libzip(3)</p> <h2>HISTORY</h2>
<p><code>zipcmp</code> was added in libzip 0.6.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
