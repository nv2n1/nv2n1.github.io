---
title: "pfshdrcalibrate(1)"
name: "pfshdrcalibrate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfshdrcalibrate/"
description: "pfshdrcalibrate – Create an HDR image or calibrate a response curve from a set of differently exposed images supplied in PFS stream."
---

<p>pfshdrcalibrate – Create an HDR image or calibrate a response curve from a set of differently exposed images supplied in PFS stream.</p>
 <h2>SYNOPSIS</h2>
<pre><code>pfshdrcalibrate [--response &lt;type&gt;] [--calibration &lt;type&gt;] [--gauss &lt;val&gt;] [--response-file &lt;filename.m&gt;] [--save-response &lt;filename.m&gt;] [--multiplier &lt;val&gt;] [--bpp &lt;val&gt;] [--luminance] [--samples &lt;val&gt;] [--saturation-offset &lt;val&gt;] [--deghosting &lt;val&gt;] [--noise-parameters &lt;val&gt;] [--help] [--verbose]</code></pre><h2>DESCRIPTION</h2>
<p>Create an HDR image or calibrate a response curve from a set of differently exposed images supplied in PFS stream.</p>
<p>When used with 8bit images, luminance in the output HDR image corresponds to real world values in [cd/m^2] provided that hdrgen script contained correct information on exposure time, aperture and iso speed. Note that sometimes ISO speed indicated by camera does not correspond to standard (ISO-100 is in fact ISO-125).</p>
<p>The accuracy of absolute calibration has not been thoroughly tested with different camera models, however one can expect the relative measurement error below 8%. Use pfsabsolute in case of systematic error.</p>
<p>The merging of multiple exposures is done in a noise-optimal manner, as explained in the paper:</p>
<dl> 
 
<dd>Hanji, Param, Fangcheng Zhong, and Rafal K. Mantiuk.</dd> 
 
<dd>“Noise-Aware Merging of High Dynamic Range Image Stacks without Camera Calibration.”</dd> 
 
<dd>In Advances in Image Manipulation (ECCV Workshop), 2020. http://arxiv.org/abs/2009.07975.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>--response &lt;type&gt;, -r &lt;type&gt;</dt> 
<dd> <p>Allows one to choose from predefined response curves. This can be used either to apply this response or use it as an initialization for automatic self-calibration. Predefined response curves are: &quot;linear&quot;, &quot;gamma&quot;, &quot;log&quot;. Default is &quot;linear&quot;. This option can be used only with Robertson method.</p>  </dd> 
<dt>--calibration &lt;type&gt;, -c &lt;type&gt;</dt> 
<dd> <p>Type of automatic self-calibration method used for recovery of the response curve and/or type of method used for HDR merging. Accepted types include: &quot;robertson&quot;, &quot;mitsunaga&quot;. &quot;robertson&quot; is the default and recommended algorithm (see commends in the Bugs section below). More information on the algorithms can be found in:</p> </dd>
<dd>M.A. Robertson, S. Borman and R.L. Stevenson</dd> 
 
<dd>Dynamic range improvement through multiple exposures</dd> 
 
<dd>In: Proc. of International Conference on Image Processing 1999 (ICIP 99), pp 159-163 vol.3</dd> 
 
<dd>and</dd> 
 
<dd>T. Mitsunaga and S. K. Nayar</dd> 
 
<dd>Radiometric Self Calibration</dd> 
 
<dd>In: Proc on IEEE Conf. on Computer Vision and Pattern Recognition (CVPR'99). Volume 1, p. 1374</dd></dl>
<dl> 
<dt>--gauss &lt;val&gt;, -g &lt;val&gt;</dt> 
<dd> <p>Sigma value for the Gaussian used as a weighting function (in the range 0-1). Applies to Robertson02 algorithm. Default value: 0.2</p>  </dd> 
<dt>--response-file &lt;filename.m&gt;, -f &lt;filename.m&gt;</dt> 
<dd> <p>Use response curve saved in the matlab format file. Turns off automatic self-calibration. Uses Robertson02 or Mitsunaga99 model to apply the response curve (see -c option).</p>  </dd> 
<dt>--save-response &lt;filename.m&gt;, -s &lt;filename.m&gt;</dt> 
<dd> <p>Saves the response curve calculated during automatic self-calibration stage in a matlab format file. Can be later reused for set of images captured with given camera. Also works fine for plotting with gnuplot.</p>  </dd> 
<dt>--multiplier &lt;val&gt;, -m &lt;val&gt;</dt> 
<dd> <p>Input multiplier value. Can be used to manipulate the range of source exposures. Default value for Robertson method is 256 since LDR images are by default scaled to 0..1. This value is set to 1.0 for Mitsunaga method.</p>  </dd> 
<dt>--bpp &lt;val&gt;, -b &lt;val&gt;</dt> 
<dd> <p>Number of bits per pixel in input data from the camera. Default value is 8.</p>  </dd> 
<dt>--samples &lt;val&gt;, -p &lt;val&gt;</dt> 
<dd> <p>Number of samples used during the self-calibration in Mitsunaga algorithm. Default is 50000.</p>  </dd> 
<dt>--saturation-offset &lt;val&gt;, -o &lt;val&gt;</dt> 
<dd> <p>Pixels are considered saturated if their value exceeds max_val * (1-sat_offset), where max_val is the maximum pixel value (e.g. 255 or 65535) and sat_offset is the percentage of the maximum value. The default value is 0.01. Use this if you can see banding or wrong colors in the regions in which one of the exposures is saturated.</p>  </dd> 
<dt>--noise-parameters &lt;val&gt;, -n &lt;val&gt;</dt> 
<dd> <p>Measured noise parameters for the specific camera used. This can be specified in 2 ways. The first is using a comma separated list of 5 values (3 color coefficients, std_readout and std_adc). Alternatively, some presets have been defined and can be used by specifying the camera name. Cameras currently supported: SonyA7r1, CanonT1, SonyA7r3</p>  </dd> 
<dt>--deghosting, -d [&lt;val&gt;]</dt> 
<dd> <p>EXPERIMENTAL. Try to use a simple rejection criterion to reduce ghosting artifacts due to movement. If the option is specified, the pixel values that &lt;val&gt; standard deviations of the noise away from the reference exposure are rejected. When the option is missing from the argument list, the deghosting is disabled. When the option is specified without any value, 2 standard deviations are used.</p>  </dd> 
<dt>--luminance, -Y</dt> 
<dd> <p>Recovery of response curve will be performed for luminance channel only.</p>  </dd> 
<dt>--verbose</dt> 
<dd> <p>Print additional information during program execution.</p> </dd> 
<dt>--help</dt> 
<dd> <p>Print list of command line options.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsinme *.JPG | pfshdrcalibrate -v -s response.m | pfsview</dt> 

<dd>Recover the response curve from set of all JPEG files in the current directory and save it to response.m file. To view the response curve, use pfsplotresponse command.</dd></dl>
<dl> 
<dt>pfsinme *.CR2 | pfssize --maxx 1200 | pfshdrcalibrate -r linear -v --bpp 16 | pfsout result.exr</dt> 

<dd>Read Camera RAW images (from Canon), resize them so that the image width is equal or less 1200 pixels, merge them into an HDR image using all 16 bits and save as an Open EXR image.</dd></dl>
<dl> 
<dt>pfsinhdrgen sample.hdrgen | pfshdrcalibrate -x -f response.m | pfsview</dt> 

<dd>Create an HDR image from exposures defined in sample.hdrgen using the response curve &quot;response.m&quot; and view it. Fix the problem with black values given to overexposed pixels.</dd></dl>
<dl> 
<dt>pfsinhdrgen sample.hdrgen | pfshdrcalibrate | pfsview</dt> 

<dd>Create an HDR image from exposures defined in sample.hdrgen using the default self-calibration method and view it.</dd></dl>
<dl> 
<dt>pfsinhdrgen sample_dcraw.hdrgen | pfshdrcalibrate -b 16 -r linear -c none | pfsview</dt> 

<dd>Given that the script sample_dcraw.hdrgen refers to camera RAW files (see pfsindcraw), this example will generate an HDR image assuming a linear response.</dd></dl>
<dl> 
<dt>pfsinhdrgen sample.hdrgen | pfshdrcalibrate | pfsview</dt> 

<dd>Create an HDR image from exposures defined in sample.hdrgen using the default self-calibration method and view it.</dd></dl>
<dl> 
<dt>pfsinhdrgen sample.hdrgen | pfshdrcalibrate -c mitsunaga -samples 100000 -s resp_mitsunaga.m &gt;/dev/null</dt> 

<dd>Create an HDR image from exposures defined in sample.hdrgen using the mitsunaga self-calibration method with 100000 samples and save it to &quot;resp_mitsunaga.m&quot;.</dd></dl> <h2>SEE ALSO</h2>
<p><b>pfsplotresponse</b>(1) <b>pfsinhdrgen</b>(1) <b>jpeg2hdrgen</b>(1) <b>pfsview</b>(1) <b>pfsindcraw</b>(1) <b>pfsabsolute</b>(1) <b>pfsglview</b>(1)</p> <h2>BUGS</h2>
<p>Currently Mitsunaga and Nayar's method does not produce reliable camera response curves. Robertson's method should be used instead.</p>
<p>Pink pixels may appear in saturated areas of outdated version of DCRAW is used. It is recommended to install libraw instead of DCRAW (which is discontinued).</p>
<p>Robertson's method may produce banding or wrong colors in saturated areas. For best results, there should be a sufficient numbers of exposures in which no pixels is over- or under-saturated in all the exposures. It is possible to fix these issues with some heuristics (as most HDR merging software does), but it is currently not done in this release. pfscalibration was meant to be used for research purposes and getting accurate result is more important than generating good looking images. The heuristics could hide the well visible artifacts, but would also introduce error to the measurements.</p>
<p>For any other issues please report bugs and comments on implementation to the discussion group http://groups.google.com/group/pfstools</p>
