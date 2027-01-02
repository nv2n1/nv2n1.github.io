---
title: "korg2gig(1)"
name: "korg2gig"
section: "1"
letter: "k"
url: "/docs/linux/man/1-korg2gig/"
description: "korg2gig – Convert sound files from KORG to GigaStudio format."
---

<p>korg2gig – Convert sound files from KORG to GigaStudio format.</p> <h2>SYNOPSIS</h2>
<pre><code>korg2gig [-v] [-f] [--interpret-names] FILE1 [ FILE2 ... ] NEWFILE</code></pre><h2>DESCRIPTION</h2>
<p>This tool takes a list of KORG sound files, used with KORG synthesizer keyboards like Trinity, Triton, OASYS, M3 or Kronos, and converts them to a Gigasampler/GigaStudio (.gig) file. All input KORG files are merged to a single (.gig) output file.</p>
<p>For each KORG &quot;multi-sample&quot; (.KMP) file a separate GigaStudio instrument will be created in the output (.gig) file. KORG Sample (.KSF) files referenced by such multi-sample (.KMP) files are automatically detected, loaded and written to the output (.gig) file as well. Assignments of samples to keyboard regions, sample loops and other minor articulation information are converted as well. But note, the multi-sample (.KMP) form is very primitive. It does NOT save the detailed articulation information of your KORG keyboard like envelopes, LFO and filter settings. Those information are stored in a separate program (.PCG) file.</p>
<p>Unfortunately there is no support for KORG's program/combinations/bank (.PCG) files yet. Have a look at option <b> --interpret-names</b> for a workaround. Because of this lack of support for .PCG files, you still have to adjust the articulation settings in the output (.gig) file afterwards with an instrument editor application like <b>gigedit</b>(1).</p>
<p>If you are explicitly passing KORG sample (.KSF) files as well, and they are not referenced by any &quot;multi-sample&quot; (.KMP) file you might have passed, then those orphaned samples are added to the output (.gig) file in a separate sample group called &quot;Not referenced&quot;. That way you can easily distinguish samples in the output (.gig) file which are actually used by one of the instruments, and the samples that are not used yet.</p>
<p><b>NOTE:</b> This tool might need quite a lot RAM at the moment. Approximately it will allocate as much RAM as the expected output .gig file will be in size. So make sure you have enough free RAM and/or swap space, otherwise this tool might crash if it cannot allocate the required RAM space.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> FILE1 [ FILE2 ... ]</b></dt> 
<dd>A list of input KORG sound (.KMP or .KSF) files. You must supply at least one KORG file. KORG sample (.KSF) files referenced in the so called &quot;multi-sample&quot; (.KMP) file(s) are automatically detected and loaded. So in most cases you would just pass .KMP file(s) as input file argument(s).  </dd> 
<dt><b> NEWFILE</b></dt> 
<dd>Output file in Gigasampler/GigaStudio (.gig) format. If this output file already exists, <b>korg2gig</b> will abort with an error message unless you specify <b> -f</b> as argument as well.  </dd> 
<dt><b> -v</b></dt> 
<dd>print version and exit  </dd> 
<dt><b> -f</b></dt> 
<dd>Overwrite output file if it already exists.  </dd> 
<dt><b>  --interpret-names</b></dt> 
<dd>Try to guess left/right sample pairs and velocity splits. This is a nasty workaround for the fact that there is no support for reading KORG .PCG files yet. If you manually named the multi-samples (.KMP files) on your keyboard in a scheme like &quot;PIANO 003-120 -R&quot; it will interpret the two hints as a) velocity split range (in this example from velocity 3 to 120) and b) stereo sample pairs (in this case the multi-sample contains the right channel). Of course you can also omit one or both hints if you don't want to have a velocity split or stereo sample pair for certain instruments or regions.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>korgdump(1),</b> <b>wav2gig(1),</b> <b>gigedit(1),</b> <b>rifftree(1),</b> <b>akaidump(1),</b> <b>gigdump(1),</b> <b>sf2dump(1),</b> <b>dlsdump(1)</b></p>
 <h2>BUGS</h2>
<p>Check and report bugs at http://bugs.linuxsampler.org</p> <h2>Author</h2>
<p>Application and manual page written by Christian Schoenebeck &lt;cuse@users.sf.net&gt;</p>
