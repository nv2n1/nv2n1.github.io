---

title: "cckddiag(1)"
name: "cckddiag"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cckddiag/"
description: "cckddiag – Hercules CCKD DASD diagnostic tool"
---

<p><b>cckddiag</b> - Hercules CCKD DASD diagnostic tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>cckddiag [options...] filename</code></pre><h2>DESCRIPTION</h2>
<p>Hercules support tool used to assist in the diagnosis of CCKD DASD problems. Operates on Hercules CCKD DASD volumes in read-only mode, and displays various information contained in CCKD DASD files. Effective usage requires internal knowledge of Hercules CCKD DASD files.</p>
 <h2>OPTIONS</h2>
<p>The following options are used to specify which portions of the CCKD DASD file are to be displayed. Options may not be combined; for example, -cd1 is not a valid option. Surround each option by blank(s).</p>
<p>Argument numbers may be specified either in decimal or hexadecimal. If the number begins with the characters 0x the number is presumed to be hexadecimal; else the number is presumed to be decimal. No numeric overflow checking is done, the user is assumed (!) to know what they're doing.</p>
<p>Options are divided into three categories: <b>global options</b>, <b>track-related</b> <b>options</b>, and <b>the offset option</b>.</p>
 <h2>Global options</h2> <h3>filename</h3>
<p>specifies the Hercules CCKD DASD filename (sometimes referred to as the DASD image file)</p> <h3>-v</h3>
<p>display version and exit</p> <h3>-d</h3>
<p>display DEVHDR</p> <h3>-c</h3>
<p>display CDEVHDR</p> <h3>-1</h3>
<p>display L1TAB (note this option is a numeric one)</p> <h3>-g</h3>
<p>enable debug output</p>
 <h2>Track-related options</h2>
<p>To direct cckddiag to a specific track, two options are provided: -a and -r. The remaining track-related options describe the kind of output desired. The TRKHDR for the track is displayed for all track-related options.</p> <h3>-a cc hh</h3>
<p>display <b>absolute</b> CCHH data - where <b>cc</b> and <b>hh</b> are respectively the cylinder number (relative zero), and the head number (relative zero).</p> <h3>-r tt</h3>
<p>display <b>relative</b> track data - where <b>tt</b> is the track number (relative zero).</p> <h3>-2</h3>
<p>display L2TAB - requires a corresponding -a or -r specification to direct cckddiag to a specific track.</p> <h3>-t</h3>
<p>display track data - displays the COUNT, KEY, and DATA record summaries for the data residing on the indicated track.</p> <h3>-x</h3>
<p>hex display track key/data - displays the KEY and DATA records' contents in hexadecimal display format for the indicated track. Some repetitive data may be omitted from the hex display output.</p>
 <h2>Offset option</h2>
<p>This option provides the ability to examine any portion of the CCKD file, as an alternative to track specification.</p> <h3>-o oo ll</h3>
<p>hex display data at offset <b>oo</b> of length <b>ll</b>.</p>
 <h2>SEE ALSO</h2>
<dl> 
<dt><a href="/docs/linux/man/4-cckd/">cckd</a>(4)</dt> 
 
<dt>http://www.hercules-390.org/ the Hercules emulator homepage.</dt> 
 
<dt>http://www.hercules-390.org/cckddasd.html which describes</dt> 
<dd>the Hercules CCKD DASD facility.  </dd>
</dl> <h2>HISTORY</h2>
<p>2003-02-07 originally written by James M. Morrison</p>
