---

title: "cd-paranoia(1)"
name: "cd-paranoia"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cd-paranoia/"
description: "cd-paranoia – an audio CD reading utility which includes extra data verification features"
---

<p>cd-paranoia – an audio CD reading utility which includes extra data verification features</p>
 <h2>SYNOPSIS</h2>
<pre><code>cd-paranoia [options] span [outfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>cd-paranoia</b> retrieves audio tracks from CDDA capable CD-ROM drives. The data can be saved to a file or directed to standard output in WAV, AIFF, AIFF-C or raw format. Most ATAPI, SCSI and several proprietary CD-ROM drive makes are supported; <b>cd-paranoia</b> can determine if the target drive is CDDA capable.</p>
<p>In addition to simple reading, <b>cd-paranoia</b> adds extra-robust data verification, synchronization, error handling and scratch reconstruction capability.</p>
<p>This version uses the libcdio library for interaction with a CD-ROM drive. The jitter and error correction however are the same as used in Xiph's cdparanoia.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A --analyze-drive</b></dt> 
<dd>Run and log a complete analysis of drive caching, timing and reading behavior; verifies that cdparanoia is correctly modelling a specific drive's cache and read behavior. Implies -vQL.  </dd> 
<dt><b>-v --verbose</b></dt> 
<dd>Be absurdly verbose about the autosensing and reading process. Good for setup and debugging.  </dd> 
<dt><b>-q --quiet</b></dt> 
<dd>Do not print any progress or error information during the reading process.  </dd> 
<dt><b>-e --stderr-progress</b></dt> 
<dd>Force output of progress information to stderr (for wrapper scripts).  </dd> 
<dt><b>-V --version</b></dt> 
<dd>Print the program version and quit.  </dd> 
<dt><b>-Q --query</b></dt> 
<dd>Perform CD-ROM drive autosense, query and print the CD-ROM table of contents, then quit.  </dd> 
<dt><b>-h --help</b></dt> 
<dd>Print a brief synopsis of <b>cd-paranoia</b> usage and options.  </dd> 
<dt><b>-l --log-summary </b><i>file</i></dt> 
<dd>Save result summary to file.  </dd> 
<dt><b>-L --log-debug </b><i>file</i></dt> 
<dd>Save detailed device autosense and debugging output to a file.  </dd> 
<dt><b>-p --output-raw</b></dt> 
<dd>Output headerless data as raw 16 bit PCM data with interleaved samples in host byte order. To force little or big endian byte order, use <b>-r</b> or <b>-R</b> as described below.  </dd> 
<dt><b>-r --output-raw-little-endian</b></dt> 
<dd>Output headerless data as raw 16 bit PCM data with interleaved samples in LSB first byte order.  </dd> 
<dt><b>-R --output-raw-big-endian</b></dt> 
<dd>Output headerless data as raw 16 bit PCM data with interleaved samples in MSB first byte order.  </dd> 
<dt><b>-w --output-wav</b></dt> 
<dd>Output data in Microsoft RIFF WAV format (note that WAV data is always LSB first byte order).  </dd> 
<dt><b>-f --output-aiff</b></dt> 
<dd>Output data in Apple AIFF format (note that AIFC data is always in MSB first byte order).  </dd> 
<dt><b>-a --output-aifc</b></dt> 
<dd>Output data in uncompressed Apple AIFF-C format (note that AIFF-C data is always in MSB first byte order).  </dd> 
<dt><b>-B --batch </b></dt> 
<dd> <p>Cdda2wav-style batch output flag; cd-paranoia will split the output into multiple files at track boundaries. Output file names are prepended with 'track#.'</p>  </dd> 
<dt><b>-c --force-cdrom-little-endian</b></dt> 
<dd>Some CD-ROM drives misreport their endianness (or do not report it at all); it's possible that cd-paranoia will guess wrong. Use <b>-c</b> to force cd-paranoia to treat the drive as a little endian device.  </dd> 
<dt><b>-C --force-cdrom-big-endian</b></dt> 
<dd>As above but force cd-paranoia to treat the drive as a big endian device.  </dd> 
<dt><b>-n --force-default-sectors </b><i>n</i></dt> 
<dd>Force the interface backend to do atomic reads of <b>n</b> sectors per read. This number can be misleading; the kernel will often split read requests into multiple atomic reads (the automated Paranoia code is aware of this) or allow reads only wihin a restricted size range. <b>This option should generally not be used.</b>  </dd> 
<dt><b>-d --force-cdrom-device </b><i>device</i></dt> 
<dd>Force the interface backend to read from <b>device</b> rather than the first readable CD-ROM drive it finds containing a CD-DA disc. This can be used to specify devices of any valid interface type (ATAPI, SCSI or proprietary).  </dd> 
<dt><b>-g --force-generic-device </b><i>device</i></dt> 
<dd>This option is an alias for <b>-d</b> and is retained for compatibility.  </dd> 
<dt><b>-S --force-read-speed </b><i>number</i></dt> 
<dd>Use this option explicitly to set the read rate of the CD drive (where supported). This can reduce underruns on machines with slow disks, or which are low on memory.  </dd> 
<dt><b>-t --toc-offset </b><i>number</i></dt> 
<dd>Use this option to force the entire disc LBA addressing to shift by the given amount; the value is added to the beginning offsets in the TOC. This can be used to shift track boundaries for the whole disc manually on sector granularity. The next option does something similar...  </dd> 
<dt><b>-T --toc-bias </b></dt> 
<dd>Some drives (usually random Toshibas) report the actual track beginning offset values in the TOC, but then treat the beginning of track 1 index 1 as sector 0 for all read operations. This results in every track seeming to start too late (losing a bit of the beginning and catching a bit of the next track). -T accounts for this behavior. Note that this option will cause cd-paranoia to attempt to read sectors before or past the known user data area of the disc, resulting in read errors at disc edges on most drives and possibly even hard lockups on some buggy hardware.  </dd> 
<dt><b>-O --sample-offset </b><i>number</i></dt> 
<dd>Some CD-ROM/CD-R drives will add an offset to the position on reading audio data. This is usually around 500-700 audio samples (ca. 1/75 second) on reading. So when cd-paranoia queries a specific sector, it might not receive exactly that sector, but shifted by some amount.</dd>
</dl>
<p>Use this option to force the entire disc to shift sample position output by the given amount; This can be used to shift track boundaries for the whole disc manually on sample granularity. Note that if you are ripping something including the ending of the CD (e.g. the entire disk), this option will cause cd-paranoia to attempt to read partial sectors before or past the known user data area, probably causing read errors on most drives and possibly even hard lockups on some buggy hardware.</p>

<dl> 
<dt><b>-E</b><i>--force-overread</i></dt> 
<dd>Force overreading into the lead-out portion of the disc. This option is only applicable when using the +.B -O +option with a positive sample offset value. Many drives are not capable of reading into this portion of the disc and attempting to do so on those drives will produce read errors and possibly hard lockups.  </dd> 
<dt><b>-Z --disable-paranoia</b></dt> 
<dd>Disable <b>all</b> data verification and correction features. When using -Z, cd-paranoia reads data exactly as would cdda2wav with an overlap setting of zero. This option implies that <b>-Y</b> is active.  </dd> 
<dt><b>-z --never-skip[=max_retries]</b></dt> 
<dd>Do not accept any skips; retry forever if needed. An optional maximum number of retries can be specified; for comparison, default without -z is currently 20.  </dd> 
<dt><b>-Y --disable-extra-paranoia</b></dt> 
<dd>Disables intra-read data verification; only overlap checking at read boundaries is performed. It can wedge if errors occur in the attempted overlap area. Not recommended.  </dd> 
<dt><b>-X --abort-on-skip</b></dt> 
<dd>If the read skips due to imperfect data, a scratch, whatever, abort reading this track. If output is to a file, delete the partially completed file.  </dd> 
<dt><b>-x --test-flags mask</b></dt> 
<dd>Simulate CD-reading errors. This is used in regression testing, but other uses might be to see how well a CD-ROM performs under (simulated) CD degradation. mask specifies the artificial kinds of errors to introduced; &quot;or&quot;-ing values from the selection below will simulate the kind of specified failure.</dd>
</dl>
<p> <br/> 0x10 - Simulate under-run reading</p> <h2>OUTPUT SMILIES</h2>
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
<dd>Errors found after stage 1 correction; the drive is making the same error through multiple re-reads, and cd-paranoia is having trouble detecting them.</dd> 
<dt><b> <br/> e</b></dt> 
<dd>SCSI/ATAPI transport error (corrected)</dd> 
<dt><b> <br/> V</b></dt> 
<dd>Uncorrected error/skip  </dd>
</dl> <h2>SPAN ARGUMENT</h2>
<p>The span argument specifies which track, tracks or subsections of tracks to read. This argument is required. <b>NOTE:</b> Unless the span is a simple number, it's generally a good idea to quote the span argument to protect it from the shell.</p>
<p>The span argument may be a simple track number or an offset/span specification. The syntax of an offset/span takes the rough form:</p>
<p>1[ww:xx:yy.zz]-2[aa:bb:cc.dd]</p>
<p>Here, 1 and 2 are track numbers; the numbers in brackets provide a finer grained offset within a particular track. [aa:bb:cc.dd] is in hours/minutes/seconds/sectors format. Zero fields need not be specified: [::20], [:20], [20], [20.], etc, would be interpreted as twenty seconds, [10:] would be ten minutes, [.30] would be thirty sectors (75 sectors per second).</p>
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
<p>Again, don't forget to protect square brackets and preceding hyphens from the shell.</p>
 <h2>EXAMPLES</h2>
<p>A few examples, protected from the shell:</p>
<dl> 
<dt>Query only with exhaustive search for a drive and full reporting of autosense:</dt> 

</dl>
<p> <br/> cd-paranoia -vsQ</p>
<dl> 
<dt>Extract an entire disc, putting each track in a separate file:</dt> 

</dl>
<p> <br/> cd-paranoia -B</p>
<dl> 
<dt>Extract from track 1, time 0:30.12 to 1:10.00:</dt> 

</dl>
<p> <br/> cd-paranoia &quot;1[:30.12]-1[1:10]&quot;</p>
<dl> 
<dt>Extract from the beginning of the disc up to track 3:</dt> 

</dl>
<p> <br/> cd-paranoia -- &quot;-3&quot;</p>
<dl> 
<dt>The &quot;--&quot; above is to distinguish &quot;-3&quot; from an option flag.</dt> 

</dl> <h2>OUTPUT</h2>
<p>The output file argument is optional; if it is not specified, cd-paranoia will output samples to one of <b>cdda.wav</b>, <b>cdda.aifc</b>, or <b>cdda.raw</b> depending on whether <b>-w</b>, <b>-a</b>, <b>-r</b> or <b>-R</b> is used (<b>-w</b> is the implicit default). The output file argument of <b>-</b> specifies standard output; all data formats may be piped.</p>
 <h2>ACKNOWLEDGEMENTS</h2>
<p>cd-paranoia sprang from and once drew heavily from the interface of Heiko Eissfeldt's (heiko@colossus.escape.de) 'cdda2wav' package. cd-paranoia would not have happened without it.</p>
<p>Joerg Schilling has also contributed SCSI expertise through his generic SCSI transport library.</p> <h2>AUTHOR</h2>
<p>Monty &lt;monty@xiph.org&gt;</p>
<p>Cdparanoia's homepage may be found at: https://www.xiph.org/paranoia/</p>
<p>Revised for use with libcdio by Rocky &lt;rocky@gnu.org&gt;</p>
<p>The libcdio homepage may be found at: https://www.gnu.org/software/libcdio/</p>
