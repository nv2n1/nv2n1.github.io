---

title: "pngnq(1)"
name: "pngnq"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pngnq/"
description: "pngnq – quantize png images"
---

<p>pngnq – quantize png images</p> <h2>SYNOPSIS</h2>
<pre><code>pngnq [-vfhV][-s sample_factor ][-Q dither ][-g gamma ][-e extension ][-d dir ][-n colors ][ inputfiles ]</code></pre><h2>DESCRIPTION</h2>
<p><b>pngnq</b> quantizes a 32-bit RGBA PNG image to an 8 bit RGBA palette PNG using the neuquant algorithm. The output file name is the input file name extended with &quot;-nq8.png&quot; or a specified extension.</p>
<p>The &quot;input files&quot; defaults to standard input if not specified. If standard input is being processed the output is sent to standard output.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d dir</dt> 
<dd>Tells pngnq to put output files in a directory other than the one the input files are in.</dd> 
<dt>-e extension</dt> 
<dd>Specifies the new filename extension. Defaults to &quot;-nq8.png&quot;. Pngnq drops .png from the original filenames. If you set the argument of the -e option to .png and choose the -f option the input file will be overwritten.</dd> 
<dt>-f</dt> 
<dd>Force overwriting of files.</dd> 
<dt>-g gamma</dt> 
<dd>Set the image gamma correction. If not present, uses the png file's gamma or defaults to 1.0.</dd> 
<dt>-h</dt> 
<dd>Print program help.</dd> 
<dt>-n colors</dt> 
<dd>Specifies the number of colors to quantize to. Defaults to 256 which is the maximum. The minimum here is 2.</dd> 
<dt>-Q dither</dt> 
<dd>Choose a dithering method: n = no dither (default), f = Floyd Steinberg dithering.</dd> 
<dt>-s sample factor</dt> 
<dd>Sample factor. The neuquant algorithm samples pixels stepping by this value. The default value of 3 gives good results. Higher values sample less of the image pixels and thus are faster but less accurate. A factor of 1 samples every image pixel.</dd> 
<dt>-v</dt> 
<dd>Verbose mode. Prints status messages.</dd> 
<dt>-V</dt> 
<dd>Print version number and library versions.  </dd>
</dl> <h2>BUGS</h2>
<p>Does not deal correctly with greyscale alpha images with low bit depths, but these wont benefit from quantizing.</p>
 <h2>AUTHOR</h2>
<p>Stuart Coyle &lt;stuart.coyle@gmail.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-png/">png</a>(5)</b></p>
