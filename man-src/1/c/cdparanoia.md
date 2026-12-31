---

title: "cdparanoia(1)"
name: "cdparanoia"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdparanoia/"
description: "cdparanoia – an audio CD reading utility which includes extra data verification features"
---

<p>cdparanoia – an audio CD reading utility which includes extra data verification features</p> <h2>SYNOPSIS</h2>
<pre><code>cdparanoia [options] span [outfile] |-B</code></pre><h2>DESCRIPTION</h2>
<p><b>cdparanoia</b> retrieves audio tracks from CDDA-capable CDROM drives. The data can be saved to a file or directed to standard output in WAV, AIFF, AIFF-C or raw format. Most ATAPI and SCSI and several proprietary CDROM drive makes are supported; <b>cdparanoia</b> can determine if the target drive is CDDA capable.</p>
<p>In addition to simple reading, <b>cdparanoia</b> adds extra-robust data verification, synchronization, error handling and scratch reconstruction capability.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A --analyze-drive</b></dt> 
<dd>Run and log a complete analysis of drive caching, timing and reading behavior; verifies that cdparanoia is correctly modelling a specific drive's cache and read behavior. Implies -vQL.  </dd> 
<dt><b>-v --verbose</b></dt> 
<dd>Be absurdly verbose about the auto-sensing and reading process. Good for setup and debugging.  </dd> 
<dt><b>-q --quiet</b></dt> 
<dd>Do not print any progress or error information during the reading process.  </dd> 
<dt><b>-e --stderr-progress</b></dt> 
<dd>Force output of progress information to stderr (for wrapper scripts).  </dd> 
<dt><b>-l --log-summary [file]</b></dt> 
<dd>Save result summary to file, default filename cdparanoia.log.  </dd> 
<dt><b>-L --log-debug [file]</b></dt> 
<dd>Save detailed device auto-sense and debugging output to a file, default filename cdparanoia.log.  </dd> 
<dt><b>-V --version</b></dt> 
<dd>Print the program version and quit.  </dd> 
<dt><b>-Q --query</b></dt> 
<dd>Perform CDROM drive auto-sense, query and print the CDROM table of contents, then quit.  </dd> 
<dt><b>-s --search-for-drive</b></dt> 
<dd>Forces a complete search for a CDROM drive, even if the /dev/cdrom link exists.  </dd> 
<dt><b>-h --help</b></dt> 
<dd>Print a brief synopsis of <b>cdparanoia</b> usage and options.  </dd> 
<dt><b>-p --output-raw</b></dt> 
<dd>Output headerless data as raw 16-bit PCM data with interleaved samples in host byte order. To force little or big endian byte order, use <b>-r</b> or <b>-R</b> as described below.  </dd> 
<dt><b>-r --output-raw-little-endian</b></dt> 
<dd>Output headerless data as raw 16-bit PCM data with interleaved samples in LSB first byte order.  </dd> 
<dt><b>-R --output-raw-big-endian</b></dt> 
<dd>Output headerless data as raw 16-bit PCM data with interleaved samples in MSB first byte order.  </dd> 
<dt><b>-w --output-wav</b></dt> 
<dd>Output data in Micro$oft RIFF WAV format (note that WAV data is always LSB-first byte order).  </dd> 
<dt><b>-f --output-aiff</b></dt> 
<dd>Output data in Apple AIFF format (note that AIFC data is always in MSB-first byte order).  </dd> 
<dt><b>-a --output-aifc</b></dt> 
<dd>Output data in uncompressed Apple AIFF-C format (note that AIFF-C data is always in MSB-first byte order).  </dd> 
<dt><b>-B --batch </b></dt> 
<dd> <p>Cdda2wav-style batch output flag; <b>cdparanoia</b> will split the output into multiple files at track boundaries. Output file names are prepended with 'track#.'</p>  </dd> 
<dt><b>-c --force-cdrom-little-endian</b></dt> 
<dd>Some CDROM drives misreport their endianness (or do not report it at all); it's possible that <b>cdparanoia</b> will guess wrong. Use <b>-c</b> to force <b>cdparanoia</b> to treat the drive as a little endian device.  </dd> 
<dt><b>-C --force-cdrom-big-endian</b></dt> 
<dd>As above but force cdparanoia to treat the drive as a big endian device.  </dd> 
<dt><b>-n --force-default-sectors </b><i>n</i></dt> 
<dd>Force the interface backend to do atomic reads of <b>n</b> sectors per read. This number can be misleading; the kernel will often split read requests into multiple atomic reads (the automated Paranoia code is aware of this) or allow reads only within a restricted size range. <b>This option should generally not be used.</b>  </dd> 
<dt><b>-d --force-cdrom-device </b><i>device</i></dt> 
<dd>Force the interface backend to read from <b>device</b> rather than the first readable CDROM drive it finds. This can be used to specify devices of any valid interface type (ATAPI, SCSI, or proprietary).  </dd> 
<dt><b>-k --force-cooked-device </b><i>device</i></dt> 
<dd>This option forces use of the old 'cooked ioctl' kernel interface with the specified CDROM device. The cooked ioctl interface is obsolete in Linux 2.6 if it is present at all. <b>-k</b> cannot be used with <b>-d</b> or <b>-g</b>.   </dd> 
<dt><b>-g --force-generic-device </b><i>device</i></dt> 
<dd>This option forces use of the old 'generic SCSI' (sg) kernel interface with the specified generic SCSI device. <b>-g</b> cannot be used with <b>-k</b>. <b>-g</b> may be used with <b>-d</b> to explicitly set both the SCSI carom and generic (sg) devices separately. This option is only useful on obsolete SCSI setups and when using the generic SCSI (sg) driver.  </dd> 
<dt><b>-S --force-read-speed </b><i>number</i></dt> 
<dd>Use this option explicitly to set the read rate of the CD drive (where supported). This can reduce underruns on machines that have slow disks, or which are low on memory.  </dd> 
<dt><b>-t --toc-offset </b><i>number</i></dt> 
<dd>Use this option to force the entire disc LBA addressing to shift by the given amount; the value is added to the beginning offsets in the TOC. This can be used to shift track boundaries for the whole disc manually on sector granularity. The next option does something similar...  </dd> 
<dt><b>-T --toc-bias </b></dt> 
<dd>Some drives (usually random Toshibas) report the actual track beginning offset values in the TOC, but then treat the beginning of track 1 index 1 as sector 0 for all read operations. This results in every track seeming to start too late (losing a bit of the beginning and catching a bit of the next track). <b>-T</b> accounts for this behavior. Note that this option will cause <b>cdparanoia</b> to attempt to read sectors before or past the known user data area of the disc, resulting in read errors at disc edges on most drives and possibly even hard lockups on some buggy hardware.  </dd> 
<dt><b>-O --sample-offset </b><i>number</i></dt> 
<dd>Use this option to force the entire disc to shift sample position output by the given amount; this can be used to shift track boundaries for the whole disc manually on sample granularity. Note that this will cause <b>cdparanoia</b> to attempt to read partial sectors before or past the known user data area of the disc, probably causing read errors on most drives and possibly even hard lockups on some buggy hardware.   </dd> 
<dt><b>-Z --disable-paranoia</b></dt> 
<dd>Disable <b>all</b> data verification and correction features. When using -Z, <b>cdparanoia</b> reads data exactly as would <b>cdda2wav</b>(1) with an overlap setting of zero. This option implies that <b>-Y</b> is active.  </dd> 
<dt><b>-z --never-skip[=max_retries]</b></dt> 
<dd>Do not accept any skips; retry forever if needed. An optional maximum number of retries can be specified; for comparison, default without <b>-z</b> is currently 20.  </dd> 
<dt><b>-Y --disable-extra-paranoia</b></dt> 
<dd>Disables intra-read data verification; only overlap checking at read boundaries is performed. It can wedge if errors occur in the attempted overlap area. Not recommended.  </dd> 
<dt><b>-X --abort-on-skip</b></dt> 
<dd>If the read skips due to imperfect data, a scratch, or whatever, abort reading this track. If output is to a file, delete the partially completed file.  </dd>
</dl> <h2>OUTPUT SMILIES</h2>
<dl> 
<dt><b> <br/> :-)</b></dt> 
<dd>Normal operation, low/no jitter</dd> 
<dt><b> <br/> :-|</b></dt> 
<dd>Normal operation, considerable jitter</dd> 
<dt><b> <br/> :-/</b></dt> 
<dd>Read drift</dd> 
<dt><b> <br/> :-P</b></dt> 
<dd>Unreported loss of streaming in atomic read operation</dd> 
<dt><b> <br/> 8-|</b></dt> 
<dd>Finding read problems at same point during reread; hard to correct</dd> 
<dt><b> <br/> :-0</b></dt> 
<dd>SCSI/ATAPI transport error</dd> 
<dt><b> <br/> :-(</b></dt> 
<dd>Scratch detected</dd> 
<dt><b> <br/> ;-(</b></dt> 
<dd>Gave up trying to perform a correction</dd> 
<dt><b> <br/> 8-X</b></dt> 
<dd>Aborted read due to known, uncorrectable error</dd> 
<dt><b> <br/> :^D</b></dt> 
<dd>Finished extracting  </dd>
</dl> <h2>PROGRESS BAR SYMBOLS</h2>
<dl> 
<dt><b>&lt;space&gt;</b></dt> 
<dd>No corrections needed</dd> 
<dt><b> <br/> -</b></dt> 
<dd>Jitter correction required</dd> 
<dt><b> <br/> +</b></dt> 
<dd>Unreported loss of streaming/other error in read</dd> 
<dt><b> <br/> !</b></dt> 
<dd>Errors found after stage 1 correction; the drive is making the same error through multiple re-reads, and <b>cdparanoia</b> is having trouble detecting them.</dd> 
<dt><b> <br/> e</b></dt> 
<dd>SCSI/ATAPI transport error (corrected)</dd> 
<dt><b> <br/> V</b></dt> 
<dd>Uncorrected error/skip  </dd>
</dl> <h2>SPAN ARGUMENT</h2>
<p>The span argument specifies which track, tracks, or subsections of tracks to read. This argument is required, unless batch-mode is used (in batch-mode, cdparanoia will rip all tracks if no span is given). <b>NOTE:</b> Unless the span is a simple number, it's generally a good idea to quote the span argument to protect it from the shell.</p>
<p>The span argument may be a simple track number or an offset/span specification. The syntax of an offset/span takes the rough form:</p>
<p>1[ww:xx:yy.zz]-2[aa:bb:cc.dd]</p>
<p>Here, 1 and 2 are track numbers; the numbers in brackets provide a finer-grained offset within a particular track. [aa:bb:cc.dd] is in hours/minutes/seconds/sectors format. Zero fields need not be specified: [::20], [:20], [20], [20.], etc, would be interpreted as twenty seconds, [10:] would be ten minutes, [.30] would be thirty sectors (75 sectors per second).</p>
<p>When only a single offset is supplied, it is interpreted as a starting offset and ripping will continue to the end of the track. If a single offset is preceded or followed by a hyphen, the implicit missing offset is taken to be the start or end of the disc, respectively. Thus:</p>

<dl> 
<dt><b>1:[20.35]</b></dt> 
<dd>Specifies ripping from track 1, second 20, sector 35 to the end of track 1.</dd> 
<dt><b>1:[20.35]-</b></dt> 
<dd>Specifies ripping from 1[20.35] to the end of the disc</dd> 
<dt><b>-2</b></dt> 
<dd>Specifies ripping from the beginning of the disc up to (and including) track 2</dd> 
<dt><b>-2:[30.35]</b></dt> 
<dd>Specifies ripping from the beginning of the disc up to 2:[30.35]</dd> 
<dt><b>2-4</b></dt> 
<dd>Specifies ripping from the beginning of track 2 to the end of track 4.</dd>
</dl>
<p>Again, don't forget to protect square brackets from the shell.</p>
 <h2>EXAMPLES</h2>
<p>A few examples, protected from the shell:</p>
<dl> 
<dt>Query only with exhaustive search for a drive and full reporting of auto-sense:</dt> 

</dl>
<p> <br/> cdparanoia -vsQ</p>
<dl> 
<dt>Extract an entire disc, putting each track in a separate file:</dt> 

</dl>
<p> <br/> cdparanoia -B</p>
<dl> 
<dt>Extract from track 1, time 0:30.12 to 1:10.00:</dt> 

</dl>
<p> <br/> cdparanoia &quot;1[:30.12]-1[1:10]&quot;</p>
<dl> 
<dt>Extract from the beginning of the disc up through track 3:</dt> 

</dl>
<p> <br/> cdparanoia -- -3</p>
<dl> 
<dt>The &quot;--&quot; above is to distinguish &quot;-3&quot; from an option flag.</dt> 

</dl> <h2>OUTPUT</h2>
<p>The output file argument is optional; if it is not specified, <b>cdparanoia</b> will output samples to one of <b>cdda.wav</b>, <b>cdda.aifc</b>, or <b>cdda.raw</b> depending on whether <b>-w</b>, <b>-a</b>, <b>-r</b> or, <b>-R</b> is used (<b>-w</b> is the implicit default). The output file argument of <b>-</b> specifies standard output; all data formats may be piped.</p>
 <h2>ACKNOWLEDGEMENTS</h2>
<p><b>cdparanoia</b> sprang from and once drew heavily from the interface of Heiko Eissfeldt's (heiko@colossus.escape.de) 'cdda2wav' package. <b>cdparanoia</b> would not have happened without it.</p>
<p>Joerg Schilling has also contributed SCSI expertise through his generic SCSI transport library.</p> <h2>AUTHOR</h2>
<p>Monty &lt;monty@xiph.org&gt;</p>
<p><b>cdparanoia's</b> homepage may be found at: http://www.xiph.org/paranoia/</p>
