---

title: "oggz-dump(1)"
name: "oggz-dump"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggz-dump/"
description: "oggz-dump — Hexdump packets of an Ogg file, or revert an Ogg file from such a hexdump"
---

<p> oggz-dump &#8212; Hexdump packets of an Ogg file, or revert an Ogg file from such a hexdump<br/>
&nbsp;</p>
<h2>SYNOPSIS</h2>
<p> <code>oggz-dump</code> [-b | --binary ] [-x | --hexadecimal ] [-n | --new ] [-o <code>filename</code> | --output <code>filename</code> ] [-c <code>content-type</code> | --content-type <code>content-type</code> ] [-s <code>serialno</code> | --serialno <code>serialno</code> ] [-O | --hide-offset ] [-S | --hide-serialno ] [-G | --hide-granulepos ] [-P | --hide-packetno ] filename </p>
<p> <code>oggz-dump</code> [-r | --revert ] [-o <code>filename</code> | --output <code>filename</code> ] filename </p>
<p> <code>oggz-dump</code> [-h | --help ] [-v | --version ]</p>
<h2>Description</h2>
<p> <code>oggz-dump</code> generates a hexadecimal or binary dump of packets in an Ogg file, or creates an Ogg file from a hexadecimal oggz-dump file.<br/>
&nbsp;</p>
<h2>Options</h2>
<p> <code>oggz-dump</code> accepts the following options:<br/>
&nbsp;</p>
<h3>Dump format options</h3>
<dl>
<dt>-b, --binary</dt>
<dd> Generate a binary dump of each packet<br/>
&nbsp;</dd>
<dt>-x, --hexadecimal</dt>
<dd> Generate a hexadecimal dump of each packet<br/>
&nbsp;</dd></dl>
<h3>Filtering options</h3>
<dl>
<dt>-n, --new</dt>
<dd> Only dump the first packet of each new logical bitstream found; for correctly formed Ogg files, this dumps only the beginning-of-stream packets.<br/>
&nbsp;</dd>
<dt>-c <code>content-type</code>, --content-type <code>content-type</code></dt>
<dd> Dump only the logical bitstreams for a specific <code>content-type</code>. Run <code><a href="/docs/linux/man/1-oggz-known-codecs/">oggz-known-codecs</a></code><code>(1)</code> for a full list of codecs known by the installed version of oggz.<br/>
&nbsp;</dd>
<dt>-s <code>serialno</code>, --serialno <code>serialno</code></dt>
<dd> Dump only the logical bitstream with specified <code>serialno</code>.<br/>
&nbsp;</dd>
<dt>-O, --hide-offset</dt>
<dd> Hide the byte offset field of the preamble for each packet dumped. This is particularly useful in conjunction with <code>oggzdiff</code><code>(1)</code> when comparing Ogg bitstreams that differ only in page structure.<br/>
&nbsp;</dd>
<dt>-S, --hide-serialno</dt>
<dd> Hide the serialno field of the preamble for each packet dumped. This is particularly useful in conjunction with <code>oggzdiff</code><code>(1)</code> when comparing Ogg bitstreams that differ only in serialno assignment.<br/>
&nbsp;</dd>
<dt>-G, --hide-granulepos</dt>
<dd> Hide the granulepos field of the preamble for each packet dumped.<br/>
&nbsp;</dd>
<dt>-P, --hide-packetno</dt>
<dd> Hide the packetno field of the preamble for each packet dumped.<br/>
&nbsp;</dd></dl>
<h3>Mode options</h3>
<dl>
<dt>-r, --revert</dt>
<dd> Revert an oggz-dump. Generates an Ogg bitstream as prescribed in the input oggz-dump.<br/>
&nbsp;</dd>
<dd> The serialno, granulepos and packetno fields of the packet preambles in the oggz-dump, as well as any bos or eos markers if present, are used to structure the packets into logical bitstreams. Hence it is advised that the original input oggz-dump not be generated with any hiding filters.<br/>
&nbsp;</dd>
<dd> Only the hexadecimal data columns of the input oggz-dump are parsed when generating Ogg packet data; the printable character representation is ignored.<br/>
&nbsp;</dd></dl>
<h3>Miscellaneous options</h3>
<dl>
<dt>-o <code>filename</code>, --output <code>filename</code></dt>
<dd> Write output to the specified <code>filename</code> instead of printing it to standard output.<br/>
&nbsp;</dd>
<dt>-h, --help</dt>
<dd> Display usage information and exit.</dd>
<dt>-v, --version</dt>
<dd> Output version information and exit. </dd>
</dl>
<h2>EXAMPLES</h2>
<p> Dump all bitstreams in file.ogg: </p>
<dl>
<dd> <tt>oggz dump file.ogg</tt></dd></dl>
<p> Dump only the Theora bitstream in file.ogv: </p>
<dl>
<dd> <tt>oggz dump -c theora file.ogv</tt></dd></dl>
<h2>AUTHOR</h2>
<p> Conrad Parker November 17, 2003;</p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2003 CSIRO Australia<br/>
&nbsp;</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-oggz-diff/">oggz-diff</a></code><code>(1)</code>, <code>hogg</code><code>(1)</code> <code><a href="/docs/linux/man/1-xxd/">xxd</a></code><code>(1)</code>, <code><a href="/docs/linux/man/1-hexdump/">hexdump</a></code><code>(1)</code> </p>
