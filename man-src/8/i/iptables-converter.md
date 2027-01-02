---
title: "iptables-converter(8)"
name: "iptables-converter"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iptables-converter/"
description: "iptables-converter – program to convert iptables commands from file to iptables-restore format"
---

<p>iptables-converter – program to convert iptables commands from file to iptables-restore format</p>
 <h2>SYNOPSIS</h2>
<pre><code>iptables-converter [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>iptables-converter</b> takes a regular file containing a series of iptables invocations and converts such a sequence to a format compatible with the <b>iptables-restore</b> command. No attempt is made to reorder the sequence of the commands, especially nothing in the input is interpreted in any way. All input lines not starting with &quot;iptables&quot; or &quot;/sbin/iptables&quot; are ignored. Any input lines starting with &quot;#&quot; are treated as comments and therefore are ignored.</p>

<p>If <b>iptables-converter</b> is run without any arguments, it tries to read a file named <b>rules</b> in workdir. Output is written to <b>stdout</b> That's the tribute to my way of doing.</p>

<p>Something needs to be mentioned: <b>iptables -E</b> intellectually still is an unsolved problem and not implemented for now, sorry. Thank you for any hints of how to do it, I can't imagine because of some lacks in my brain.</p>
 <h2>EXIT STATUS</h2>
<p>Normally iptables-converter returns a value of 0. In accidental case of <b>errors</b> exit status 1 is returned. For example, if there are shell variables or shell functions in the inputfile, these are treated as error, which is reported. To avoid these, execute your scripts and feed their output as a file to iptables-converter.</p>
 <h2>VERSIONS</h2>
<p>iptables-converter <b>should</b> be compatibe to any iptables implementations out in the wild. If not, keep me informed, thanks. I'll do my very best.</p>
 <h2>OPTIONS</h2>
<p><b>-d filename</b> or <b>--dest-file=Destinationfile</b> This options argument defines the destination filename, where the output is written to. If omitted, output is written to <b>stdout</b> for your convienience and nowhere else. So you can inspect it and write to file for later feeding the iptables-restore command.</p>
<p><b>-s filename</b> or <b>--source-file=Sourcefile</b> This options argument names the source file, where input is read from. If omitted, the default filename is &quot;rules&quot;.</p>
<p><b>--sloppy</b> This indicates '-N UserChain' is not required prior to mentioning any UserChain input or append, the chain is build on the fly. It was build in for special user request.</p>
 <h2>AUTHOR</h2>
<p>Johannes Hubertz &lt;johannes@hubertz.de&gt; wrote this from 2013 to 2018. Any comments welcome anytime.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8) <b><a href="/docs/linux/man/8-iptables-save/">iptables-save</a></b>(8) <b><a href="/docs/linux/man/8-iptables-restore/">iptables-restore</a></b>(8)</p>
