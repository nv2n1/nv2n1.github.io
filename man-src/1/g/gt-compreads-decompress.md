---
title: "gt-compreads-decompress(1)"
name: "gt-compreads-decompress"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-compreads-decompress/"
description: "gt-compreads-decompress – Decodes a file of compressed reads."
---

<p>gt-compreads-decompress – Decodes a file of compressed reads.</p> <h2>SYNOPSIS</h2>
<pre><code>gt compreads decompress [option ...] (-file file)</code></pre><h2>DESCRIPTION</h2>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-descs</b> [<i>yes|no</i>]</p>
<p>enable description decoding (default: no)</p>
<p><b>-file</b> [<i>string</i>]</p>
<p>specify base name of files containing HCR. (default: undefined)</p>
<p><b>-name</b> [<i>string</i>]</p>
<p>specify base name for decoded hcr (suffix will be &quot;.fastq&quot;) (default: undefined)</p>
<p><b>-smap</b> [<i>string</i>]</p>
<p>specify file containing alphabetdescription (file must be an .al1 file). If &quot;-smap&quot; is not set, dna alphabet is used. (default: undefined)</p>
<p><b>-range</b> [<i>start</i> <i>end</i>]</p>
<p>decode multiple consecutive reads. If range is not specified, the entire file will be decoded. (default: undefined)</p>
<p><b>-width</b> [<i>value</i>]</p>
<p>set width of output, 0 disables formatting. line breaks in quality strings can cause problems with parsers, use with care (default: 0)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
