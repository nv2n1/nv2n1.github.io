---
title: "ecalength(1)"
name: "ecalength"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecalength/"
description: "ecalength – prints audio file length and other information"
---

<p>ecalength – prints audio file length and other information</p> <h2>SYNOPSIS</h2>
<pre><code>ecalength [-ahtsfmbcr] FILE1 [FILE2] [FILEn]</code></pre><h2>DESCRIPTION</h2>
<p>This is ecalength, a few lines of code pompously named so because they let one retrieve the length of an audio file from the command line using ecasound’s engine.</p>
<p>Limitations:</p>
<dl> 
 
<dd>- With files without header information (raw files), ecalength will only work correctly if the audio file is at a sampling rate of 44100 hz. (Addressed with the -a switch.)</dd> 
 
<dd>- It is not foolproof, feeding it with something other than an audio file WILL result in ugly things being spewed back. (A bit better)</dd> 
 
<dd>- A thousand more that I haven’t thought of.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Prints this usage message. (help)</dd> 
<dt>-a[:]bits,channels,rate</dt> 
<dd>Changes the format assumed by default for headerless data. (adjust)</dd> 
<dt>-t</dt> 
<dd>Prints the summed length of all the files processed. (total) (Ignored if with -s)</dd> 
<dt>-s</dt> 
<dd>Enables script mode: One info type per file per line. (script) (Defaults to length in secs.)</dd> 
<dt>-f</dt> 
<dd>With -s will return the format string as info, alone it will add it to the main display. (format)</dd> 
<dt>-b</dt> 
<dd>If -s and -f are enabled with this the info printed will be the sample’s bitwidth. (bits)</dd> 
<dt>-c</dt> 
<dd>If -s and -f are enabled with this the info printed will be the channel count. (channel count)</dd> 
<dt>-r</dt> 
<dd>If -s and -f are enabled with this the info printed will be the sampling rate. (rate)</dd> 
<dt>-m</dt> 
<dd>Will print human computable time as in main display but in batch fashion. (minutes) (Only with -s)  </dd>
</dl> <h2>SEE ALSO</h2>
<p>ecasound(1), ecatools(1)</p> <h2>AUTHOR</h2>
<p>S.Massy, &lt;observer |at| colba.net &lt;observer |at| colba.net&gt;&gt;</p>
