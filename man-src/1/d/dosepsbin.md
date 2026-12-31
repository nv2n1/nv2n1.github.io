---

title: "dosepsbin(1)"
name: "dosepsbin"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dosepsbin/"
description: "dosepsbin – Extract PS/WMF/TIFF sections from DOS EPS binary files"
---

<p>dosepsbin -- Extract PS/WMF/TIFF sections from DOS EPS binary files</p> <h2>VERSION</h2>
<p>2012-03-22 v1.2</p> <h2>SYNOPSIS</h2>
<p>The progam dosepsbin analyses an EPS file that is not a plain ASCII PostScript file but given as DOS EPS binary file.</p><pre><code>    dosepsbin [options] &lt;input file&gt;</code></pre><p>First it analyzes the input file, validates its header and summarizes the available sections. Depending on the given options, the sections are then written to files.</p><p>Options:</p><pre><code>    --eps-file &lt;file&gt;      Write PS section to &lt;file&gt;.
    --wmf-file &lt;file&gt;      Write WMF section to &lt;file&gt;.
    --tiff-file &lt;file&gt;      Write TIFF section to &lt;file&gt;.
    --inputfile &lt;file&gt;     The name of the input file.
    --verbose              Verbose output.
    --quiet                Only errors and warnings are printed.
    --help                 Brief help message.
    --man                  Full documentation.
    --version              Print version identification.</code></pre><p>The files for output must be different from the input file.</p><h2>DESCRIPTION</h2>
<p><b>DOS EPS Binary File Format</b></p>
<p>A Encapsulated PostScript (EPS) file can also given in a special binary format to support the inclusion of a thumbnail. The file format starts with a binary header that contains the positions of the possible sections:</p>
<dl> 
<dt>* Postscript (PS)</dt> 
 
<dt>* Windows Metafile Format (WMF)</dt> 
 
<dt>* Tag Image File Format (TIFF)</dt> 

</dl>
<p>The PS section must be present and either the WMF file or the TIFF file should be given.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-</b><b>-eps-file</b>=&lt;<i>file</i>&gt;</dt> 
<dd>The PS section is written to &lt;<i>file</i>&gt;. The output file must be different from the input file.</dd> 
<dt><b>-</b><b>-wmf-file</b>=&lt;<i>file</i>&gt;</dt> 
<dd>The WMF section is written to &lt;<i>file</i>&gt; if present. The output file must be different from the input file.</dd> 
<dt><b>-</b><b>-tiff-file</b>=&lt;<i>file</i>&gt;</dt> 
<dd>The TIFF section is written to &lt;<i>file</i>&gt; if present. The output file must be different from the input file.</dd> 
<dt><b>-</b><b>-inputfile</b>=&lt;<i>file</i>&gt;</dt> 
<dd>The input file can also be given directly on the command line. If the file does not exist, then the file with extension `.eps' is tried.</dd> 
<dt><b>-</b><b>-verbose</b></dt> 
<dd>Verbose messages.</dd> 
<dt><b>-</b><b>-quiet</b></dt> 
<dd>No messages are printed except for errors and warnings.</dd> 
<dt><b>-</b><b>-help</b></dt> 
<dd>Display help screen.</dd> 
<dt><b>-</b><b>-man</b></dt> 
<dd>Prints manual page.</dd> 
<dt><b>-</b><b>-version</b></dt> 
<dd>Print version identification and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command extracts the PS section from file <i>test.eps</i> and stores the result in file <i>test-ps.eps</i>:</p>

<pre>    dosepsbin --eps-file test-ps.eps test.eps
</pre> <h2>AUTHOR</h2>
<p>Heiko Oberdiek, email: heiko.oberdiek at googlemail.com</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2011-2012 by Heiko Oberdiek.</p>
<p>This library is free software; you may redistribute it and/or modify it under the same terms as Perl itself (Perl Artistic License/GNU General Public License, version 2).</p> <h2>SEE ALSO</h2>
<p>The DOS EPS binary file format is described in section &quot;5.2 Windows Metafile or TIFF&quot;:</p>

<pre>    Adobe Developer Support,
    Encapsulated PostScript File Format Specification,
    Version 3.0,
    1992-05-01,
    http://partners.adobe.com/public/developer/en/ps/5002.EPSF_Spec.pdf
</pre> <h2>HISTORY</h2>
<dl> 
<dt><b>2011/11/10 v1.0</b></dt> 

</dl> <dl> 
<dt>* First version.</dt> 

</dl> 
<dl> 
<dt><b>2011/12/05 v1.1</b></dt> 

</dl> <dl> 
<dt>* Typo fixed in help text (thanks Peter Breitenlohner).</dt> 

</dl> 
<dl> 
<dt><b>2012/03/22 v1.2</b></dt> 

</dl> <dl> 
<dt>* Fix in validation test for offset of PS section.</dt> 

</dl>
