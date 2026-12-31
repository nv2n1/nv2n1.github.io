---

title: "oggz-rip(1)"
name: "oggz-rip"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggz-rip/"
description: "oggz-rip – Extract one or more logical bitstreams from an Ogg file."
---

<p>oggz-rip – Extract one or more logical bitstreams from an Ogg file.</p>
 <h2>SYNOPSIS</h2>
<p>oggz-rip [-o filename | --output filename] filename</p><p>oggz-rip [-h | --help] [-v | --version]</p><h2>DESCRIPTION</h2>
<p><b>oggz-rip</b> extracts one or more tracks from an Ogg file. In Ogg terminology, <b>oggz-rip</b> extracts one or more logical bitstreams.</p>
<p>For example, to extract just the Vorbis audio track from any Ogg file:</p>
<p><b>oggz-rip -c vorbis input.ogx &gt; output.ogg</b></p>
<p>This will remove any other tracks: Skeleton, Theora, image, etc. The output will be a valid Ogg Vorbis I file, suitable for use on hardware players that do not support multiplexed (ie. multi-track) Ogg files.</p>
<p>If the input file contains multiple bitstreams of the desired type, then they can be selected by serialno with the <b>-s</b> option. Use <b>oggz-info</b> to view the serialno of each track in a file.</p>
 <h2>OPTIONS</h2>
<p><b>oggz-rip</b> accepts the following options:</p>
 <h3>Miscellaneous options</h3>
<dl> 
<dt><b>-o, --output </b><i>filename</i></dt> 
<dd>Write output to the specified <i>filename</i> instead of printing it to standard output.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display usage information and exit.  </dd> 
<dt><b>-v, --version</b></dt> 
<dd>Output version information and exit.  </dd>
</dl> <h3>Filter options</h3>
<p>These options can be used multiple times. Pages matching ANY of the filter options will be included into the output.</p>

<dl> 
<dt><b>-s, --serialno </b><i>serialno</i></dt> 
<dd>Output streams with given serialno.  </dd> 
<dt><b>-i, --stream-index </b><i>index</i></dt> 
<dd>Filter by stream index. These are assigned to streams in the order of their BOS pages, starting at 0.  </dd> 
<dt><b>-c, --content-type </b><i>content-type</i></dt> 
<dd>Filter by content-type. Run <b><a href="/docs/linux/man/1-oggz-known-codecs/">oggz-known-codecs</a></b>(1) for a full list of codecs known by the installed version of oggz.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Extract all bitstreams from file.ogg:</p>

<p>oggz rip -o output.ogg file.ogg</p>
<p>Extract only the Theora bitstream from file.ogv:</p>

<p>oggz rip -c theora -o output.ogv file.ogv</p>
 <h2>AUTHOR</h2>
<p>David Kuehling January 1, 2005;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005 CSIRO Australia</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-oggz-merge/">oggz-merge</a></b>(1), <b><a href="/docs/linux/man/1-oggz-chop/">oggz-chop</a></b>(1), <b><a href="/docs/linux/man/1-oggz-dump/">oggz-dump</a></b>(1), <b><a href="/docs/linux/man/1-oggz-diff/">oggz-diff</a></b>(1), <b>hogg</b>(1)</p>
