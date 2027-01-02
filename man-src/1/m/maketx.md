---
title: "maketx(1)"
name: "maketx"
section: "1"
letter: "m"
url: "/docs/linux/man/1-maketx/"
description: "maketx – convert images to tiled, MIP-mapped textures"
---

<p><b>maketx -- convert images to tiled, MIP-mapped textures</b> <b></b><b></b></p> <h2>SYNOPSIS</h2>
<pre><code>Usage: maketx [options] file...</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of the OpenImageIO (http://www.openimageio.org) tool suite. Detailed documentation is available in pdf format with the OpenImageIO distribution.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>--help</b></b></dt> 
<dd>Print help message</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Print version and exit</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>Verbose status messages</dd> 
<dt><b><b>-o</b> FILENAME</b></dt> 
<dd>Output filename</dd> 
<dt><b><b>--threads</b> NUMTHREADS</b></dt> 
<dd>Number of threads (default: #cores)</dd> 
<dt><b><b>-u</b></b></dt> 
<dd>Update mode</dd> 
<dt><b><b>--format</b> FILEFORMAT</b></dt> 
<dd>Specify output file format (default: guess from extension)</dd> 
<dt><b><b>--nchannels</b> N</b></dt> 
<dd>Specify the number of output image channels.</dd> 
<dt><b><b>--chnames</b> CHANNELNAMES</b></dt> 
<dd>Rename channels (comma-separated)</dd> 
<dt><b><b>-d</b> TYPE</b></dt> 
<dd>Set the output data format to one of: uint8, sint8, uint16, sint16, half, float</dd> 
<dt><b><b>--tile</b> WIDTH HEIGHT</b></dt> 
<dd>Specify tile size</dd> 
<dt><b><b>--separate</b></b></dt> 
<dd>Use planarconfig separate (default: contiguous)</dd> 
<dt><b><b>--compression</b> NAME</b></dt> 
<dd>Set the compression method (default = zip, if possible)</dd> 
<dt><b><b>--fovcot</b> FOVCAT</b></dt> 
<dd>Override the frame aspect ratio. Default is width/height.</dd> 
<dt><b><b>--wrap</b> WRAP</b></dt> 
<dd>Specify wrap mode (black, clamp, periodic, mirror)</dd> 
<dt><b><b>--swrap</b> WRAP</b></dt> 
<dd>Specific s wrap mode separately</dd> 
<dt><b><b>--twrap</b> WRAP</b></dt> 
<dd>Specific t wrap mode separately</dd> 
<dt><b><b>--resize</b></b></dt> 
<dd>Resize textures to power of 2 (default: no)</dd> 
<dt><b><b>--noresize</b></b></dt> 
<dd>Do not resize textures to power of 2 (deprecated)</dd> 
<dt><b><b>--filter</b> FILTERNAME</b></dt> 
<dd>Select filter for resizing (choices: box triangle gaussian sharp-gaussian catmull-rom blackman-harris sinc lanczos3 radial-lanczos3 nuke-lanczos6 mitchell bspline disk cubic keys simon rifman, default=box)</dd> 
<dt><b><b>--hicomp</b></b></dt> 
<dd>Compress HDR range before resize, expand after.</dd> 
<dt><b><b>--sharpen</b> SHARPEN</b></dt> 
<dd>Sharpen MIP levels (default = 0.0 = no)</dd> 
<dt><b><b>--nomipmap</b></b></dt> 
<dd>Do not make multiple MIP-map levels</dd> 
<dt><b><b>--checknan</b></b></dt> 
<dd>Check for NaN/Inf values (abort if found)</dd> 
<dt><b><b>--fixnan</b> STRATEGY</b></dt> 
<dd>Attempt to fix NaN/Inf values in the image (<i>options</i>: none, black, box3)</dd> 
<dt><b><b>--fullpixels</b></b></dt> 
<dd>Set the 'full' image range to be the pixel data window <b>--Mcamera</b> %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f Set the camera matrix <b>--Mscreen</b> %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f Set the screen matrix <b>--MNDC</b> %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f Set the NDC matrix</dd> 
<dt><b><b>--prman-metadata</b></b></dt> 
<dd>Add prman specific metadata</dd> 
<dt><b><b>--attrib</b> NAME VALUE</b></dt> 
<dd>Sets metadata attribute (name, value)</dd> 
<dt><b><b>--sattrib</b> NAME VALUE</b></dt> 
<dd>Sets string metadata attribute (name, value)</dd> 
<dt><b><b>--sansattrib</b></b></dt> 
<dd>Write command line into Software &amp; ImageHistory but remove <b>--sattrib</b> and <b>--attrib</b> <i>options</i></dd> 
<dt><b><b>--constant-color-detect</b></b></dt> 
<dd>Create 1-tile textures from constant color inputs</dd> 
<dt><b><b>--monochrome-detect</b></b></dt> 
<dd>Create 1-channel textures from monochrome inputs</dd> 
<dt><b><b>--opaque-detect</b></b></dt> 
<dd>Drop alpha channel that is always 1.0</dd> 
<dt><b><b>--no-compute-average</b></b></dt> 
<dd>Don't compute and store average color</dd> 
<dt><b><b>--ignore-unassoc</b></b></dt> 
<dd>Ignore unassociated alpha tags in input (don't autoconvert)</dd> 
<dt><b><b>--runstats</b></b></dt> 
<dd>Print runtime statistics</dd> 
<dt><b><b>--mipimage</b> FILENAME</b></dt> 
<dd>Specify an individual MIP level</dd> 
<dt><b><b>--cdf</b></b></dt> 
<dd>Store the forward and inverse Gaussian CDF as a lookup-table. The variance is set by cdfsigma (1/6 by default), and the number of buckets in the lookup table is determined by cdfbits (8 bit - 256 buckets by default)</dd> 
<dt><b><b>--cdfsigma</b> N</b></dt> 
<dd>Specify the Gaussian sigma parameter when writing the forward and inverse Gaussian CDF data. The default vale is 1/6 (0.1667)</dd> 
<dt><b><b>--cdfbits</b> N</b></dt> 
<dd>Specify the number of bits used to store the forward and inverse Gaussian CDF. The default value is 8 bits</dd>
</dl><p>Basic modes (default is plain texture):</p> <dl> 
<dt><b><b>--shadow</b></b></dt> 
<dd>Create shadow map</dd> 
<dt><b><b>--envlatl</b></b></dt> 
<dd>Create lat/long environment map</dd> 
<dt><b><b>--lightprobe</b></b></dt> 
<dd>Create lat/long environment map from a light probe</dd> 
<dt><b><b>--bumpslopes</b></b></dt> 
<dd>Create a 6 channels bump-map with height, derivatives and square derivatives from an height or a normal map</dd> 
<dt><b><b>--uvslopes_scale</b> VALUE</b></dt> 
<dd>If specified, compute derivatives for <b>--bumpslopes</b> in UV space rather than in texel space and divide them by a scale factor. 0=disable by default, only valid for height maps.</dd> 
<dt><b><b>--bumpformat</b> NAME</b></dt> 
<dd>Specify the interpretation of a 3-channel input image for <b>--bumpslopes</b>: &quot;height&quot;, &quot;normal&quot; or &quot;auto&quot; (default).</dd> 
<dt><b><b>--handed</b> STRING</b></dt> 
<dd>Specify the handedness of a vector or normal map: &quot;left&quot;, &quot;right&quot;, or &quot;&quot; (default).</dd>
</dl> <p>Color Management Options (OpenColorIO enabled)</p> <dl> 
<dt><b><b>--colorconfig</b> FILENAME</b></dt> 
<dd>Explicitly specify an OCIO configuration file</dd> 
<dt><b><b>--colorconvert</b> IN OUT</b></dt> 
<dd>Apply a color space conversion to the image. If the output color space is not the same bit depth as input color space, it is your responsibility to set the data format to the proper bit depth using the <b>-d</b> option. (choices: sRGB - Display, Gamma 2.2 Rec.709 - Display, Display P3 - Display, Display P3 HDR - Display, P3-D65 - Display, Rec.1886 Rec.709 - Display, Rec.2100-PQ - Display, ST2084-P3-D65 - Display, ACES2065-1, ACEScc, ACEScct, ACEScg, sRGB Encoded Rec.709 (sRGB), Gamma 1.8 Encoded Rec.709, Gamma 2.2 Encoded Rec.709, Gamma 2.4 Encoded Rec.709, sRGB Encoded P3-D65, Gamma 2.2 Encoded AdobeRGB, sRGB Encoded AP1, Gamma 2.2 Encoded AP1, Linear AdobeRGB, Linear P3-D65, Linear Rec.2020, Linear Rec.709 (sRGB), Raw)</dd> 
<dt><b><b>--unpremult</b></b></dt> 
<dd>Unpremultiply before color conversion, then premultiply after the color conversion. You'll probably want to use this flag if your image contains an alpha channel.</dd>
</dl> <p>Configuration Presets</p> <dl> 
<dt><b><b>--prman</b></b></dt> 
<dd>Use PRMan-safe settings for tile size, planarconfig, and metadata.</dd> 
<dt><b><b>--oiio</b></b></dt> 
<dd>Use OIIO-optimized settings for tile size, planarconfig, metadata.</dd>
</dl>
