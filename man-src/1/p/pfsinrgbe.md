---
title: "pfsinrgbe(1)"
name: "pfsinrgbe"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsinrgbe/"
description: "pfsinrgbe – Load images or frames in Radiance RGBE format"
---

<p>pfsinrgbe – Load images or frames in Radiance RGBE format</p> <h2>SYNOPSIS</h2>
<pre><code>pfsinrgbe [--linear] (&lt;file&gt; [--frames &lt;range&gt;] [--skip-missing]) [&lt;file&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p><i>pfsinrgbe</i> command loads images in Radiance RGBE format and writes <i>pfs</i> stream to the Standard Output. The <i>pfs</i> stream is usually piped to another program for further processing. To detect the format automatically based on the extension, use <i>pfsin</i> command.</p>
<p>Since RGBE is an HDR format, 'LUMINANCE' tag is set to 'RELATIVE' (relative linear luminance values).</p>
<p>To read images from standard input use a single dash '-' instead of filename. The images are read until EOF is reached.</p>
<p>Each file can contain a %d pattern, which is substituted with frame numbers. The pattern has the same syntax as C <i>printf</i> command. For example, you can use %04d to make the frame number four digit with proceedings zeros. You can select the frames using the following options (the options must be always given after the file name):</p>
<dl> 
<dt><b>--frames &lt;range&gt;</b></dt> 
<dd>Range is given in mathlab / octave format: <p><b>startframe:step:endframe</b></p> <p>Frame numbers start with <b>startframe</b> (default 0), are increased by <b>step</b> (default 1) and stop at <b>endframe</b> You can skip one of those values, for example <i>1:100</i> for frames 1,2,...,100 and <i>0:2:</i> for frame 0,2,4,... up to the last file that exists.</p>  </dd> 
<dt><b>--skip-missing</b></dt> 
<dd>Skip up to ten frames in a row if corresponding files are missing. Otherwise the program stops reading sequence at the first file that does not exists. This switch does not apply to the first frame in a sequence. This switch can be useful if there is a rendered animation where some of the frame has not been generated.  </dd> 
<dt><b>--linear</b></dt> 
<dd>Ignored for compatibility with <i>pfsinppm</i>.  </dd> 
<dt><b>--radiance, -r</b></dt> 
<dd>Correct stored values so that the luminance is reported the same in pfsview and radiance tools (xview or Photospheare). See IMPORTANT NOTE below.  </dd> 
<dt><b>--quiet, -q</b></dt> 
<dd>Disable warning message about the change in handling absolute values in RGBE files. See IMPORTANT NOTE below.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsinrgbe intro%d.hdr frame%d.hdr | ...</dt> 
<dd> <p>Concatenate two animations into one and pass it to pipe for further processing.</p>  </dd>
</dl> <h2>IMPORTANT NOTE</h2>
<p>There is an incompatibility between viewers of RGBE format in terms of absolute luminance values. The ximage viewer from Radiance package expects radiance values in RGBE files and multiplies the resulting luminance by the WHITE_EFFICACY constant equal to 179.0f to convert from radiance to luminance.</p>
<p>To remain compatible with Radiance (xview and Photospheare), pfstools prior to 1.9.0 divided red, green and blue values by 179 on writing and multiplied by that constant on reading RGBE files. This in turn caused incompatibility with other software, such as Photoshop or HDR toolbox. Starting from pfstools 1.9.0 this division / multiplication step was removed to make pfstools compatible in terms of absolute values with the majority of the software. The downside is that this change made luminance units) with the pfstools 1.9.0 or later. To avoid any mistakes because of that change, a long warning messages is shown each time pfsinrgbe or pfsoutrgbe is called. The message can be suppressed with --quiet option.</p>
<p>To enable the old functionality and read or write RGBE files with the correction for WHITE_EFFICACY, add --radiance option to the command line.</p>
 <h2>BUGS</h2>
<p>Please report bugs and comments on implementation to the discussion group http://groups.google.com/group/pfstools</p> <h2>SEE ALSO</h2>
<p><b>pfsin</b>(1), <b>pfsout</b>(1)</p>
