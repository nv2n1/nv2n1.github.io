---
title: "pfsin(1)"
name: "pfsin"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsin/"
description: "pfsin – Read an image in one of the several formats and write pfs stream to the standard output"
---

<p>pfsin – Read an image in one of the several formats and write pfs stream to the standard output</p> <h2>SYNOPSIS</h2>
<pre><code>pfsin &lt;file&gt; [&lt;file&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>This command can be used to read high- or low- dynamic range image in several recognized formats and output pfs stream on standard output. The pfs stream is usually piped to another program for further processing (see examples). To get a list of recognized formats and extensions, execute:</p>
<p> <br/> pfsin --help</p>
<p>This command is a front-end for pfsin* programs for reading images: pfsinrgbe, pfsinexr, etc. Based on the file extension, appropriate program is executed. If two different file format are given as parameters, two different program for loading images are executed. Additional options starting with dash '-' can be passed to pfsin* programs. The following rules apply for passing the options: the options given before any image file name (or %d pattern) are passed to all pfsin* programs. Options given after image file name are only passed to the program executed for that file(s). Note also that all option that take an argument (except <b>--frames</b>) must given in the form <i>--option=value</i>, that is without a space between an option and its argument.</p>
 <h2>OPTIONS</h2>
<p>The following options are shared by most pfsin* commands, although some may not accept --absolute and may ignore --linear.</p>
<dl> 
<dt><b>--frames &lt;range&gt;</b></dt> 
<dd>Range is given in mathlab / octave format: <p><b>startframe:step:endframe</b></p> <p>Frame numbers start with <b>startframe</b> (default 0), are increased by <b>step</b> (default 1) and stop at <b>endframe</b> You can skip one of those values, for example <i>1:100</i> for frames 1,2,...,100 and <i>0:2:</i> for frames 0,2,4,... up to the last file that exists.</p>  </dd> 
<dt><b>--skip-missing</b></dt> 
<dd>Skip up to ten frames in a row if corresponding files are missing. Otherwise the program stops reading sequence at the first file that does not exists. This switch does not apply to the first frame in a sequence. This switch can be useful if there is a rendered animation where some of the frame has not been generated.  </dd> 
<dt><b>--linear, -l</b></dt> 
<dd>Converts pixel values to linear luminance (XYZ), assuming the sRGB color space for the input image. The maximum pixel value (255,255,255) is mapped to Y=1. <i>LUMINANCE</i> tag is set to RELATIVE.  </dd> 
<dt><b>--absolute &lt;max_lum&gt;, -a &lt;max_lum&gt;</b></dt> 
<dd><b>--absolute</b> converts pixel values to an absolute linear luminance (XYZ), that is the color space, in which channel Y contains luminance given in cd/m^2. The sRGB color space is assumed for the input image. The maximum pixel value (255,255,255) is mapped to Y=<i>&lt;max_lum&gt;</i>. <i>&lt;max_lum&gt;</i> is typically set to 80 [cd/m^2] for a CRT monitor. <i>LUMINANCE</i> tag is set to ABSOLUTE. <b>--absolute</b> process images almost the same as <b>--relative</b>, but additionally it scales all pixels by <i>&lt;max_lum&gt;</i>.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin memorial.pic | pfsview</dt> 
<dd> <p>See a hdr image in Radiance format (RGBE).</p>  </dd> 
<dt>pfsin memorial.pic | pfstmo_drago03 | pfsout memorial.jpeg</dt> 
<dd> <p>Tone map a hdr image and save it as JPEG.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsout</b>(1) <b>pfsinppm</b>(1)</p> <h2>BUGS</h2>
<p>For LDR formats - JPEG, PNG, PNM: If pfstools are compiled without ImageMagic support, this command currently will not handle multiple frames given with a %d pattern.</p>
<p>Please report bugs and comments on implementation to the discussion group http://groups.google.com/group/pfstools</p>
