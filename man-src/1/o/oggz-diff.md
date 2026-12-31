---

title: "oggz-diff(1)"
name: "oggz-diff"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggz-diff/"
description: "oggz-diff – Hexdump the packets of two Ogg files and output differences"
---

<p>oggz-diff – Hexdump the packets of two Ogg files and output differences</p>
 <h2>SYNOPSIS</h2>
<p>oggz-diff [options] [OGGZDUMP_OPTIONS] [DIFF_OPTIONS] file1.ogg file2.ogg</p><p>options: [--verbose ] [-v | --version ] [-h | --help ]</p><p>OGGZDUMP_OPTIONS: [-b | --binary ] [-x | --hexadecimal ] [-c content-type | --content-type content-type ] [-s serialno | --serialno serialno ] [-O | --hide-offset ] [-S | --hide-serialno ] [-G | --hide-granulepos ] [-P | --hide-packetno ]</p><p>DIFF_OPTIONS: [-q | --brief ] [-C NUM | --context[=NUM] ] [-u | -U NUM | --unified[=NUM] ] [-e | --ed ] [--normal ] [--rcs ] [-y | --side-by-side ] [-l | --paginate ]</p><h2>Description</h2>
<p><b>oggz-diff</b> is a <b>sh</b> script which uses <b>oggz-dump</b> to generate hexadecimal packet dumps of each input file, then outputs the difference between these dumps using <b>diff</b>.</p>
 <h2>Options</h2>
<p><b>oggz-diff</b> forwards a subset of options accepted by <b>oggz-dump</b> and <b>diff</b>. See <b>oggz-dump</b><b>(1)</b> and <b>diff</b><b>(1)</b> for more detail.</p>
 <h3>oggz-dump format options</h3>
<dl> 
<dt>-b, --binary</dt> 
<dd>Generate a binary dump of each packet  </dd> 
<dt>-x, --hexadeciaml</dt> 
<dd>Generate a hexadecimal dump of each packet  </dd>
</dl> <h3>oggz-dump filtering options</h3>
<dl> 
<dt>-c <b>content-type</b>, --content-type <b>content-type</b></dt> 
<dd>Dump only the logical bitstreams for a specific <b>content-type</b>. Run <b>oggz-known-codecs</b><b>(1)</b> for a full list of codecs known by the installed version of oggz.  </dd> 
<dt>-s <b>serialno</b>, --serialno <b>serialno</b></dt> 
<dd>Dump only the logical bitstream with specified <b>serialno</b>.  </dd> 
<dt>-O, --hide-offset</dt> 
<dd>Hide the byte offset field of the preamble for each packet dumped. This is particularly useful when comparing Ogg bitstreams that differ only in page structure.  </dd> 
<dt>-S, --hide-serialno</dt> 
<dd>Hide the serialno field of the preamble for each packet dumped. This is particularly useful when comparing Ogg bitstreams that differ only in serialno assignment.  </dd> 
<dt>-G, --hide-granulepos</dt> 
<dd>Hide the granulepos field of the preamble for each packet dumped.  </dd> 
<dt>-P, --hide-packetno</dt> 
<dd>Hide the packetno field of the preamble for each packet dumped.  </dd>
</dl> <h3>diff options</h3>
<p>The -w (--ignore-all-space) option to <b>diff</b> 	is always implied.</p>

<dl> 
<dt>-q, --brief</dt> 
<dd>Output only whether files differ.  </dd> 
<dt>-C <b>NUM</b>, --context[=<b>NUM</b>]</dt> 
<dd>Output NUM lines of copied context.  </dd> 
<dt>-u, -U <b>NUM</b>, --unified[=<b>NUM</b>]</dt> 
<dd>Output NUM (default 3) lines of unified context.  </dd> 
<dt>-e, --ed</dt> 
<dd>Output an ed script.  </dd> 
<dt>--normal</dt> 
<dd>Output a normal diff.  </dd> 
<dt>--rcs</dt> 
<dd>Output an RCS format diff.  </dd> 
<dt>-y, --side-by-side</dt> 
<dd>Output in two columns.  </dd> 
<dt>-l, --paginate</dt> 
<dd>Pass the output through <b>pr</b> to paginate it.  </dd>
</dl> <h3>Miscellaneous options</h3>
<dl> 
<dt>--verbose</dt> 
<dd>Display verbose messages.</dd> 
<dt>-v, --version</dt> 
<dd>Display version information and exit.</dd> 
<dt>-h, --help</dt> 
<dd>Display usage information and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Conrad Parker</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003 CSIRO Australia</p>
 <h2>SEE ALSO</h2>
<p><b>oggz-dump</b><b>(1)</b>, <b>diff</b><b>(1)</b>, <b>patch</b><b>(1)</b></p>
