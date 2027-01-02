---
title: "gigdump(1)"
name: "gigdump"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gigdump/"
description: "gigdump – List information about a Gigasampler (.gig) file."
---

<p>gigdump – List information about a Gigasampler (.gig) file.</p> <h2>SYNOPSIS</h2>
<pre><code>gigdump [OPTIONS] GIGFILE</code></pre><h2>DESCRIPTION</h2>
<p>By default it prints out a list of all available samples, real-time instrument scripts and instruments within a Gigasampler (.gig) file, along with detailed information about their properties and settings.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b> GIGFILE</b></dt> 
<dd>filename of the Gigasampler file</dd> 
<dt><b> --instrument-names</b></dt> 
<dd>Only list instrument names and their index number.</dd> 
<dt><b> --rebuild-checksums</b></dt> 
<dd>Rebuild checksum table for all samples. Read description of <b> --verify</b> option for more details about sample checksums in general. Usually you only need to use <b> --rebuild-checksums</b> in case the samples' CRC checksum table itself was damaged. The <b> --verify</b> option will tell you if that is really the case and will suggest to you to use <b> --rebuild-checksums</b> to repair the table in such cases. If only individual samples were damaged, you rather might want to replace only those damaged samples with <b>gigedit</b>(1) for example. Read description of <b> --verify</b> for reasons to do so. When using <b> --rebuild-checksums</b> all checksums of all samples will be regenerated. Hence you should manually check all samples once after using this option. That is by using your ears, or by exporting the samples, but not by using the <b> --verify</b> option. Because the latter cannot identifiy damaged samples that have been damaged before the entire checksum table had been regenerated.</dd> 
<dt><b> -v</b></dt> 
<dd>Print version and exit.</dd> 
<dt><b> --verify</b></dt> 
<dd>Check raw wave data integrity of all samples and print result of this check. For all samples of a gig file a correspondig CRC32 checksum is stored along to its raw wave form data whenever a conscious change to the wave form data was performed. By calling gigdump with this option all samples are scanned and compared with their existing checksums to detect any damage to individual samples. The individual damaged samples are listed by gigdump in this case. Since essentially the entire file has to be read, this can take a long time and hence this check is not by default performed i.e. each time a gig file is loaded for regular use for example. Accordingly you may use <b> --verify</b> from time to time to check explicitly whether your gig files have been damaged for some reason, i.e. after modifying them with an instrument editor like <b>gigedit</b>(1). In case damaged samples were found, you may replace those damaged samples with <b>gigedit</b>(1). By doing this, only the replaced samples' checksums will be updated. All other checksums remain untouched. That's why this approach is recommended over using <b> --rebuild-checksums</b> in such cases.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gigextract(1),</b> <b>gigmerge(1),</b> <b>gig2mono(1),</b> <b>gig2stereo(1),</b> <b>wav2gig(1),</b> <b>dlsdump(1),</b> <b>rifftree(1),</b> <b>akaidump(1),</b> <b>sf2dump(1),</b> <b>korgdump(1)</b></p>
 <h2>BUGS</h2>
<p>Check and report bugs at http://bugs.linuxsampler.org</p> <h2>Author</h2>
<p>Application and manual page written by Christian Schoenebeck &lt;cuse@users.sf.net&gt;</p>
