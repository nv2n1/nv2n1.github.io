---
title: "deb-check-file-conflicts(1)"
name: "deb-check-file-conflicts"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deb-check-file-conflicts/"
description: "deb-check-file-conflicts – check for missing Breaks/Replaces in Debian packages"
---

<p>deb-check-file-conflicts – check for missing Breaks/Replaces in Debian packages</p>
 <h2>SYNOPSIS</h2>
<pre><code>deb-check-file-conflicts [--debug] [--changes-file=FILE] [-o OUTPUT] [--output=OUTPUT]</code></pre><h2>DESCRIPTION</h2>
<p><b>deb-check-file-conflicts</b> checks produced binary packages for conflicting files against packages that are not declared with Breaks and Replaces relationships.</p>
<p>The tool helps identify potential upgrade issues where files from one package might conflict with files from other packages during installation.</p>
<p>Note that the results depend on what apt repositories are enabled. If you want to prevent upgrade issues across Debian releases, you need to have both unstable and the previous release repositories enabled in the apt sources configuration.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--debug</b></dt> 
<dd>Enable debug output</dd> 
<dt><b>--changes-file=<i>FILE</i></b></dt> 
<dd>Specify the changes file to check (defaults to CHANGES_FILE environment variable)</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>Write output to FILE (defaults to $EXPORT_DIR/missing_breaks_replaces.xml or ./missing_breaks_replaces.xml)  </dd>
</dl> <h2>OUTPUT</h2>
<p>The tool generates a JUnit XML format report containing test results for each binary package checked. Each test case indicates whether missing Breaks/Replaces relationships were found.</p>
 <h2>EXAMPLES</h2>
<pre># Check a changes file for missing relationships:
$ deb-check-file-conflicts --changes-file foo_1.0-1_amd64.changes
# Write results to a specific output file:
$ deb-check-file-conflicts -o results.xml --changes-file foo_1.0-1_amd64.changes
</pre>
 <h2>AUTHOR</h2>
<p><b>deb-check-file-conflicts</b> and this manual page were written by Maximiliano Curia &lt;maxy@gnuservers.com.ar&gt;.</p>
<p>Both are released under the GNU General Public License, version 2 or later.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1), <b><a href="/docs/linux/man/1-apt-file/">apt-file</a></b>(1)</p>
