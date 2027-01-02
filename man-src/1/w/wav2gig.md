---
title: "wav2gig(1)"
name: "wav2gig"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wav2gig/"
description: "wav2gig – Create GigaStudio (.gig) file from a set of WAV files."
---

<p>wav2gig – Create GigaStudio (.gig) file from a set of WAV files.</p> <h2>SYNOPSIS</h2>
<pre><code>wav2gig [ OPTIONS ] GIG_FILE WAV_FILE_OR_DIR_1 [ WAV_FILE_OR_DIR_2 ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Takes a list of wave (.wav) files and / or directories containing wave files as argument(s) and creates one new GigaStudio / GigaSampler (.gig) file for those samples.</p>
<p>The created GigaStudio (.gig) file will contain the given input samples. The samples' meta information (as far as available) like root note (a.k.a 'unity note'), fine tune, loop points, loop type and loop play count are automatically extracted from the input wave (.wav) files and applied accordingly.</p>
<p>Additionally this tool creates exactly one instrument inside the newly created GigaStudio (.gig) file and tries to automatically map the samples in a meaningful way to that instrument. As the wave (.wav) format currently does not support many of the meta information required for this particular task, this tool tries to extract the required (missing) information from the individual sample's file name for being able to map the samples accordingly. See <b>SAMPLE</b> <b>NAMES</b> below for details on the assumed naming scheme for input sample files and how to override that default naming scheme by providing custom regular expression patterns.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> GIG_FILE</b></dt> 
<dd>GigaStudio / GigaSampler (.gig) filename to be created</dd> 
<dt><b> WAV_FILE_OR_DIR_1</b></dt> 
<dd>Filename or directory containing wave (.wav) file(s)</dd> 
<dt><b> WAV_FILE_OR_DIR_2</b></dt> 
<dd>Filename or directory containing wave (.wav) file(s)</dd> 
<dt><b> -r</b></dt> 
<dd>Recurse through all subdirectories of provided input WAV directories.</dd> 
<dt><b> -f</b></dt> 
<dd>Overwrite output GigaStudio (.gig) file in case it already exists.</dd> 
<dt><b> -v</b></dt> 
<dd>Print version and exit.</dd> 
<dt><b> --dry-run</b></dt> 
<dd>Scan input sample (.wav) files, but exit before creating any .gig file.</dd> 
<dt><b> --verbose</b></dt> 
<dd>Increase amount of info being shown.</dd> 
<dt><b> --regex-name1 PATTERN</b></dt> 
<dd>Regular expression for overriding the <b>NAME1</b> part of the input sample file name scheme. <p>Defaults to '([^-\]+) - [^-]+ - [^-]+ - [^-]+ - [^.]+'.</p>  </dd> 
<dt><b> --regex-name2 PATTERN</b></dt> 
<dd>Regular expression for overriding the <b>NAME2</b> part of the input sample file name scheme. <p>Defaults to '[^-\]+ - ([^-]+) - [^-]+ - [^-]+ - [^.]+'.</p>  </dd> 
<dt><b> --regex-velocity-nr PATTERN</b></dt> 
<dd>Regular expression for overriding the <b>VELOCITY_NR</b> part of the input sample file name scheme. <p>Defaults to '[^-\]+ - [^-]+ - ([^-]+) - [^-]+ - [^.]+'.</p>  </dd> 
<dt><b> --regex-note-nr PATTERN</b></dt> 
<dd>Regular expression for overriding the <b>NOTE_NR</b> part of the input sample file name scheme. <p>Defaults to '[^-\]+ - [^-]+ - [^-]+ - ([^-]+) - [^.]+'.</p>  </dd> 
<dt><b> --regex-note-name PATTERN</b></dt> 
<dd>Regular expression for overriding the <b>NOTE_NAME</b> part of the input sample file name scheme. <p>Defaults to '[^-\]+ - [^-]+ - [^-]+ - [^-]+ - ([^.]+)'.</p>  </dd>
</dl> <h2>SAMPLE NAMES</h2>
<p>By default this tool assumes the following input sample file naming scheme for automatically mapping samples to regions on the keyboard, as well as mapping them to velocity splits adequately:</p>
<p><b>'NAME1 - NAME2 - VELOCITY_NR - NOTE_NR - NOTE_NAME.wav'</b></p>
<p>Which are interpreted in the following way:</p>

<dl> 
<dt><b> NAME1</b></dt> 
<dd>Primary name of the sample (e.g. &quot;Violin&quot;). <p>This is not interpreted for sample mapping, but it will be used to assemble the final sample name inside the GigaStudio (.gig) file.</p> <p>You may use <b>--regex-name1</b> to override this part of the naming scheme.</p>  </dd> 
<dt><b> NAME2</b></dt> 
<dd>Secondary name of the sample (e.g. &quot;Cresc&quot;). <p>This is currently ignored, but might be used in future.</p> <p>You may use <b>--regex-name2</b> to override this part of the naming scheme.</p>  </dd> 
<dt><b> VELOCITY_NR</b></dt> 
<dd>MIDI Velocity number of the sample (e.g. &quot;18&quot;). <p>This information will be used to automatically create velocity splits.</p> <p>You may use <b>--regex-velocity-nr</b> to override this part of the naming scheme.</p>  </dd> 
<dt><b> NOTE_NR</b></dt> 
<dd>MIDI Note number of the sample (e.g. &quot;021&quot; for note a-1). <p>This information will be used to automatically map the sample to a region on the keyboard. The sample's root note (a.k.a. &quot;unity note&quot;) is taken directly from the .wav file content, however if the .wav file content does not contain a root note information then <b> NOTE_NR</b> is used as root note as well.</p> <p>You may use <b>--regex-note-nr</b> to override this part of the naming scheme.</p>  </dd> 
<dt><b> NOTE_NAME</b></dt> 
<dd>Note name of the sample (e.g. &quot;a-1&quot;). <p>This is not interpreted for sample mapping, but it will be used to assemble the final sample name inside the GigaStudio (.gig) file.</p> <p>You may use <b>--regex-note-name</b> to override this part of the naming scheme.</p>  </dd>
</dl>
<p>This tool utilizes the <i>regular expressions</i> library provided by C++ (introduced with the C++11 standard revision). Each custom regular expression (abbreviated as 'RegEx' from now on below) passed to one of the <b>--regex-*</b> options must contain <b>exactly one</b> active RegEx 'capture group' which is denoted in regular expressions by a pair of round brackets like:</p>
<p><b>(PATTERN)</b></p>
<p>So the 'capture group' marks the portion in the overall filename string that is going to be exctracted for the respective component of the filename schema. If additional RegEx group(s) are needed to build the overall RegEx pattern, then those other group(s) must be defined as 'passive groups' denoted in RegEx patterns by an additional question mark and colon like this:</p>
<p><b>(?:PATTERN)</b></p>
<p>Keep in mind that RegEx scanners behave 'greedy' by default, which means by default they try to match the longest string possible according to your defined RegEx pattern. If that's not desired then you may either override the required parts of your RegEx pattern to behave 'non-greedy' such that those parts would match for the shortest string possible instead, or alternatively consider using the RegEx 'alternation' operator, which is denoted in regular expressions by a vertical bar character like:</p>
<p><b>PATTERN1|PATTERN2|PATTERN3</b></p>
<p>The RegEx 'alternation' operator is sometimes more intuitive, because it tries to match the provided patterns strictly in order from left to right. So it would first try to match the first pattern, and only if no match with the first pattern was possible (independent of string length) it would then try to match the second pattern, and so on.</p>
 <h2>SEE ALSO</h2>
<p><b>gig2mono(1),</b> <b>gigextract(1),</b> <b>gigdump(1),</b> <b>gigmerge(1)</b> <b>korg2gig(1)</b></p>
 <h2>BUGS</h2>
<p>Check and report bugs at http://bugs.linuxsampler.org</p> <h2>Author</h2>
<p>Application and manual page written by Christian Schoenebeck &lt;cuse@users.sf.net&gt;</p>
