---

title: "anxgrep(1)"
name: "anxgrep"
section: "1"
letter: "a"
url: "/docs/linux/man/1-anxgrep/"
description: "anxgrep — Search for PATTERN in each annodex FILE or standard input."
---

<p> anxgrep &#8212; Search for PATTERN in each annodex FILE or standard input.<br/>
&nbsp;</p>
<h2>SYNOPSIS</h2>
<p> <code>anxgrep</code> [-E | --extended-regexp ] [-G | --basic-regexp ] [-i | --ignore-case ] [-v | --invert-match ] [-o <code>filename</code> | --output <code>filename</code> ] [--label <code>LABEL</code> ] [-q | --quiet | --silent ] [-L | --files-without-match ] [-l | --files-with-matches ] [-c | --count ] [-h | --help ] [--version ] filename</p>
<h2>Description</h2>
<p> <code>anxgrep</code> searches the CMML tracks of Annodex FILEs (or standard input if no files are named, or the file name &#8211; is given) for elements containing a match to the given PATTERN. By default, <code>anxgrep</code> prints the matching elements.<br/>
&nbsp;</p>
<h2>Options</h2>
<p> <code>anxgrep</code> accepts the following options:<br/>
&nbsp;</p>
<h3>Regexp selection and interpretation</h3>
<dl>
<dt>-E, --extended-regexp</dt>
<dd> PATTERN is an extended regular expression</dd>
<dt>-G, --basic-regexp</dt>
<dd> PATTERN is a basic regular expression</dd>
<dt>-i, --ignore-case</dt>
<dd> Ignore case distinctions</dd>
<dt>-v, --invert-match</dt>
<dd> Select non-matching elements</dd></dl>
<h3>CMML options</h3>
<dl>
<dt>--head</dt>
<dd> Search only the CMML head element of each file (ignore clips)</dd>
<dt>--meta</dt>
<dd> Search only meta elements (ignore clip descriptions)</dd></dl>
<h3>Output options</h3>
<dl>
<dt>-o <code>filename</code>, --output <code>filename</code></dt>
<dd> Write output to the specified <code>filename</code> instead of printing it to standard output.</dd>
<dt>--label <code>LABEL</code></dt>
<dd> Print <code>LABEL</code> as the filename for standard input.</dd>
<dt>-q, --quiet, --silent</dt>
<dd> Suppress all normal output</dd>
<dt>-L, --files-without-match</dt>
<dd> Only print FILE names containing no match</dd>
<dt>-l, --files-with-matches</dt>
<dd> Only print FILE names containing matches</dd>
<dt>-c, --count</dt>
<dd> Only print a count of matching lines per FILE</dd></dl>
<h3>Miscellaneous options</h3>
<dl>
<dt>-h, --help</dt>
<dd> Display usage information and exit.</dd>
<dt>--version</dt>
<dd> Output version information and exit.</dd></dl>
<h2>AUTHOR</h2>
<p> Conrad Parker March 2, 2005;</p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2005 CSIRO Australia<br/>
&nbsp;</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-grep/">grep</a></code><code>(1)</code> <code><a href="/docs/linux/man/1-anxrip/">anxrip</a></code><code>(1)</code> </p>
<p> More information is available at <i>Annodex.net (link to URL <a rel="nofollow" href="http://www.annodex.net/)">http://www.annodex.net/)</a> </i> </p>
