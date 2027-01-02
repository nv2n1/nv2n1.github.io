---
title: "PDL::Transform::Color(3)"
name: "pdl-transform-color"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-transform-color/"
description: "PDL::Transform::Color – Useful color system conversions for PDL"
---

<p>PDL::Transform::Color – Useful color system conversions for PDL</p> <h2>SYNOPSIS</h2>
<pre><code>     ### Shrink an RGB image with proper linear interpolation:
     ### DEcode the sRGB image values, then interpolate, then ENcode sRGB
     $im = rpic("big_colorimage.jpg");
     $im2 = $im-&gt;invert(t_srgb())-&gt;match([500,500],{m=&gt;'g'})-&gt;apply(t_srgb());</code></pre><h2>DESCRIPTION</h2>
<p>PDL::Transform::Color includes a variety of useful color conversion transformations. It can be used for simple hacks on machine-native color representations (RGB &lt;-&gt; HSV, etc.), for simple encoding/decoding of machine-native color representations such as sRGB, or for more sophisticated manipulation of absolute color standards including large-gamut or perceptual systems.</p>
<p>The color transforms in this module can be used for converting between proper color systems, for gamma-converting pixel values, or for generating pseudocolor from one or two input parameters. In addition to transforming color data between different representations, Several named &quot;color maps&quot; (also called &quot;color tables&quot;) are provided.</p>
<p>The module uses linearized sRGB (lsRGB) as a fundamental color basis. sRGB is the standard color system used by most consumer- to mid-grade computer equipment, so casual users can use this color representation without much regard for gamuts, colorimetric standards, etc.</p>
<p>Most of the transform generators convert from lsRGB to various other systems. Notable simple ones are HSV (Hue, Saturation, Value), HSL (Hue, Saturation, Lightness), and CMYK (Cyan, Magenta, Yellow, blacK).</p>
<p>If you aren't familiar with PDL::Transform, you should read that POD now, as this is a subclass of PDL::Transform. Transforms represent and encapsulate vector transformations -- one- or two-way vector functions that may be applied, composed, or (if possible) inverted. They are created through constructor methods that often allow parametric adjustment at creation time.</p>
<p>If you just want to &quot;manipulate some RGB images&quot; and not learn about the esoterica of color representations, you can treat all the routines as working &quot;from RGB&quot; on the interval [0,1], and use &quot;t_srgb&quot; to import/export color images from/to &quot;24-bit color&quot; that your computer probably expects. If you care about the esoterica, read on.</p>
<p>The output transfer function for sRGB is nonlinear -- the luminance of a pixel on-screen varies somewhat faster than the square of the input value -- which is inconvenient for blending, merging, and manipulating color. Many common operations work best with a linear photometric representation. PDL::Transform::Color works with an internal model that is a floating-point linear system representing pixels as 3-vectors whose components are proportional to photometric brightness in the sRGB primary colors. This system is called &quot;lsRGB&quot; within the module.</p>
<p>Note that, in general, RGB representations are limited to a particular narrow gamut of physically accessible values. While the human eye has three dominant colorimetric input channels and hence color can be represented as a 3-vector, the human eye does not cleanly separate the spectra responsible for red, green, and blue stimuli. As a result, no trio of physical primary colors (which must have positive-definite spectra and positive-definite overall intensities) can represent every perceivable color -- even though they form a basis of color space.</p>
<p>But in digital representation, there is no hard limit on the values of the RGB vectors -- they can be negative or arbitrarily large. This permits representation of out-of-gamut values using negative or over-unity intensities. So floating-point lsRGB allows you to represent literally any color value that the human eye can perceive, and many that it can't. This is useful even though many such colors can't be rendered on a monitor. For example, you can change between several color representations and not be limited by the formal gamut of each representation -- only by the final export standard.</p>
<p>Three major output formats are supported: sRGB (standard &quot;24-bit color&quot; with the industry standard transfer function); bRGB (bytescaled RGB with a controllable gamma function (default 2.2, matching the average gamma value of most CRTs and calibrated flat monitors); or CMYK (direct linear inversion of the RGB values, with byte scaling). These are created by applying the transforms &quot;t_srgb&quot;, &quot;t_brgb&quot;, and &quot;t_cmyk&quot;, respectively, to an lsRGB color triplet.</p>
<p>The &quot;t_srgb&quot; export routine will translate represented colors in floating-point lsRGB to byte-encoded sRGB (or, if inverted, vice versa), using the correct (slightly more complicated than gamma functions) nonlinear scaling. In general, you can use &quot;!t_srgb&quot; to import existing images you may have found lying around the net; manipulate their hue, etc.; and re-export with &quot;t_srgb&quot;.</p>
<p>If you prefer to work with direct gamma functions or straight scaling, you can import/export from/to byte values with &quot;t_brgb&quot; instead. For example, to export a color in the CIE RGB system (different primaries than sRGB), use &quot;t_brgb() x t_ciergb&quot;.</p>
<p>There are also some pseudocolor transformations, which convert a single data value to normalized RGB. These transformations are &quot;t_pc&quot; for photometric (typical scientific) values and &quot;t_pcp&quot; for perceptual (typical consumer camera) values. They are described below, along with a collection of named pseudocolor maps that are supplied with the module.</p> <h2>OVERVIEW OF COLOR THEORY</h2>
<p>Because of the biophysics of the human eye, color is well represented as a 3-vector of red, green, and blue brightness values representing brightness in the long, middle, and short portions of the visible spectrum. However, the absorption/sensitivity bands overlap significantly, therefore no physical light (of any wavelength) can form a proper &quot;primary color&quot; (orthonormal basis element) of this space. While any vector in color space can be represented as a linear sum of three independent basis vectors (&quot;primary colors&quot;), there is no such thing as a negative intensity and therefore any tricolor representation of the color space is limited to a &quot;gamut&quot; that can be formed by <i>positive</i> linear combinations of the selected primary colors.</p>
<p>Some professional color representations (e.g. 5- and 7-color dye processes) expand this gamut to better match the overall spectral response of the human eye, at the cost of over-determining color values in what is fundamentally a 3-space.</p>
<p>RGB color representations require the specification of particular primary colors that represent particular spectral profiles. The choice of primaries depends on the technical solution being used for I/O. The most universal &quot;standard&quot; representation is the CIE RGB standard developed in 1931 by the Commission Internationale de l'Eclairage (CIE; International Commission on Illumination). The 1931 CIE RGB system is also called simply CIERGB by many sources. It uses primary wavelengths of 700nm (red), 546.1 nm (green), and 435.8 nm (blue).</p>
<p>The most universal &quot;computer&quot; representation is the sRGB standard defined by Anderson et al. (1996), which uses on slightly different primary colors than does the 1931 CIE RGB standard. This is because sRGB is based on the colorimetric output of color television phosphors in CRTs, while CIE RGB was developed based on easily lab-reproducible spectra.</p>
<p>The &quot;PDL::Transform::Color&quot; transformations are all relative to the sRGB color basis. Negative values are permitted, allowing representation of all colors -- possible or impossible.</p>
<p>CIE defined several other important color systems: first, an XYZ system based on nonphysical primaries X, Y, and Z that correspond to red, green, and blue, respectively. The XYZ system can represent all colors detectable to the human eye with positive-definite intensities of the &quot;primaries&quot;: the necessary negative intensities are hidden in the formal spectrum of each of the primaries. The Y primary of this system corresponds closely to green, and is used by CIE as a proxy for overall luminance.</p>
<p>The CIE also separated &quot;chrominance&quot; and &quot;luminance&quot; signals, in a separate system called &quot;xyY&quot;, which represents color as sum-normalized vectors &quot;x=X/(X+Y+Z), &quot;y=Y/(X+Y+Z)&quot;, and &quot;z=Z/(X+Y+Z)&quot;. By construction, x+y+z=1, so &quot;x&quot; and &quot;y&quot; alone describe the color range of the system, and &quot;Y&quot; stands in for overall luminance.</p>
<p>A linear RGB system is specified exactly by the chrominance (CIE XYZ or xyY) coordinates of the three primaries, and a white point chrominance. The white point chrominance sets the relative scaling between the brightnesses of the primaries to achieve a color-free (&quot;white&quot;) luminance. Different systems with the same R, G, B primary vectors can have different gains between those colors, yielding a slightly different shade of color at the R=G=B line. This &quot;white&quot; reference chrominance varies across systems, with the most common &quot;white&quot; standard being CIE's D65 spectrum based on a 6500K black body -- but CIE, in particular, specifies a large number of white standards, and some systems use none of those but instead specify CIE XYZ values for the white point.</p>
<p>Similarly, real RGB systems typically use dynamic range compression via a nonlinear transfer function which is most typically a &quot;gamma function&quot;. A built-in database tracks about 15 standard named systems, so you can convert color values between them. Or you can specify your own system with a standard hash format (see &quot;get_rgb&quot;).</p>
<p>Provision exists for converting between different RGB systems with different primaries and different white points, by linearizing and then scaling. The most straightforward way to use this module to convert between two RGB systems (neither of which is lsRGB) is to inverse-transform one to lsRGB, then transform forward to the other. This is accomplished with the &quot;t_shift_rgb&quot; transform.</p>
<p>Many other representations than RGB exist to separate chromatic value from brightness. In general, these can be divided into polar coordinates that represent hue as a single value divorced from the rgb basis, and those that represent it as a combination of two values like the 'x' and 'y' of the CIE xyY space. These are all based on the Munsell and Ostwald color systems, which were worked out at about the same time as the CIE system. Both Ostwald and Munsell worked around the start of the 20th century pioneered colorimetric classification.</p>
<p>Ostwald worked with quasi-linear representations of chromaticity as a 2-vector independent of brightness; these representations relate to CIERGB, CIEXYZ, and related systems via simple geometric projection; the CIE xyY space is an example. The most commonly used variant of xyY is CIELAB, a perceptual color space that separates color into a perceived lightness parameter L, and separate chromaticities 'a' and 'b'. CIELAB is commonly used by graphic artists and related professions, because it is an absolute space like XYZ (so that each LAB value corresponds to a particular perceivable color), and because the Cartesian norm between vectors in LAB space is approximately proportional to perceived difference between the corresponding colors. The system is thus useful for communicating color values precisely across different groups or for developing perceptually-uniform display maps for generated data. The L, A, and B coordinates are highly nonlinear to approximately match the typical human visual system.</p>
<p>Other related systems include YUV, YPbPr, and YCbCr -- which are used for representing color for digital cinema and for video transmission.</p>
<p>Munsell developed a color system based on separating the &quot;hue&quot; of a color into a single value separate from both its brightness and saturation level. This system is closely related to cylindrical polar coordinates in an RGB space, with the center of the cylinder on top of the line of values corresponding to neutral shades from &quot;black&quot; through &quot;grey&quot; to &quot;white&quot;.</p>
<p>Two simple Munsell-like representations that work within the gamut of a particular RGB basis are HSL and HSV. Both of these systems are loose representations that are best defined relative to a particular RGB system. They are both designed specifically to represent an entire RGB gamut with a quasi-polar coordinate system, and are based on hexagonal angle -- i.e. they are not exactly polar in nature.</p>
<p>HSL separates &quot;Hue&quot; and &quot;Saturation&quot; from &quot;Lightness&quot;. Hue represents the spectral shade of the color as a direction from the central white reference line through RGB space: the R=G=B line. Saturation is a normalized chromaticity measuring fraction of the distance from the white locus to the nearest edge of the RGB gamut at a particular hue and lightness. Lightness is an approximately hue- independent measure of total intensity. Deeply objectively &quot;saturated&quot; colors are only accessible at L=0.5; the L=0.5 surface includes all the additive and subtractive primary colors of the RGB system. Darker colors are less-saturated shades, while brighter colors fade to pastels.</p>
<p>HSV is similar to HSL, but tracks only the brightest component among the RGB triplet as &quot;Value&quot; rather than the derived &quot;Lightness&quot;. As a result, highly saturated HSV values have lower overall luminance than unsaturated HSV values with the same V, and the V=1 surface includes all the primary and secondary colors of the parent RGB system. This system takes advantage of the of the &quot;Helmholtz-Kolhrausch effect&quot; that <i>perceived</i> brightness increases with saturation, so V better approximates perceived brightness at a given hue and saturation, than does L.</p>
<p>Modern display devices generally produce physical brightnesses that are proportional not to their input signal, but to a nonlinear function of the input signal. The most common nonlinear function is a simple power law (&quot;gamma function&quot;): output is approximately proportional to the &quot;gamma&quot; power of the input. Raising a signal value to the power &quot;1/gamma&quot; is &quot;gamma-encoding&quot; it, and raising it to the power &quot;gamma&quot; is &quot;gamma-decoding&quot; it.</p>
<p>The sRGB 24-bit color standard specifies a slightly more complicated transfer curve, that consists of a linear segment spliced onto a horizontally-offset power law with gamma=2.4. This reduces quantization noise for very dark pxels, but approximates an overall power law with gamma=2.2. Hence, &quot;t_brgb&quot; (which supports general power law transfer functions) defaults to an output gamma of 2.2, but &quot;t_srgb&quot; yields a more accurate export transfer in typical use. The gamma value of 2.2 was selected in the early days of the television era, to approximately match the perceptual response of the human eye, and for nearly 50 years cathode-ray-tube (CRT) displays were specifically designed for a transfer gamma of 2.2 between applied voltage at the electron gun input stage and luminance (luminous energy flux) at the display screen.</p>
<p>Incidentally, some now-obsolete display systems (early MacOS systems and Silcon Graphics displays) operated with a gamma factor of 1.8, slightly less nonlinear than the standard. This derives from early use of checkerboard (and similar) pixelwise dithering to achieve a higher-bit-depth color palette than was otherwise possible, with early equipment. The display gamma of 2.2 interacted with direct dithering of digital values in the nonlinear space, to produce an effective gamma closer to 1.8 than 2.2.</p> <h2>STANDARD OPTIONS</h2>
<dl> 
<dt>gamma</dt> 
<dd>This is a gamma correction exponent used to get physical luminance values from the represented RGB values in the source RGB space. Most color manipulation is performed in linear (gamma=1) representation -- i.e. if you specify a gamma to a conversion transform, the normalized RGB values are <b>decoded</b> to linear physical values before processing in the forward direction, or <b>encoded</b> after processing in the reverse direction. <p>For example, to square the normalized floating-point lsRGB values before conversion to bRGB, use &quot;t_brgb(gamma=&quot;2)&gt;. The &quot;gamma&quot; option specifies that the desired brightness of the output device varies as the square of the pixel value in the stored data.</p> <p>Since lsRGB is the default working space for most transforms, you don't normally need to specify &quot;gamma&quot; -- the default value of 1.0 is correct.</p> <p>Contrariwise, the &quot;t_brgb&quot; export transform has a &quot;display_gamma&quot; option that specifies the gamma function for the output bytes. Therefore, t_brgb(display_gamma=&gt;2) square-roots the data before export (so that squaring them would yield numbers proportional to the desired luminance of a display device).</p> <p>The &quot;gamma&quot; option is kept for completeness, but unless you know it's what you really want, you probably don't actually want it: instead, you should consider working in a linear space and decoding/encoding the gamma of your import/export color space only as you read in or write out values. For example, generic images found on the internet are typically in the sRGB system, and can be imported to lsRGB via the &quot;!t_srgb&quot; transform or exported with &quot;t_srgb&quot; -- or other gamma-corrected 24-bit color systems can be handled directly with &quot;t_brgb&quot; and its &quot;display_gamma&quot; option.</p> </dd>
</dl> <h2>FUNCTIONS</h2> <h3>t_gamma</h3>
<pre>    $t = t_gamma($gamma);
</pre>
<p>This is an internal generator that is used to implement the standard &quot;gamma&quot; parameter for all color transforms. It is exported as well because many casual users just want to apply a gamma curve to existing data rather than doing anything more rigorous.</p>
<p>In the forward direction, &quot;t_gamma&quot; applies/decodes the gamma correction indicated -- e.g. if the $gamma parameter at generation time is 2, then the forward direction squares its input, and the inverse direction takes the square root (encodes the gamma correction).</p>
<p>Gamma correction is implemented using a sign-tolerant approach: all values have their magnitude scaled with the power law, regardless of the sign of the value.</p> <h3>t_brgb</h3>
<pre>    $t = t_brgb();
</pre>
<p>Convert lsRGB (normalized to [0,1]) to byte-scaled RGB ( [0,255] ). By default, &quot;t_brgb&quot; prepares byte values tuned for a display gamma of 2.2, which approximates sRGB (the standard output color coding for most computer displays). The difference between &quot;t_brgb&quot; and &quot;t_srgb&quot; in this usage is that &quot;t_srgb&quot; uses the actual spliced-curve approximation specified in the sRGB standard, while &quot;t_brgb&quot; uses a simple gamma law for export.</p>
<p>&quot;t_brgb&quot; accepts the following options, all of which may be abbreviated:</p>
<dl> 
<dt>gamma (default 1)</dt> 
<dd>If set, this is a gamma-encoding value for the original lsRGB, which is decoded before the transform.</dd> 
<dt>display_gamma (default 2.2)</dt> 
<dd>If set, this is the gamma of the display for which the output is intended. The default compresses the brightness vector before output (taking approximately the square root). This matches the &quot;standard gamma&quot; applied by MacOS and Microsoft Windows displays, and approximates the sRGB standard. See also &quot;t_srgb&quot;.</dd> 
<dt>clip (default 1)</dt> 
<dd>If set, the output is clipped to [0,256) in the forward direction and to [0,1] in the reverse direction.</dd> 
<dt>byte (default 1)</dt> 
<dd>If set, the output is converted to byte type in the forward direction. This is a non-reversible operation, because precision is lost in the conversion to bytes. (The reverse transform always creates a floating point value, since lsRGB exists on the interval [0,1] and an integer type would be useless.)</dd>
</dl> <h3>t_srgb</h3>
<p>Converts lsRGB (the internal floating-point base representation) to sRGB - the typical RGB encoding used by most computing devices. Since most computer terminals use sRGB, the representation's gamut is well matched to most computer monitors.</p>
<p>sRGB is a spliced standard, rather than having a direct gamma correction. Hence there is no way to adjust the output gamma. If you want to do that, use &quot;t_brgb&quot; instead.</p>
<p>&quot;t_srgb&quot; accepts the following options, all of which may be abbreviated:</p>
<dl> 
<dt>gamma (default 1)</dt> 
<dd>If set, this is a gamma-encoding value for the original lsRGB, which is decoded before the transform.</dd> 
<dt>byte (default 1)</dt> 
<dd>If set, this causes the output to be clipped to the range [0,255] and rounded to a byte type PDL (&quot;24-bit color&quot;). (The reverse transform always creates a floating point value, since lsRGB exists on the interval [0,1] and an integer type would be useless.)</dd> 
<dt>clip (default 0)</dt> 
<dd>If set, this causes output to be clipped to the range [0,255] even if the &quot;byte&quot; option is not set.</dd>
</dl> <h3>t_pc and t_pcp</h3>
<p>These two transforms implement a general purpose pseudocolor transformation. You input a monochromatic value (zero active dims) and get out an RGB value (one active dim, size 3). Because the most common use case is to generate sRGB values, the default output is sRGB -- you have to set a flag for lsRGB output, for example if you want to produce output in some other system by composing t_pc with a color transformation.</p>
<p>&quot;t_pc&quot; generates pseudocolor transforms (&quot;color maps&quot;) with a photometric interpretation of the input: the input data are considered to be proportional to some kind of measured luminance or similar physical parameter. This produces &quot;correct&quot; renderings of scenes captured by scientific cameras and similar instrumentation.</p>
<p>&quot;t_pcp&quot; generates pseudocolor transforms (&quot;color maps&quot;) with a perceptual interpretation of the input: the input data are considered to be proportional to the *perceptual* variation desired across the display. This produces &quot;correct&quot; renderings of many non-luminant types of data, such as temperature, Doppler shift, frequency plots, etc.</p>
<p>Both &quot;t_pc&quot; and &quot;t_pcp&quot; generate transforms based on a collection of named transformations stored in an internal database (the global hash ref $PDL::Transform::Color::pc_tab). The transformations come in two basic sorts: quasi-photometric transformations, which use luminance as the dominant varying parameter; and non- photometric transformations, which use hue or saturation as the dominant varying parameter. Only the photometric transformations get modified by &quot;t_pc&quot; vs &quot;t_pcp&quot; -- for example, t_pcp('rainbow') will yield the same transform as t_pc('rainbow').</p>
<p>Some of the color transformations are &quot;split&quot; and intended for display of signed data -- for example, the &quot;dop&quot; transformation fades red-to-white-to-blue and is intended for display of Doppler or similar signals.</p>
<p>NOTE: &quot;t_pc&quot; and &quot;t_pcp&quot; work BACKWARDS from most of the transformations in this package: they convert FROM a data value TO sRGB or lsRGB.</p>
<p>There are options to adjust input gamma and the domain of the transformation (e.g. if your input data are on [0,1000] instead of [0,1]).</p>
<p>If you feed in no arguments at all, either &quot;t_pc&quot; or &quot;t_pcp&quot; will list a collection of named pseudocolor transformations that work, on the standard output.</p>
<p>Options accepted are:</p>
<dl> 
<dt>gamma (default 1) - presumed encoding gamma of the input</dt> 
<dd>The input is *decoded* from this gamma value. 1 treats it as linear in luminance.</dd> 
<dt>lsRGB (default 0) - produce lsRGB output instead of sRGB.</dt> 
<dd>(this may be abbreviated &quot;l&quot; for &quot;linear&quot;)</dd> 
<dt>domain - domain of the input; synonym for irange.</dt> 
 
<dt>irange (default [0,1]) - input range of the data</dt> 
<dd>Input data are by default clipped to [0,1] before application of the color map. Specifying an undefined value causes the color map to be autoscaled to the input data, e.g. &quot;ir=&quot;[0,undef]&gt; causes the color map to be scaled from 0 to the maximum value of the input. For full autoscaling, use &quot;ir=&quot;[]&gt;.</dd> 
<dt>combination (default 0) - recombine r,g,b post facto</dt> 
<dd>This option allows you to perturb maps you like by mixing up r, g, and b after all the other calculations are done. You feed in a number from 0 to 5. If it's nonzero, you get a different combination of the three primaries. You can mock this up more compactly by appending &quot;-Cn&quot; to the (possibly abbreviated) name of the table. (Replace the 'n' with a number). <p>For example, if you specify the color table &quot;sepia&quot; or &quot;sepia-c0&quot; you'll get the sepiatone color table. If you specify &quot;sepia-c5&quot; you'll get almost the exact same color table as &quot;grepia&quot;.</p> </dd>
</dl>
<p>You can abbreviate color table names with unique abbreviations. Tables currently accepted, and their intended uses are:</p>
<dl> 
<dt>QUASI-PHOTOMETRIC PSEUDOCOLOR MAPS FOR NORMAL USE</dt> 

</dl> <dl> 
<dt>grey, gray, or mono (photometric)</dt> 
<dd>Simple monochrome.</dd> 
<dt>sepia, blepia, grepia, vepia, ryg - sepiatone and variants</dt> 
<dd>These use color scaling to enhance contrast in a simple luminance transfer. &quot;sepia&quot; is a black-brown-white curve reminiscent of sepia ink. The others are similar, but emphasize different primary colors. The 'ryg' duplicates sepiatone, but with green highlights to increase contrast in near-saturated parts of an image.</dd> 
<dt>heat</dt> 
<dd>This black-red-yellow-white is reminiscent of blackbody curves (but does not match them rigorously).</dd> 
<dt>pm3d, voy</dt> 
<dd>&quot;pm3d&quot; is the default color table for Gnuplot. It's a colorblind-friendly, highly saturated table with horrible aesthetics but good contrast throughout. &quot;voy&quot; is violet-orange-yellow. It's a more aesthetically pleasing colorblind- friendly map with a ton of contrast throughout the range.</dd> 
<dt>ocean</dt> 
<dd>deep green through blue to white</dd> 
<dt>spring, summer, autumn, winter</dt> 
<dd>These are reminiscent of the &quot;seasonal&quot; colors provided by MatLab. The &quot;spring&quot; is horrendous but may be useful for certain aesthetic presentations. Summer and Winter are similar to the sepia-like tables, but with different color paths. Autumn is similar to heat, but less garish.</dd>
</dl> 
<dl> 
<dt>SPLIT PSEUDOCOLOR MAPS FOR SIGNED QUANTITIES</dt> 

</dl> <dl> 
<dt>dop, dop1, dop2, dop3</dt> 
<dd>These are various presentations of signed information, originally intended to display Doppler shift. They are all quasi-photometric and split.</dd> 
<dt>vbg</dt> 
<dd>This is a violet-black-green signed fade useful for non-Doppler signed quantities. Quasi-photometric and split.</dd>
</dl> 
<dl> 
<dt>NON-PHOTOMETRIC PSEUDOCOLOR MAPS</dt> 

</dl> <dl> 
<dt>rainbow</dt> 
<dd>Colors of the rainbow, red through &quot;violet&quot; (magenta)</dd> 
<dt>wheel</dt> 
<dd>The full &quot;color wheel&quot;, including the controversial magenta-to-red segment</dd>
</dl>  <h3>t_cieXYZ, t_xyz</h3>
<p>The &quot;t_cieXYZ&quot; transform (also &quot;t_xyz&quot;, which is a synonym) converts the module-native lsRGB to the CIE XYZ representation. CIE XYZ is a nonphysical RGB-style system that minimally represents every physical color it is possible for humans to perceive in steady illumination. It is related to sRGB by a linear transformation (i.e. matrix multiplication) and forms the basis of many other color systems (such as CIE xyY).</p>
<p>CIE XYZ values are defined in such a way that they are positive definite for all human-perceptible colors, at the cost that the primaries are nonphysical (they correspond to no possible spectral color)</p>
<p>&quot;t_ciexyz&quot; accepts the following options:</p>
<dl> 
<dt>gamma (default 1)</dt> 
<dd>This is taken to be a coded gamma value in the original lsRGB, which is decoded before conversion to the CIE XYZ system.</dd> 
<dt>rgb_system (default undef)</dt> 
<dd>If present, this must be either the name of an RGB system or an RGB system descriptor hash as described in &quot;t_shift_rgb&quot;. If none is specified, then the standard linearized sRGB used by the rest of the module is assumed.</dd> 
<dt>use_system_gamma (default 0)</dt> 
<dd>If this flag is set, and &quot;rgb_system&quot; is set also, then the RGB side of the transform is taken to be gamma-encoded with the default value for that RGB system. Unless you explicitly specify an RGB system (with a name or a hash), this flag is ignored.</dd>
</dl> <h3>t_rgi</h3>
<p>Convert RGB to RG chroma with a separate intensity channel.</p>
<p>Note that intensity is just the average of the R, G, and B values. If you want perceptible luminance, use t_rgl or t_ycbcr instead.</p> <h3>t_xyy and t_xyY</h3>
<p>Convert from sRGB to CIE xyY. The &quot;xyY&quot; system is part of the CIE 1931 color specification. Luminance is in the 2 coordinate, and chrominance x and y are in the 0 and 1 coordinates.</p>
<p>This is the coordinate system in which &quot;chromaticity diagrams&quot; are plotted. It is capable of representing every illuminant color that can be perceived by the typical human eye, and also many that can't, with positive-definite coordinates.</p>
<p>Most of the domain space (which runs over [0-1] in all three dimensions) is inaccessible to most displays, because RGB gamuts are generally smaller than the actual visual gamut, which in turn is a subset of the actual xyY data space.</p> <h3>t_cielab or t_lab</h3>
<pre>    $t = t_cielab();
</pre>
<p>Convert RGB to CIE Lab colors. &quot;Lab&quot; stands for Lightness, &quot;a&quot;, and &quot;b&quot;, representing the overall luminance detection and two opponent systems (a: red/green, and b:yellow/blue) in the human eye. Lab colors are approximately perceptually uniform: they're mapped using a nonlinear transformation involving cube roots. Lab has the property that Euclidean distances of equal size in the space yield approximately equal perceptual shifts in the represented color.</p>
<p>Lightness runs 0-100, and the a and b opponent systems run -100 to +100.</p>
<p>The Lab space includes the entire CIE XYZ gamut and many &quot;impossible colors&quot;. that cannot be represented directly with physical light. Many of these &quot;impossible colors&quot; (also &quot;chimeric colors&quot;) can be experienced directly using visual fatigue effects, and can be classified using Lab.</p>
<p>Lab is easiest to convert directly from XYZ space, so the &quot;t_lab&quot; constructor returns a compound transform of &quot;t_xyz2lab&quot; and &quot;t_xyz&quot;.</p> <h3>t_xyz2lab</h3>
<pre>    $t = t_xyz2lab();
</pre>
<p>Converts CIE XYZ to CIE Lab.</p> <h3>t_cmyk</h3>
<p>converts rgb to cmyk in the most straightforward way (by subtracting RGB values from unity).</p>
<p>CMYK and other process spaces are very complicated; this transform presents only a relatively simple conversion that does not take into account ink gamut variation or many other effects.</p>
<p>There *is* a provision for halftone gamma correction: &quot;htgamma&quot;, which works exactly like the rgb gamma correction but is applied to the CMYK output.</p>
<p>Options:</p>
<dl> 
<dt>gamma (default 1)</dt> 
<dd>The standard gamma affecting the RGB cube</dd> 
<dt>htgamma (default 1)</dt> 
<dd>A &quot;halftone gamma&quot; that is suitable for non-wash output processes such as halftoning. it acts on the CMYK values themselves.</dd> 
<dt>byte (default 0)</dt> 
<dd>If present, the CMYK side is scaled to 0-255 and converted to a byte type.</dd>
</dl> <h3>t_hsl and t_hsv</h3>
<pre>    $rgb = $hsl-&gt;invert($t_hsl());
</pre>
<p>HSL stands for Hue, Saturation, Lightness. It's not an absolute color space, simply derived from each RGB (by default, linearized sRGB). it has the same gamut as the host RGB system. The coordinates are hexagonal on the (RYGCBM) hexagon, following the nearest face of the (diagonally sliced) RGB cube.</p>
<p>HSL is a double-cone system, so iso-L surfaces are close to the plane perpendicular to the double-diagonal white/illuminant line R=G=B. This has the effect of reducing saturation at high lightness levels, but maintains luminosity independent of saturation. Maximum saturation occurs when S=1 and L=0.5; at higher values of L, colors grow less saturated and more pastel, so that L follows total luminosity of the output.</p>
<p>HSV is a stacked-cone system: iso-V surfaces are parallel to the bright faces of the RGB cube, so maximal bright saturation occurs when S=1 and V=1. This means that output luminosity drops with saturation, but due to Helmholtz-Kolrausch effect (linking saturation to apparent brightness) the <i>perceived</i> brightness is less S-dependent: V follows total <i>apparent brightness</i> of the output, though output luminosity drops with S.</p>
<p>You can represent out-of-gamut values in either system, by using S values greater than unity, or &quot;illegal&quot; V or L values.</p>
<p>Hue, Saturation, and (Lightness or Value) each run from 0 to 1.</p>
<p>By default, the hue value follows a sin**4 scaling along each side of the RYGCBM hexagon. This softens the boundaries near the edges of the RGB cube, giving a better peceptual &quot;color-wheel&quot; transition between hues. There is a flag to switch to the linear behavior described in, e.g., the Wikipedia article on the HSV system.</p>
<p>You can encode the Lightness or Value with a gamma value (&quot;lgamma&quot;) if desired.</p>
<p>Options:</p>
<dl> 
<dt>gamma (default 1)</dt> 
<dd>Treat the base RGB as gamma-encoded (default 1 is linear)</dd> 
<dt>lgamma (default 1)</dt> 
<dd>Treat the L coordinate as gamma-encoded (default 1 is linear).</dd> 
<dt>hsv (default 0 if called as &quot;t_hsl&quot;, 1 if called as &quot;t_hsv&quot;)</dt> 
<dd>Sets which of the HSL/HSV transform is to be used.</dd> 
<dt>hue_linear (default 0)</dt> 
<dd>This flag determines how the hue (&quot;angle&quot;) is calculated. By default, a sin**4 scaling is used along each branch of the RYGCBM hexagon, to soften the perceptual effects at the corners. If you set this flag, then the calculated &quot;hue&quot; is linear along each branch of the hexagon, to match (e.g.) the Wikipedia definition.</dd>
</dl> <h3>t_shift_illuminant</h3>
<p>&quot;t_new_illuminant&quot; shifts a color from an old RGB system to a new one with a different white point. It accepts either a PDL containing a CIE xyY representation of the new illuminant, or a name of the new illuminant, and some options.</p>
<p>Because this is shifting RGB to RGB in the same representation, gamma transformations get re-encoded afterward: if you use, for example, &quot;gamma=&gt;2&quot;, then the RGB values are squared, then transformed, then square-rooted.</p>
<p>Options are:</p>
<dl> 
<dt>gamma (default=1)</dt> 
<dd>If present, this is the gamma coefficient for the representation of both the source and destination RGB spaces.</dd> 
<dt>from (default=&quot;D65&quot;)</dt> 
<dd>If present, this is the xyY or name of the OLD illuminant. The default is D65, the illuminant for sRGB (and therefore lsRGB as well).</dd> 
<dt>basis (default=&quot;sRGB&quot;)</dt> 
<dd>If present, this needs to be either &quot;sRGB&quot; or &quot;XYZ&quot; (case insensitive). If it's sRGB, the input and output are treated as standard lsRGB coordinates. If it's XYZ, then the input and output are in CIE XYZ coordinates.</dd> 
<dt>method (default=&quot;Bradford&quot;)</dt> 
<dd>This can be &quot;Bradford&quot;, &quot;Von Kries&quot;, &quot;XYZ&quot;, or a 3x3 matrix Ma (see &quot;http://www.brucelindbloom.com/index.html?WorkingSpaceInfo.html&quot;)</dd>
</dl> <h3>t_shift_rgb</h3>
<pre>  $t = t_shift_rgb(&quot;NTSC&quot;,{from=&gt;&quot;sRGB&quot;});
</pre>
<p>Shifts the primary color basis of the lsrgb TO the destination system. Most named RGB systems have an associated preferred gamma, but that is ignored by default: the RGB values are treated as if they are all linear representations. You can specify EITHER the name of the system OR the specific RGB parameters for that system.</p>
<p>The RGB parameters, if you specify them, need to be in the form of a hash ref. The hash keys should be the same as would be returned by &quot;PDL::Transform::Color::get_rgb&quot;. All the keys must be present, except for gamma (which is ignored).</p>
<p>Alternatively, you can use the name of a known system. These are listed in the documentation for &quot;PDL::Transform::Color::get_rgb&quot;.</p>
<p>&quot;t_shift_rgb&quot; takes several options.</p>
<dl> 
<dt>gamma (default 1)</dt> 
<dd>The input triplets are assumed to be encoded with this gamma function. The default assumes linear representation.</dd> 
<dt>ogamma (default gamma)</dt> 
<dd>The output triplets are assumed to need encoding with this gamma function.</dd> 
<dt>use_system_gammas (default 0)</dt> 
<dd>This overrides the settings of &quot;gamma&quot; and &quot;ogamma&quot;, and encodes/decodes according to the original system.</dd> 
<dt>wp_method (default undef)</dt> 
<dd>This is the whitepoint shift method used to change illuminant value between systems with different whitepoints. See &quot;t_shift_illuminant&quot; for an explanation.</dd> 
<dt>from (default &quot;sRGB&quot;)</dt> 
<dd>This is the RGB system to convert from, in the same format as the system to convert to (names or a hash ref as described).</dd>
</dl> <h3>PDL::Transform::Color::xyy_from_D</h3>
<pre>     $xyy = PDL::Transform::Color::xyy_from_D($D_value)
</pre>
<p>This utility routine generates CIE xyY system colorimetric values for standard CIE D-class illuminants (e.g., D50 or D65). The illuminants are calculated from a standard formula and correspond to black body temperatures between 4,000K and 250,000K. The D value is the temperature in K divided by 100, e.g. broad daylight is D65, corresponding to 6500 Kelvin.</p>
<p>This is used for calculating standard reference illuminants, to convert RGB values between illuminants.</p>
<p>For example, sRGB uses a D65 illuminant, but many other color standards refer to a D50 illuminant.</p>
<p>The colorimetric values are xy only; the Y coordinate can be specified via an option, or defaults to 0.5.</p>
<p>This routine is mainly used by &quot;xyy_from_illuminant&quot;, which handles most of the CIE-recognized standard illuminant sources including the D's.</p>
<p>See &quot;t_xyy&quot; for a description of the CIE xyY absolute colorimetric system.</p>
<p>&quot;xyy_from_D&quot; accepts the following options:</p>
<dl> 
<dt>Y - the Y value of the output xyY coordinate</dt> 

</dl> <h3>PDL::Transform::Color::xyy_from_illuminant</h3>
<pre>     $xyy = PDL::Transform::Color::xyy_from_illuminant($name)
</pre>
<p>This utility routine generates CIE xyY system colorimetric values for all of the standard CIE illuminants. The illuminants are looked up in a table populated from the CIE publication <i>Colorimetry</i>, 3rd edition.</p>
<p>The illuminant of a system is equivalent to its white point -- it is the location in xyY absolute colorimetric space that corresponds to &quot;white&quot;.</p>
<p>CIE recognizes many standard illuminants, and (as of 2017) is in the process of creating a new set -- the &quot;L&quot; series illuminants -- that is meant to represent LED lighting.</p>
<p>Proper treatment of an illuminant requires a full spectral representation, which the CIE specifies for each illuminant. Analysis of that spectrum is a major part of what CIE calls &quot;Color rendering index (CRI)&quot; for a particular light source. PDL::Transform::Color is a strictly tri-coordinate system and does not handle the nuances of spectral effects on CRI. In effect, all illuminants are treated as having a CRI of unity (perfect).</p>
<p>Illuminants that are understood are:</p>
<ul> <li>a 3-PDL in CIE xyY coordinates</li> <li>a CIE standard name</li>
</ul>
<p>The CIE names are:</p>
<dl> 
<dt>A - a gas-filled tungsten filament lamp at 2856K</dt> 
 
<dt>B - not supported (deprecated by CIE)</dt> 
 
<dt>C - early daylight simulant, replaced by the D[n] sources</dt> 
 
<dt>D[n] - Blackbody radiation at 100[n] Kelvin (e.g. D65)</dt> 
 
<dt>F[n] - Fluorescent lights of various types (n=1-12 or 3.1-3.15)</dt> 
 
<dt>HP[n] - High Pressure discharge lamps (n=1-5)</dt> 
 
<dt>L[n] - LED lighting (not yet supported)</dt> 

</dl> <h3>PDL::Transform::Color::get_rgb</h3>
<pre>    my $rgb_hash = get_rgb( $name );
</pre>
<p>&quot;PDL::Transform::Color::get_rgb&quot; is an internal routine that retrieves a set of RGB primary colors from an internal database. There are several named RGB systems, with different primary colors for each. The primary colors are represented as CIE xyY values in a returned hash ref.</p>
<p>The return value is a hash ref with the following fields:</p>
<dl> 
<dt>gamma - the specified gamma of that RGB system (or 2.2, for sRGB)</dt> 
 
<dt>w_name - the name of the illuminant / white-point for that system</dt> 
 
<dt>w - the xyY value of the illuminant / white-point for that system</dt> 
 
<dt>r - the xyY value of the red primary color at unit intensity</dt> 
 
<dt>g - the xyY value of the green primary color at unit intensity</dt> 
 
<dt>b - the xyY value of the blue primary color at unit intensity</dt> 

</dl>
<p>As of 1.007, because this module now uses PDL::Graphics::ColorSpace for some calculations, the hash ref will also include fields used by that module.</p>
<p>Recognized RGB system names are:</p>
<dl> 
<dt>Adobe - Adobe's 1998 RGB, intended to encompass nearly all of the CMYK gamut (gamma=2.2, white=D65)</dt> 
 
<dt>Apple - Apple's display standard from c. 1990 - c. 2010 (gamma=1.8, white=D65)</dt> 
 
<dt>Best - Wide-gamut RGB developed by Don Hutcheson (www.hutchcolor.com) (gamma=2.2, white=D50)</dt> 
 
<dt>Beta - Bruce Lindbloom's optimized ultra-wide-gamut RGB (gamma=2.2, white=D50)</dt> 
 
<dt>Bruce - Bruce Fraser's conservative-gamut RGB space for 8-bit editing (gamma=2.2, white=D65)</dt> 
 
<dt>BT 601 - ITU-R standard BT.601 (used for MPEG &amp; SDTV) (gamma=2.2, white=D65)</dt> 
 
<dt>BT 709 - ITU-R standard BT.709 (used for HDTV) (gamma=2.2, white=D65)</dt> 
 
<dt>CIE - CIE 1931 calibrated color space (based on physical emission lines) (gamma=2.2, white=E)</dt> 
 
<dt>ColorMatch - quasi-standard from c.1990 -- matches Radius Pressview CRT monitors. (gamma=1.8, white=D50)</dt> 
 
<dt>Don 4 - wide-gamut D50 working space gets the Ektachrome color gamut (gamma=2.2, white=D50)</dt> 
 
<dt>ECI v2 - RGB standard from the European Color Initiative (gamma=1, white=D50)</dt> 
 
<dt>Ekta PS5 - developed by Joseph Holms (www.josephholmes.com) for scanned Ektachrome slides (gamma=2.2, white=D50)</dt> 
 
<dt>NTSC - National Television System Committee (U.S. analog TV standard) (gamma=2.2, white=C)</dt> 
 
<dt>PAL - Phase Alternating Line (U.K. analog TV standard) (gamma = 2.2, white=D65)</dt> 
 
<dt>ProPhoto - Wide gamut from Kodak, designed for photo output. (gamma=1.8, white=D60)</dt> 
 
<dt>ROMM - Synonym for ProPhoto (gamma=1.8, white=D60)</dt> 
 
<dt>SECAM - Séquentiel de Couleur À Mémoire (French analog TV standard) (gamma=2.2, white=D65)</dt> 
 
<dt>SMPTE-C - Soc. Motion Pict. &amp; TV Engineers (current U.S. TV standard) (gamma=2.2, white=D65)</dt> 
 
<dt>sRGB - Standard for consumer computer monitors (gamma~2.2, white=D65)</dt> 
 
<dt>wgRGB - Wide Gamut RGB (gamma=2.2, white=D50)</dt> 

</dl> <h2>AUTHOR</h2>
<p>Copyright 2017, Craig DeForest (deforest@boulder.swri.edu). This module may be modified and distributed under the same terms as PDL itself. The module comes with NO WARRANTY.</p>
