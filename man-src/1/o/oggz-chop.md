---

title: "oggz-chop(1)"
name: "oggz-chop"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggz-chop/"
description: "oggz-chop – Extract the part of an Ogg file between given start and/or end times."
---

<p>oggz-chop – Extract the part of an Ogg file between given start and/or end times.</p>
 <h2>SYNOPSIS</h2>
<p>oggz-chop [-o filename | --output filename ] [-s start_time | --start start_time ] [-e end_time | --end end_time ] [-k | --no-skeleton ] filename</p><p>oggz-chop [-h | --help ] [-v | --version ]</p><h2>Description</h2>
<p><b>oggz-chop</b> chops a section of an Ogg file. It correctly interprets the granulepos timestamps of Ogg CELT, CMML, Dirac, FLAC, Kate, Opus, PCM, Speex, Theora, Vorbis and VP8 bitstreams. Run <b>oggz-known-codecs</b><b>(1)</b> for a full list of codecs known by the installed version of oggz.</p>

<p>The output file contains copies of the headers of the input file, and all the codec data required to correctly decode the content between the start and end times specified on the commandline. For codecs with data dependencies like video keyframes, the keyframe prior to the starting time will be included in the output.</p>

<p>Note that <b>oggz-chop</b> operates by copying pages of Ogg data; it does not strip partial packets from the first or last data page included in the output. It does however ensure to set the end of stream flag on the last page of each logical bitstream.</p>

<p>Skeleton handling: By default, the output will contain a Skeleton track specifying the start of the chop as presentation time.</p>
 <h2>Options</h2>
<p><b>oggz-chop</b> accepts the following options:</p>
 <h3>Output options</h3>
<dl> 
<dt>-o <b>filename</b>, --output <b>filename</b></dt> 
<dd>Write output to the specified <b>filename</b> instead of printing it to standard output.  </dd> 
<dt>-s <b>start_time</b>, --start <b>start_time</b></dt> 
<dd>Specify the start time of the chopped section to output.  </dd> 
<dt>-e <b>end_time</b>, --end <b>end_time</b></dt> 
<dd>Specify the end time of the chopped section to output.  </dd> 
<dt>-k , --no-skeleton</dt> 
<dd>Do NOT include a Skeleton bitstream in the output.  </dd> 
<dt>-h, --help</dt> 
<dd>Display usage information and exit.</dd> 
<dt>-v, --version</dt> 
<dd>Output version information and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Extract the first minute of file.ogx:</p>

<p>oggz chop -e 1:00 file.ogx</p>
<p>Extract from the second to the fifth minute of file.ogx:</p>

<p>oggz chop -s 2:00 -e 5:00 -o output.ogx file.ogx</p>
<p>Extract, specifying SMPTE-25 frame offsets:</p>

<p>oggz chop -s smpte-25:00:02:03::12 -e smpte-25:00:05:02::04 -o output.ogv file.ogv</p>

 <h2>Server configuration</h2>
<p>The following configuration for Apache httpd will enable oggz-chop. As with most Apache directives, this may of course be restricted to particular Directories or Locations:</p>
<p>ScriptAlias /oggz-chop /usr/bin/oggz-chop</p>

<p>Action application/ogg /oggz-chop</p>
 <h3>HTTP/1.1 Cacheability</h3>
<p>oggz-chop generates Last-Modified HTTP headers, and responds correctly to If-Modified-Since conditional GET requests.</p>
 <h2>AUTHOR</h2>
<p>Conrad Parker February 25, 2008;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008 Annodex Association</p>
 <h2>SEE ALSO</h2>
<p><b>oggz-validate</b><b>(1)</b>, <b>oggz-merge</b><b>(1)</b>, <b>oggz-dump</b><b>(1)</b>, <b>hogg</b><b>(1)</b></p>
