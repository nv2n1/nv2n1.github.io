---
title: "sf2extract(1)"
name: "sf2extract"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sf2extract/"
description: "sf2extract – Extract samples from SoundFont version 2 (.sf2) files."
---

<p>sf2extract – Extract samples from SoundFont version 2 (.sf2) files.</p> <h2>SYNOPSIS</h2>
<pre><code>sf2extract [ -v ] SF2FILE DESTDIR [SAMPLENR] [ [SAMPLENR] ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Extract samples from SoundFont version 2 (.sf2) files. All extracted samples will be written in .wav format. You must at least supply name of the .sf2 input file and an output path where all extracted samples should be written to. By default <b>sf2extract</b> extracts all samples contained in the SoundFont file, even if they are not linked by any instrument in the .sf2 file, but you can also extract only particular samples by supplying a list of samples indices at the end of the command line. You can use the <b>sf2dump</b>(1) tool to see the list of available samples and their sample indices of a SoundFont file.</p>
<p><b>Stereo Samples:</b> Note that stereo samples are always stored as pair of separate two mono samples with Sound Font files. Keep that in mind when selecting individual samples by index. <b>sf2dump</b>(1) shows you which (mono) sample is linked to which other (mono) sample to form a stereo sample pair. <b>sf2extract</b> automatically detects if one of the samples is part of a stereo pair and automatically extracts the two as combined interleaved stereo sample data to the output .wav file. Hence it is sufficient to pass the index of one of the two (mono) samples of each stereo pair you want to extract.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> SF2FILE</b></dt> 
<dd>filename of the input SoundFont file</dd> 
<dt><b> DESTDIR</b></dt> 
<dd>output path where all samples should be extracted to</dd> 
<dt><b> SAMPLENR</b></dt> 
<dd>optional index of sample(s) to be exclusively extracted</dd> 
<dt><b> -v</b></dt> 
<dd>print version and exit  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>sf2dump(1),</b> <b>gigextract(1),</b> <b>gigdump(1)</b></p>
 <h2>BUGS</h2>
<p>Check and report bugs at http://bugs.linuxsampler.org</p> <h2>Author</h2>
<p>Application and manual page written by Christian Schoenebeck &lt;cuse@users.sf.net&gt;</p>
