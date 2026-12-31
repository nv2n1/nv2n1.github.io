---

title: "oggz-dump(1)"
name: "oggz-dump"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggz-dump/"
description: "oggz-dump – Hexdump packets of an Ogg file, or revert an Ogg file from such a hexdump"
---

<p>oggz-dump – Hexdump packets of an Ogg file, or revert an Ogg file from such a hexdump</p>
 <h2>SYNOPSIS</h2>
<p>oggz-dump [-b | --binary ] [-x | --hexadecimal ] [-n | --new ] [-o filename | --output filename ] [-c content-type | --content-type content-type ] [-s serialno | --serialno serialno ] [-O | --hide-offset ] [-S | --hide-serialno ] [-G | --hide-granulepos ] [-P | --hide-packetno ] filename</p><p>oggz-dump [-r | --revert ] [-o filename | --output filename ] filename</p><p>oggz-dump [-h | --help ] [-v | --version ]</p><h2>Description</h2>
<p><b>oggz-dump</b> generates a hexadecimal or binary dump of packets in an Ogg file, or creates an Ogg file from a hexadecimal oggz-dump file.</p>
 <h2>Options</h2>
<p><b>oggz-dump</b> accepts the following options:</p>
 <h3>Dump format options</h3>
<dl> 
<dt>-b, --binary</dt> 
<dd>Generate a binary dump of each packet  </dd> 
<dt>-x, --hexadecimal</dt> 
<dd>Generate a hexadecimal dump of each packet  </dd>
</dl> <h3>Filtering options</h3>
<dl> 
<dt>-n, --new</dt> 
<dd>Only dump the first packet of each new logical bitstream found; for correctly formed Ogg files, this dumps only the beginning-of-stream packets.  </dd> 
<dt>-c <b>content-type</b>, --content-type <b>content-type</b></dt> 
<dd>Dump only the logical bitstreams for a specific <b>content-type</b>. Run <b>oggz-known-codecs</b><b>(1)</b> for a full list of codecs known by the installed version of oggz.  </dd> 
<dt>-s <b>serialno</b>, --serialno <b>serialno</b></dt> 
<dd>Dump only the logical bitstream with specified <b>serialno</b>.  </dd> 
<dt>-O, --hide-offset</dt> 
<dd>Hide the byte offset field of the preamble for each packet dumped. This is particularly useful in conjunction with <b>oggzdiff</b><b>(1)</b> when comparing Ogg bitstreams that differ only in page structure.  </dd> 
<dt>-S, --hide-serialno</dt> 
<dd>Hide the serialno field of the preamble for each packet dumped. This is particularly useful in conjunction with <b>oggzdiff</b><b>(1)</b> when comparing Ogg bitstreams that differ only in serialno assignment.  </dd> 
<dt>-G, --hide-granulepos</dt> 
<dd>Hide the granulepos field of the preamble for each packet dumped.  </dd> 
<dt>-P, --hide-packetno</dt> 
<dd>Hide the packetno field of the preamble for each packet dumped.  </dd>
</dl> <h3>Mode options</h3>
<dl> 
<dt>-r, --revert</dt> 
<dd>Revert an oggz-dump. Generates an Ogg bitstream as prescribed in the input oggz-dump.  </dd> 
 
<dd>The serialno, granulepos and packetno fields of the packet preambles in the oggz-dump, as well as any bos or eos markers if present, are used to structure the packets into logical bitstreams. Hence it is advised that the original input oggz-dump not be generated with any hiding filters.  </dd> 
 
<dd>Only the hexadecimal data columns of the input oggz-dump are parsed when generating Ogg packet data; the printable character representation is ignored.  </dd>
</dl> <h3>Miscellaneous options</h3>
<dl> 
<dt>-o <b>filename</b>, --output <b>filename</b></dt> 
<dd>Write output to the specified <b>filename</b> instead of printing it to standard output.  </dd> 
<dt>-h, --help</dt> 
<dd>Display usage information and exit.</dd> 
<dt>-v, --version</dt> 
<dd>Output version information and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Dump all bitstreams in file.ogg:</p>

<p>oggz dump file.ogg</p>
<p>Dump only the Theora bitstream in file.ogv:</p>

<p>oggz dump -c theora file.ogv</p>
 <h2>AUTHOR</h2>
<p>Conrad Parker November 17, 2003;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003 CSIRO Australia</p>
 <h2>SEE ALSO</h2>
<p><b>oggz-diff</b><b>(1)</b>, <b>hogg</b><b>(1)</b> <b>xxd</b><b>(1)</b>, <b>hexdump</b><b>(1)</b></p>
