---
title: "EBook::Tools::MSReader(3)"
name: "ebook-tools-msreader"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ebook-tools-msreader/"
description: "EBook::Tools::MSReader – Helper code for working with Microsoft Reader (.lit) e-books."
---

<p>EBook::Tools::MSReader – Helper code for working with Microsoft Reader (.lit) e-books.</p> <h2>SYNOPSIS</h2>
<pre><code> use EBook::Tools::MSReader qw(find_convertlit find_convertlit_keys
                               system_convertlit);
 $EBook::Tools::MSReader::convertlit_cmd = '/opt/convertlit/clit';
 $EBook::Tools::MSReader::convertlit_keys = '/opt/convertlit/keys.txt';
 my $convertlit = find_convertlit();
 my $keyfile = find_convertlit_keys();
 system_convertlit(infile =&gt; 'myfile.lit',
                   dir =&gt; 'myfile-unpacked');</code></pre><h2>PROCEDURES</h2>
<p>All procedures are exportable, but none are exported by default.</p> <h3>find_convertlit()</h3>
<p>Attempts to locate the convertlit executable by making a test execution on predicted locations (including just checking PATH) and looking in the EBook::Tools user configuration directory (see &quot;<b>userconfigdir()</b>&quot; in EBook::Tools.</p>
<p>Returns the system command used for a successful invocation, or undef if nothing worked.</p>
<p>This will use package variable $convertlit_cmd as its first guess, and set that variable to the return value as well.</p> <h3>find_convertlit_keys($filename)</h3>
<p>Attempts to locate the convertlit &quot;keys.txt&quot; file by checking predicted filenames, both in the current working directory and in the EBook::Tools user configuration directory (see &quot;<b>userconfigdir()</b>&quot; in EBook::Tools.</p>
<p>If $filename is provided, the file &quot;basename-keys.txt&quot; will also be checked in both locations.</p>
<p>Returns the name of the first file found, or undef if nothing was found.</p>
<p>This will use package variable $convertlit_keys as its first guess, and set that variable to the return value as well.</p> <h3>system_convertlit(%args)</h3>
<p>Runs &quot;convertlit&quot; to extract or downconvert a MS Reader .lit file. The procedures <b>find_convertlit()</b> and <b>find_convertlit_keys()</b> are both called to locate necessary helper files.</p>
<p>Returns the return value from convertlit, or undef if convertlit or the input file could not be found, or neither output file nor directory is specified.</p>
<p><i>Arguments</i></p>
<ul> <li>&quot;infile&quot; <p>The input filename. If not specified or invalid, the procedure croaks.</p> </li> <li>&quot;outfile&quot; <p>The output filename. If this is specified convertlit will perform a downconversion.</p> </li> <li>&quot;dir&quot; <p>The output directory. If this is specified, and &quot;outfile&quot; is not, convertlit will perform an extraction. If both this and &quot;outfile&quot; are specified, convertlit will downconvert and place the downconverted file into the specified directory.</p> </li> <li>&quot;keyfile&quot; <p>The location of the &quot;keys.txt&quot; file containing the encryption keys, if available. This is only required if the &quot;.lit&quot; file is DRM-protected and package variable $convertlit_keys does not point to the correct file.</p> </li>
</ul> <h2>BUGS AND LIMITATIONS</h2>
<ul> <li>All handling happens through ConvertLIT as an external helper. Native Perl code may eventually be written to handle non-DRMed extraction.</li> <li>Unit tests are unwritten</li>
</ul> <h2>AUTHOR</h2>
<p>Zed Pobre &lt;zed@debian.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2008 Zed Pobre</p>
<p>Licensed to the public under the terms of the GNU GPL, version 2.</p>
<p>ConvertLIT (not included) is copyright 2002, 2003 Dan A. Jackson, and licensed under the terms of the GNU GPL, version 2 or later.</p>
