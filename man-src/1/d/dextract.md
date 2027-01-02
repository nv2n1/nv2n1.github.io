---
title: "dextract(1)"
name: "dextract"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dextract/"
description: "dextract – pull information needed for assembly from source HDF5 files made by PacBio RS II sequencer"
---

<p>dextract – pull information needed for assembly from source HDF5 files made by PacBio RS II sequencer</p> <h2>SYNOPSIS</h2>
<pre><code>dextract [-vq] [-o[&lt;path&gt;]] [-l&lt;int(500)&gt;] [-s&lt;int(750)&gt;] &lt;input:bax_h5&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p>Dextract takes a series of .bax.h5 or .subreads.[bs]am files as input, and depending on the option flags settings produces:</p>
<dl> 
<dt>1</dt> 
<dd>(-f) a.fasta file containing subread sequences, each with a &quot;standard&quot; Pacbio header consisting of the movie name, well number, pulse range, and read quality value.</dd> 
<dt>2</dt> 
<dd>(-a) a FASTA format .arrow file containing the pulse width stream for each subread, with a header that contains the movie name and the 4 channel SNR values.</dd> 
<dt>3</dt> 
<dd>(-q) a FASTAQ-like .quiva file containing for each subread the same header as the .fasta file above, save that it starts with an @-sign, followed by the 5 quality value streams used by Quiver, one per line, where the order of the streams is: deletion QVs, deletion Tags, insertion QVs, merge QVs, and last substitution QVs. <p>If the -v option is set then the program reports the processing of each PacBio input file, otherwise it runs silently. If none of the -f, -a, or -q flags is set, then by default -f is assumed. The destination of the extracted information is controlled by the -o parameter as follows:</p> </dd> 
<dt>1</dt> 
<dd>If -o is absent, then for each input file X.bax.h5 or X.subreads.[bs]am, dextract will produce X.fasta, X.arrow, and/or X.quiva as per the option flags.</dd> 
<dt>2</dt> 
<dd>If -o is present and followed by a path Y, then the concatenation of the output for the input files is placed in Y.fasta, Y.arrow, and/or Y.quiva as per the option flags.</dd> 
<dt>3</dt> 
<dd>If -o is present but with no following path, then the output is sent to the standard output (to enable a UNIX pipe if desired). In this case only one of the flags -f, -a, or -q can be set.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>dextract:</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>dextract:</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info dextract</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
