---

title: "nomarch(1)"
name: "nomarch"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nomarch/"
description: "nomarch – extract `.arc' archives"
---

<p>nomarch – extract `.arc' archives</p> <h2>SYNOPSIS</h2>
<pre><code>nomarch [-hlptUv] [archive.arc] [match1 [match2 ... ]]</code></pre><h2>DESCRIPTION</h2>
<p>nomarch lists, extracts, or tests `.arc' archives. (An alternate extension sometimes used was `.ark'; these work too.) This is a <i>very</i> outdated file format which should certainly not be used for anything new, but you may still need an extraction utility, and here it is. :-)</p>
<p>The default action is to extract all files in the specified archive; see <b>OPTIONS</b> below for how to do other things instead.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-h</i></dt> 
<dd>give terse usage help.</dd> 
<dt><i>-l</i></dt> 
<dd>list files in archive. If verbose listings are enabled, it shows the filename, compression method, compressed/uncompressed size, date/time, and CRC; but by default, it just shows the filename, uncompressed size, and date/time.</dd> 
<dt><i>-p</i></dt> 
<dd>extract to standard output, rather than to separate files.</dd> 
<dt><i>-t</i></dt> 
<dd>test files in archive (more precisely, check file CRCs).</dd> 
<dt><i>-U</i></dt> 
<dd>use uppercase filenames; more precisely, preserve original case from archive.</dd> 
<dt><i>-v</i></dt> 
<dd>give verbose output (when used with `<i>-l</i>').</dd> 
<dt><b>archive.arc</b></dt> 
<dd>the archive to operate on.</dd> 
<dt><b>match1</b> etc.</dt> 
<dd>optionally specify which archive members to list/extract/test. Those which match any of these filenames/wildcards are processed. Wildcard operators supported are shell-like `*' and `?', but don't forget to quote arguments which use these (e.g. `<i>nomarch</i> <i>foo.arc '*.bar'</i>').</dd>
</dl> <h2>EXTRACTING MULTIPLE ARCHIVES</h2>
<p>nomarch follows the `unzip'-like practice of working on only one archive per run, with further `filenames' given on the command-line actually specifying files to extract (or whatever). The easiest way to work on multiple files with nomarch is simply to run it multiple times using <i>for</i>; for example:</p>
<p>for i in *.arc; do nomarch $i; done</p>
<p>The above would extract all archives in the current directory.</p> <h2>USING THE PROGRAM FROM EMACS</h2>
<p>Emacs's arc-mode facility lets you work with various kinds of archive file directly from the editor. Making it use nomarch for extracting `.arc' files isn't too hard. Just add the following to your <i>~/.emacs</i> file:</p>
<p>(setq archive-arc-extract '(&quot;nomarch&quot; &quot;-U&quot;))</p> <h2>BUGS</h2>
<p>The CRC used by the format is only 16-bit, so `<i>-t</i>' is a less-than-perfect test.</p>
<p>One compression method, obsolete even by `.arc' standards :-), isn't supported yet. This is partly because I've yet to find a single file which uses it, despite testing an awful lot of files.</p>
<p>Subdirectories in Spark archives are extracted as the `.arc'-format files they really are, which may not be terribly convenient.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-tar/">tar</a></i>(1), <i><a href="/docs/linux/man/1-gzip/">gzip</a></i>(1), <i><a href="/docs/linux/man/1-bzip2/">bzip2</a></i>(1), <i>lbrate</i>(1)</p> <h2>AUTHOR</h2>
<p>Russell Marks (rus@svgalib.org).</p>
