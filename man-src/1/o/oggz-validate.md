---

title: "oggz-validate(1)"
name: "oggz-validate"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggz-validate/"
description: "oggz-validate – Validate the Ogg framing of one or more files"
---

<p>oggz-validate – Validate the Ogg framing of one or more files</p>
 <h2>SYNOPSIS</h2>
<p>oggz-validate [-M num | --max-errors num ] [-p | --prefix ] [-s | --suffix ] [-P | --partial ] filename ...</p><p>oggz-validate [-h | --help ] [-v | --version ]</p><h2>Description</h2>
<p><b>oggz-validate</b> validates the Ogg framing of one or more Ogg files.</p>
<p><b>oggz-validate</b> detects the following errors in Ogg framing:</p>

<dl> 
<dt> •</dt> 
<dd>File contains no Ogg packets</dd> 
<dt> •</dt> 
<dd>Packets out of order</dd> 
<dt> •</dt> 
<dd>Packet belongs to unknown serialno</dd> 
<dt> •</dt> 
<dd>Granulepos decreasing within track</dd> 
<dt> •</dt> 
<dd>Multiple bos pages</dd> 
<dt> •</dt> 
<dd>Multiple eos pages</dd> 
<dt> •</dt> 
<dd>eos marked but no bos</dd> 
<dt> •</dt> 
<dd>Missing eos packets</dd> 
<dt> •</dt> 
<dd>eos marked on page with no completed packets</dd> 
<dt> •</dt> 
<dd>Granulepos on page with no completed packets</dd> 
<dt> •</dt> 
<dd>Theora video bos page after audio bos page</dd> 
<dt> •</dt> 
<dd>Terminal header page has non-zero granulepos</dd> 
<dt> •</dt> 
<dd>Terminal header page contains non-header packet</dd> 
<dt> •</dt> 
<dd>Terminal header page contains non-header segment</dd>
</dl>
<p><b>oggz-validate</b> exits with status 0 if all files are valid Ogg files, and with status 1 if one or more errors are found.</p>
 <h2>Options</h2>
<p><b>oggz-validate</b> accepts the following options:</p>
 <h3>Error reporting options</h3>
<dl> 
<dt>-M <b>num</b>, --max-errors <b>num</b></dt> 
<dd>Exit after the specified number of errors. A value of 0 specifies no maximum.</dd> 
<dt>-p, --prefix</dt> 
<dd>Treat input as the prefix of a stream; suppress warnings about missing end-of-stream markers</dd> 
<dt>-s, --suffix</dt> 
<dd>Treat input as the suffix of a stream; suppress warnings about missing beginning-of-stream markers on the first chain</dd> 
<dt>-P, --partial</dt> 
<dd>Treat input as a the middle portion of a stream. Equivalent to both --prefix and --suffix</dd>
</dl> <h3>Miscellaneous options</h3>
<dl> 
<dt>-h, --help</dt> 
<dd>Display usage information and exit.</dd> 
<dt>-v, --version</dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Conrad Parker April 3, 2005;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005 CSIRO Australia</p>
 <h2>SEE ALSO</h2>
<p><b>oggz-sort</b><b>(1)</b>, <b>oggz-dump</b><b>(1)</b>, <b>oggz-info</b><b>(1)</b></p>
