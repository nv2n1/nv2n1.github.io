---

title: "cupstestppd(1)"
name: "cupstestppd"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cupstestppd/"
description: "cupstestppd – test conformance of ppd files (deprecated)"
---

<p>cupstestppd – test conformance of ppd files (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>cupstestppd [ -I category ] [ -R
    rootdir ] [ -W category ] [ -q ] [ -r ] [
    -v[v] ] filename.ppd[.gz] [ ...
    filename.ppd[.gz] ]
  
  cupstestppd [ -R rootdir ] [ -W category ]
    [ -q ] [ -r ] [ -v[v] ] -</code></pre><h2>DESCRIPTION</h2>
<p><b>cupstestppd</b> tests the conformance of PPD files to the Adobe PostScript Printer Description file format specification version 4.3. It can also be used to list the supported options and available fonts in a PPD file. The results of testing and any other output are sent to the standard output.</p>
<p>The first form of <b>cupstestppd</b> tests one or more PPD files on the command-line. The second form tests the PPD file provided on the standard input.</p> <h2>OPTIONS</h2>
<p><b>cupstestppd</b> supports the following options:</p>
<dl> 
<dt><b>-I filename</b></dt> 
<dd>Ignores all PCFileName warnings.</dd> 
<dt><b>-I filters</b></dt> 
<dd>Ignores all filter errors.</dd> 
<dt><b>-I profiles</b></dt> 
<dd>Ignores all profile errors.</dd> 
<dt><b>-R </b><i>rootdir</i></dt> 
<dd>Specifies an alternate root directory for the filter, pre-filter, and other support file checks.</dd> 
<dt><b>-W constraints</b></dt> 
<dd>Report all UIConstraint errors as warnings.</dd> 
<dt><b>-W defaults</b></dt> 
<dd>Except for size-related options, report all default option errors as warnings.</dd> 
<dt><b>-W filters</b></dt> 
<dd>Report all filter errors as warnings.</dd> 
<dt><b>-W profiles</b></dt> 
<dd>Report all profile errors as warnings.</dd> 
<dt><b>-W sizes</b></dt> 
<dd>Report all media size errors as warnings.</dd> 
<dt><b>-W translations</b></dt> 
<dd>Report all translation errors as warnings.</dd> 
<dt><b>-W all</b></dt> 
<dd>Report all of the previous errors as warnings.</dd> 
<dt><b>-W none</b></dt> 
<dd>Report all of the previous errors as errors.</dd> 
<dt><b>-q</b></dt> 
<dd>Specifies that no information should be displayed.</dd> 
<dt><b>-r</b></dt> 
<dd>Relaxes the PPD conformance requirements so that common whitespace, control character, and formatting problems are not treated as hard errors.</dd> 
<dt><b>-v</b></dt> 
<dd>Specifies that detailed conformance testing results should be displayed rather than the concise PASS/FAIL/ERROR status.</dd> 
<dt><b>-vv</b></dt> 
<dd>Specifies that all information in the PPD file should be displayed in addition to the detailed conformance testing results.</dd>
</dl>
<p>The <i>-q</i>, <i>-v</i>, and <i>-vv</i> options are mutually exclusive.</p> <h2>EXIT STATUS</h2>
<p><b>cupstestppd</b> returns zero on success and non-zero on error. The error codes are as follows:</p>
<dl> 
<dt>1</dt> 
<dd>Bad command-line arguments or missing PPD filename.</dd> 
<dt>2</dt> 
<dd>Unable to open or read PPD file.</dd> 
<dt>3</dt> 
<dd>The PPD file contains format errors that cannot be skipped.</dd> 
<dt>4</dt> 
<dd>The PPD file does not conform to the Adobe PPD specification.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command will test all PPD files under the current directory and print the names of each file that does not conform:</p>
<pre>    find . -name \*.ppd \! -exec cupstestppd -q '{}' \; -print
</pre>
<p>The next command tests all PPD files under the current directory and print detailed conformance testing results for the files that do not conform:</p>
<pre>    find . -name \*.ppd \! -exec cupstestppd -q '{}' \; \
        -exec cupstestppd -v '{}' \;</pre> <h2>NOTES</h2>
<p>PPD files are deprecated and will no longer be supported in a future feature release of CUPS. Printers that do not support IPP can be supported using applications such as <b><a href="/docs/linux/man/1-ippeveprinter/">ippeveprinter</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lpadmin/">lpadmin</a></b>(8), CUPS Online Help (http://localhost:631/help), Adobe PostScript Printer Description File Format Specification, Version 4.3.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>
