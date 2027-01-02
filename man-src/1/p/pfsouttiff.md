---
title: "pfsouttiff(1)"
name: "pfsouttiff"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsouttiff/"
description: "pfsoutppm, pfsouttiff, pfsoutrgbe, pfsoutexr – Write images or frames in one of the several formats"
---

<p>pfsoutppm, pfsouttiff, pfsoutrgbe, pfsoutexr – Write images or frames in one of the several formats</p> <h2>SYNOPSIS</h2>
<p>pfsoutppm (&lt;file&gt; [--srgb] [--frames &lt;range&gt;]) [&lt;file&gt;...]</p><p>pfsouttiff (&lt;file&gt; [--srgb] [--frames &lt;range&gt;]) [&lt;file&gt;...]</p><p>pfsoutrgbe (&lt;file&gt; [--frames &lt;range&gt;]) [&lt;file&gt;...]</p><p>pfsoutexr (&lt;file&gt; [--frames &lt;range&gt;]) [&lt;file&gt;...]</p><h2>DESCRIPTION</h2>
<p>This command can be used to write pfs frames piped to standard input in one of the several recognized formats. See the manual page of pfsinppm to get a list of available formats.</p>
<p>To write images to standard output use a single dash '-' instead of filename.</p>
<p>Each file name can contain a %d pattern, which is substituted with frame numbers. The pattern has the same syntax as C <i>printf</i> command. For example, you can use %04d to make the frame number four digit with proceedings zeros. You can select the frames using the following options (the options must be always given after the file name):</p>
<dl> 
<dt><b>--frames &lt;range&gt;</b></dt> 
<dd>Range is given in mathlab / octave format: <p><b>startframe:step:endframe</b></p> <p>Frame numbers start with <b>startframe</b> (default 0), are increased by <b>step</b> (default 1) and stop at <b>endframe</b> You can skip one of those values, for example <i>1:100</i> for frames 1,2,...,100 and <i>0:2:</i> for frame 0,2,4,... up to the last file that exists.</p> </dd> 
<dt><b>--srgb, -s</b></dt> 
<dd>Apply the sRGB non-linearity (approximately 2.2 gamma) before writing a file. This can be used instead of using <i>pfsgamma -g 2.2</i> to store the result of some tone-mapping operators. The option will compress contrast to make sure that tone values are properly shown on a display. It should be only used with linearized (not gamma corrected) images that are normalized to the 0-1 range.</dd> 
<dt><b>--bit-depth</b> &lt;val&gt;, <b>-b &lt;val&gt;</b></dt> 
<dd>Enforce bit-depth (per color channel). The allowed values are from 8 to 32. If not specified, the bit depth from the pfs stream ('BITDEPTH' tag) will be used instead. If the 'BITDEPTH' tag is missing, the ImageMagick default value will be used (usually 16). The bit depth of actually stored file may be lower of that specified, if the file format does not support higher bit depths.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt> <br/> pfsin memorial.tiff | pfsoutrgbe memorial.hdr</dt> 
<dd>Converts from one HDR format to another</dd> 
<dt>pfsin test.jpg | pfsout test.png</dt> 
<dd>Convert from one image format to another.</dd> 
<dt> <br/> pfsin --linear test.jpg | pfsout --srgb test.png</dt> 
<dd>The same as above, but apply inverse gamma correction after reading an image (--linear) and then apply gamma correction before writing an image (--srgb).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsout</b>(1) <b>pfsinppm</b>(1)</p> <h2>BUGS</h2>
<p>Writing TIFF files with pfsouttiff seems to be broken, but pfsoutimgmagick can be used instead. pfsout will attempt to use pfsoutimgmagick and fall back to pfsouttiff if pfstools were not compiled with ImageMagick.</p>
<p>Please report bugs and comments on implementation to the discussion group http://groups.google.com/group/pfstools</p>
