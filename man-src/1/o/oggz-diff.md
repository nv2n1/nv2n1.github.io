---

title: "oggz-diff(1)"
name: "oggz-diff"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggz-diff/"
description: "oggz-diff — Hexdump the packets of two Ogg files and output differences"
---

<p> oggz-diff &#8212; Hexdump the packets of two Ogg files and output differences<br/>
&nbsp;</p>
<h2>SYNOPSIS</h2>
<p> <code>oggz-diff</code> [options] [OGGZDUMP_OPTIONS] [DIFF_OPTIONS] file1.ogg file2.ogg </p>
<p> <code>options:</code> [--verbose ] [-v | --version ] [-h | --help ] </p>
<p> <code>OGGZDUMP_OPTIONS:</code> [-b | --binary ] [-x | --hexadecimal ] [-c content-type | --content-type content-type ] [-s serialno | --serialno serialno ] [-O | --hide-offset ] [-S | --hide-serialno ] [-G | --hide-granulepos ] [-P | --hide-packetno ] </p>
<p> <code>DIFF_OPTIONS:</code> [-q | --brief ] [-C NUM | --context[=NUM] ] [-u | -U NUM | --unified[=NUM] ] [-e | --ed ] [--normal ] [--rcs ] [-y | --side-by-side ] [-l | --paginate ]</p>
<h2>Description</h2>
<p> <code>oggz-diff</code> is a <code>sh</code> script which uses <code>oggz-dump</code> to generate hexadecimal packet dumps of each input file, then outputs the difference between these dumps using <code>diff</code>.<br/>
&nbsp;</p>
<h2>Options</h2>
<p> <code>oggz-diff</code> forwards a subset of options accepted by <code>oggz-dump</code> and <code>diff</code>. See <code><a href="/docs/linux/man/1-oggz-dump/">oggz-dump</a></code><code>(1)</code> and <code><a href="/docs/linux/man/1-diff/">diff</a></code><code>(1)</code> for more detail.<br/>
&nbsp;</p>
<h3>oggz-dump format options</h3>
<dl>
<dt>-b, --binary</dt>
<dd> Generate a binary dump of each packet<br/>
&nbsp;</dd>
<dt>-x, --hexadeciaml</dt>
<dd> Generate a hexadecimal dump of each packet<br/>
&nbsp;</dd></dl>
<h3>oggz-dump filtering options</h3>
<dl>
<dt>-c <code>content-type</code>, --content-type <code>content-type</code></dt>
<dd> Dump only the logical bitstreams for a specific <code>content-type</code>. Run <code><a href="/docs/linux/man/1-oggz-known-codecs/">oggz-known-codecs</a></code><code>(1)</code> for a full list of codecs known by the installed version of oggz.<br/>
&nbsp;</dd>
<dt>-s <code>serialno</code>, --serialno <code>serialno</code></dt>
<dd> Dump only the logical bitstream with specified <code>serialno</code>.<br/>
&nbsp;</dd>
<dt>-O, --hide-offset</dt>
<dd> Hide the byte offset field of the preamble for each packet dumped. This is particularly useful when comparing Ogg bitstreams that differ only in page structure.<br/>
&nbsp;</dd>
<dt>-S, --hide-serialno</dt>
<dd> Hide the serialno field of the preamble for each packet dumped. This is particularly useful when comparing Ogg bitstreams that differ only in serialno assignment.<br/>
&nbsp;</dd>
<dt>-G, --hide-granulepos</dt>
<dd> Hide the granulepos field of the preamble for each packet dumped.<br/>
&nbsp;</dd>
<dt>-P, --hide-packetno</dt>
<dd> Hide the packetno field of the preamble for each packet dumped.<br/>
&nbsp;</dd></dl>
<h3>diff options</h3>
<p> The -w (--ignore-all-space) option to <code>diff</code> <tt>&nbsp;&nbsp;&nbsp;&nbsp;</tt>is always implied. </p>
<p>&nbsp;</p>
<dl>
<dt>-q, --brief</dt>
<dd> Output only whether files differ.<br/>
&nbsp;</dd>
<dt>-C <code>NUM</code>, --context[=<code>NUM</code>]</dt>
<dd> Output NUM lines of copied context.<br/>
&nbsp;</dd>
<dt>-u, -U <code>NUM</code>, --unified[=<code>NUM</code>]</dt>
<dd> Output NUM (default 3) lines of unified context.<br/>
&nbsp;</dd>
<dt>-e, --ed</dt>
<dd> Output an ed script.<br/>
&nbsp;</dd>
<dt>--normal</dt>
<dd> Output a normal diff.<br/>
&nbsp;</dd>
<dt>--rcs</dt>
<dd> Output an RCS format diff.<br/>
&nbsp;</dd>
<dt>-y, --side-by-side</dt>
<dd> Output in two columns.<br/>
&nbsp;</dd>
<dt>-l, --paginate</dt>
<dd> Pass the output through <code>pr</code> to paginate it.<br/>
&nbsp;</dd></dl>
<h3>Miscellaneous options</h3>
<dl>
<dt>--verbose</dt>
<dd> Display verbose messages.</dd>
<dt>-v, --version</dt>
<dd> Display version information and exit.</dd>
<dt>-h, --help</dt>
<dd> Display usage information and exit.</dd></dl>
<h2>AUTHOR</h2>
<p> Conrad Parker</p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2003 CSIRO Australia<br/>
&nbsp;</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-oggz-dump/">oggz-dump</a></code><code>(1)</code>, <code><a href="/docs/linux/man/1-diff/">diff</a></code><code>(1)</code>, <code><a href="/docs/linux/man/1-patch/">patch</a></code><code>(1)</code> </p>
