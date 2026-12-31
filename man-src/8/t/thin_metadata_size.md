---
title: "thin_metadata_size(8)"
name: "thin_metadata_size"
section: "8"
letter: "t"
url: "/docs/linux/man/8-thin_metadata_size/"
description: "thin_metadata_size – thin provisioning metadata device/file size calculator."
---

<p><b>thin_metadata_size </b>- thin provisioning metadata device/file size calculator. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>thin_metadata_size [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>thin_metadata_size</b> calculates the size of the thin provisioning metadata based on the block size of the thin provisioned devices, the size of the thin provisioning pool and the maximum number of all thin provisioned devices and snapshots. Because thin provisioning pools are holding widely variable contents, this tool is needed to provide sensible initial default size.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b><b>-b</b>, <b>--block-size</b> {BLOCKSIZE[bskKmMgGtTpPeEzZyY]}</b></dt> 
<dd>Set block size.</dd>
</dl>

<pre>    Block size of thin provisioned devices in units of bytes, sectors,
    kibibytes, kilobytes, ... respectively. Default is in sectors without a
    block size unit specifier. Size/number option arguments can be followed by
    unit specifiers in short one character and long form (eg. -b1m or
    -b1mebibytes).
</pre>
<dl> 
<dt><b><b>-s</b>, <b>--pool-size</b> {POOLSIZE[bskKmMgGtTpPeEzZyY]}</b></dt> 
<dd>Set pool size.</dd>
</dl>

<pre>    Thin provisioning pool size in units of bytes, sectors, kibibytes,
    kilobytes, ... respectively. Default is in sectors without a pool size
    unit specifier.
</pre>
<dl> 
<dt><b><b>-m</b>, <b>--max-thins</b> {count[bskKmMgGtTpPeEzZyY]}</b></dt> 
<dd>Set max thins.</dd>
</dl>

<pre>    Maximum sum of all thin provisioned devices and snapshots. Unit identifier
    supported to allow for convenient entry of large quantities, eg. 1000000 =
    1M. Default is absolute quantity without a number unit specifier.
</pre>
<p><b>-u</b>, <b>--unit</b> {bskKmMgGtTpPeEzZyY}</p>

<pre>    Output unit specifier in units of bytes, sectors, kibibytes, kilobytes, ...
    respectively. Default is in sectors without an output unit specifier.
</pre>
<dl> 
<dt><b><b>-n</b>, <b>--numeric-only</b> {short|long}</b></dt> 
<dd>Limit output to just the size number.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Calculates the thin provisioning metadata device size for block size 64 kibibytes, pool size 1 tebibytes and maximum number of thin provisioned devices and snapshots of 1000 in units of sectors with long output:</p>

<pre>    $ thin_metadata_size -b64k -s1t -m1000
</pre><p>Or (using the long <i>options</i> instead) for block size 1 gibibyte, pool size 1 petabyte and maximum number of thin provisioned devices and snapshots of 1 million with numeric-only output in units of gigabytes:</p>
<pre>    $ thin_metadata_size --block-size=1g --pool-size=1P --max-thins=1M --unit=G --numeric-only
</pre><p>Same as before (1g, 1P, 1M, numeric-only) but with unit specifier character appended:</p>
<pre>    $ thin_metadata_size --block-size=1gibi --pool-size=1petabytes --max-thins=1mega --unit=G --numeric-only=short
</pre><p>Or with unit specifier string appended:</p>
<pre>    $ thin_metadata_size --block-size=1gibi --pool-size=1petabytes --max-thins=1mega --unit=G -nlong
</pre> <h2>DIAGNOSTICS</h2>
<p><b>thin_metadata_size</b> returns an exit code of 0 for success or 1 for error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-thin_dump/">thin_dump</a></b>(8), <b><a href="/docs/linux/man/8-thin_check/">thin_check</a></b>(8), <b><a href="/docs/linux/man/8-thin_repair/">thin_repair</a></b>(8), <b><a href="/docs/linux/man/8-thin_restore/">thin_restore</a></b>(8), <b><a href="/docs/linux/man/8-thin_rmap/">thin_rmap</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Joe Thornber &lt;ejt@redhat.com&gt;, Heinz Mauelshagen &lt;HeinzM@RedHat.com&gt;</p>
