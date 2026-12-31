---

title: "wimlib-imagex-export(1)"
name: "wimlib-imagex-export"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wimlib-imagex-export/"
description: "wimexport – Export image(s) from a WIM archive"
---

<p>wimexport – Export image(s) from a WIM archive</p> <h2>SYNOPSIS</h2>
<pre><code>wimexport SRC_WIMFILE SRC_IMAGE DEST_WIMFILE
[DEST_IMAGE_NAME [DEST_IMAGE_DESC]] [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>wimexport</b>, or equivalently <b>wimlib-imagex export</b>, exports the specified image from <i>SRC_WIMFILE</i> into <i>DEST_WIMFILE</i>, optionally changing the image's name and/or description. If <i>DEST_WIMFILE</i> already exists, the image will be appended to it; otherwise, a new WIM archive will be created to contain the exported image.</p>
<p><i>SRC_IMAGE</i> specifies the image in <i>SRC_WIMFILE</i> to export. It may be the 1-based index of an image, the name of an image, or the keyword &quot;all&quot; to specify all images. You can use <b>wiminfo</b>(1) to list the images contained in <i>SRC_WIMFILE</i>.</p>
<p>If specified, <i>DEST_IMAGE_NAME</i> is the name to give the image being exported. The default is its name in <i>SRC_WIMFILE</i>. If specified, <i>DEST_IMAGE_NAME</i> must be either a name not already used in <i>DEST_WIMFILE</i>, or the empty string to leave the image unnamed. <i>DEST_IMAGE_NAME</i> cannot be specified if &quot;all&quot; images are being exported.</p>
<p>If specified, <i>DEST_IMAGE_DESC</i> is the description to give the image being exported. The default is its description in <i>SRC_WIMFILE</i>.</p>
<p><b>wimexport</b> supports exporting images from stand-alone WIMs as well as from split WIMs and delta WIMs. See <b>SPLIT WIMS</b>.</p>
<p><b>wimexport</b> also supports exporting images from a non-pipable WIM into a pipable WIM or vice versa, or from a non-solid WIM into a solid WIM or vice versa. It can also export a pipable WIM directly to standard output if <i>DEST_WIMFILE</i> is specified as &quot;-&quot;; see <b>--pipable</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--boot</b></dt> 
<dd>Mark the exported image as the &quot;bootable&quot; image of the WIM; or, if multiple images are being exported, make the image that was the bootable image of the source WIM also the bootable image of the destination WIM.</dd> 
<dt><b>--check</b></dt> 
<dd>Before exporting the image(s), verify the integrity of the source WIM, destination WIM, and any referenced WIMs whenever they have extra integrity information present. Also include extra integrity information in the destination WIM, even if it was not present before.</dd> 
<dt><b>--nocheck</b></dt> 
<dd>Do not include extra integrity information in the destination WIM, even if it was present before.</dd> 
<dt><b>--include-integrity</b></dt> 
<dd>Include extra integrity information in the destination WIM, i.e. like <b>--check</b> but don't do any verification beforehand.</dd> 
<dt><b>--compress</b>=<i>TYPE</i>[:<i>LEVEL</i>]</dt> 
<dd>Specify the compression type, and optionally the compression level for that compression type, for <i>DEST_WIMFILE</i>. Note that if <i>DEST_WIMFILE</i> already exists, then its compression type cannot be changed by this option. See the documentation for this option to <b>wimcapture</b>(1) for more details.</dd> 
<dt><b>--chunk-size</b>=<i>SIZE</i></dt> 
<dd>Set the WIM compression chunk size to <i>SIZE</i>. See the documentation for this option to <b>wimcapture</b>(1) for more details.</dd> 
<dt><b>--recompress</b></dt> 
<dd>Force all exported data to be recompressed, even if the destination WIM will use the same compression type as the source WIM.</dd> 
<dt><b>--solid</b></dt> 
<dd>Create a &quot;solid&quot; archive that compresses multiple files together. This usually results in a significantly better compression ratio but has disadvantages such as reduced compatibility. See the documentation for this option to <b>wimcapture</b>(1) for more details.</dd> 
<dt><b>--solid-compress</b>=<i>TYPE</i>[:<i>LEVEL</i>]</dt> 
<dd>Like <b>--compress</b>, but set the compression type used in solid resources. See the documentation for this option to <b>wimcapture</b>(1) for more details.</dd> 
<dt><b>--solid-chunk-size</b>=<i>SIZE</i></dt> 
<dd>Like <b>--chunk-size</b>, but set the chunk size used in solid resources. See the documentation for this option to <b>wimcapture</b>(1) for more details.</dd> 
<dt><b>--threads</b>=<i>NUM_THREADS</i></dt> 
<dd>Number of threads to use for compressing data. Default: autodetect (number of processors).</dd> 
<dt><b>--rebuild</b></dt> 
<dd>If exporting to an existing WIM, rebuild it rather than appending to it. Rebuilding is slower but will save some space that would otherwise be left as a hole in the WIM. Also see <b>wimoptimize</b>(1).</dd> 
<dt><b>--ref</b>=&quot;<i>GLOB</i>&quot;</dt> 
<dd>File glob of additional WIMs or split WIM parts to reference resources from. See <b>SPLIT_WIMS</b>. This option can be specified multiple times. Note: <i>GLOB</i> is listed in quotes because it is interpreted by <b>wimexport</b> and may need to be quoted to protect against shell expansion.</dd> 
<dt><b>--pipable</b></dt> 
<dd>Build or rebuild <i>DEST_WIMFILE</i> as a &quot;pipable WIM&quot; that can be applied fully sequentially, including from a pipe. See <b>wimcapture</b>(1) for more details about creating pipable WIMs. The default without this option is to make <i>DEST_WIMFILE</i> pipable only if it was &quot;-&quot; (standard output) or was an existing pipable WIM.</dd> 
<dt><b>--not-pipable</b></dt> 
<dd>Rebuild <i>DEST_WIMFILE</i> as a normal, non-pipable WIM. This only useful if you are exporting image(s) to a pipable WIM but you want it rebuilt as non-pipable.</dd> 
<dt><b>--wimboot</b></dt> 
<dd>Mark the destination image as WIMBoot-compatible. Also, if exporting to a new archive, set the compression type to that recommended for WIMBoot (currently, XPRESS with 4096 byte chunks).</dd> 
<dt><b>--unsafe-compact</b></dt> 
<dd>Compact the existing destination WIM in-place and append any new data, eliminating &quot;holes&quot;. This is efficient, but in general this option should <i>not</i> be used because a failed or interrupted compaction will corrupt the WIM archive. For more information, see the documentation for this option to <b>wimoptimize</b>(1).</dd>
</dl> <h2>SPLIT WIMS</h2>
<p>You may use <b>wimexport</b> to export images from (but not to) a split WIM. The <i>SRC_WIMFILE</i> argument must specify the first part of the split WIM, while the additional parts of the split WIM must be specified in one or more <b>--ref</b>=&quot;<i>GLOB</i>&quot; options. Since globbing is built into the <b>--ref</b> option, typically only one <b>--ref</b> option is necessary. For example, the names for the split WIM parts usually go something like:</p>
 <pre>mywim.swm
mywim2.swm
mywim3.swm
mywim4.swm
mywim5.swm</pre> <pre>To export the first image of this split WIM to a new or existing WIM file
&quot;other.wim&quot;, run:</pre>
 <pre>wimexport mywim.swm 1 other.wim --ref=&quot;mywim*.swm&quot;</pre> <h2>NOTES</h2>
<p><i>Data consistency</i>: Except when using <b>--unsafe-compact</b>, it is safe to abort a <b>wimexport</b> command partway through. However, after doing this, it is recommended to run <b>wimoptimize</b> on the destination WIM to remove any data that was appended to the physical WIM file but not yet incorporated into the structure of the WIM, unless the WIM was being rebuilt (e.g. with <b>--rebuild</b>), in which case you should delete the temporary file left over.</p>
<p><i>Data deduplication</i>: The WIM format has built-in deduplication (also called &quot;single instancing&quot;) of file contents. Therefore, when an image is exported, only the file contents not already present in the destination WIM will be physically copied. However, a new copy of the image's metadata resource, which describes the image's directory structure, will always be created.</p>
<p><i>ESD files</i>: <b>wimexport</b> supports solid-compressed WIMs, or &quot;ESD&quot; (.esd) files, except for encrypted ESDs, which must be decrypted first. The source and destination files of <b>wimexport</b> can be solid WIMs, non-solid WIMs, or a combination thereof. If the destination file does not exist, then by default it will be created as solid if the source was solid, or as non-solid if the source was non-solid. To override this, either specify <b>--solid</b> to create a solid WIM (.esd file), or specify <b>--compress</b>=<i>LZX</i> to create a standard non-solid WIM (.wim file).</p> <h2>EXAMPLES</h2>
<p>Export the second image of 'boot.wim' to the new WIM file 'new.wim':</p> <p>wimexport boot.wim 2 new.wim</p> <p>The above example creates &quot;new.wim&quot; with the same compression type as &quot;boot.wim&quot;. If you wish to change the compression type, specify <b>--compress</b>=<i>TYPE</i>; for example:</p> <p>wimexport boot.wim 2 new.wim --compress=LZX</p> <p>Export &quot;ESD to WIM&quot; --- that is, solid WIM to non-solid WIM:</p> <p>wimexport install.esd all install.wim --compress=LZX</p> <p>Export &quot;WIM to ESD&quot; --- that is, non-solid WIM to solid WIM:</p> <p>wimexport install.wim all install.esd --solid</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wimlib-imagex/">wimlib-imagex</a></b>(1) <b>wiminfo</b>(1) <b>wimoptimize</b>(1)</p>
