---
title: "mtf_generate_rectangle(1)"
name: "mtf_generate_rectangle"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtf_generate_rectangle/"
description: "mtf_generate_rectangle – generate images containing edges with known MTF50 values"
---

<p>mtf_generate_rectangle – generate images containing edges with known MTF50 values</p> <h2>SYNOPSIS</h2>
<pre><code>mtf_generate_rectangle [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>mtf_generate_rectangle</b> renders an image (default rect.png) containing a rectangle rotated through the specified angle; other polygonal objects can also be rendered. The image is generated with a specified type of point spread function (PSF), which can either be a simple Gaussian, or a diffraction pattern with an optional optical low-pass filter. Various parameters can be adjusted to produce the desired size / shape of the PSF. Sensor noise is simulated using either a simple additive Gaussian model, or a more sophisticated sensor noise model. The program reports the analytical MTF50 value of the rendered edges. <b>mtf_generate_rectangle</b> can be used to evaluate the accuracy of the <b>mtf_mapper</b> tool, since the accuracy of the images generated with <b>mtf_generate_rectangle</b> have been validated by third parties.</p> <h2>OPTIONS</h2>
<p><b>--b16</b></p>
<p>Render output image as a linear intensity 16-bit grayscale image (default is 8 bits gamma corrected)</p>
<p><b>-l</b></p>
<p>Render output image as a linear grayscale image (default is sRGB gamma)</p>
<p><b>-d</b> <i>pixels</i></p>
<p>Dimension of the long edge of the rectangle, in pixels. Please note that MTF Mapper may produce inaccurate results if this parameter is below 35 pixels.</p>
<p><b>-x</b> <i>pixels</i></p>
<p>Sub-pixel offset applied to rendered rectangle, x-axis direction.</p>
<p><b>-y</b> <i>pixels</i></p>
<p>Sub-pixel offset applied to rendered rectangle, y-axis direction.</p>
<p><b>-b</b> <i>std. dev</i></p>
<p>Specify the standard deviation of the Gaussian point spread function (PSF) with which the edges are sampled. This parameter effectively controls the resulting MTF50 value of the edges. Mutually exclusive with <b>-m</b>.</p>
<p><b>-m</b> <i>mtf50</i></p>
<p>Directly specify the desired MTF50 value. This indirectly controls the Gaussian PSF standard deviation. Mutually exclusive with <b>-b</b>.</p>
<p><b>-a</b> <i>angle</i></p>
<p>Specify the angle (in degrees) at which the rectangle is generated. Useful for characterising MTF measurement accuracy as a function of edge orientation</p>
<p><b>-r</b> <i>ratio</i></p>
<p>Specify the aspect ratio of the rectangle in the range [0,1]. Ratios above 1.0 are clipped. The aspect ratio is adjusted so that the rectange is at least one pixel wide. Very thin rectangles (&lt; 25 pixels wide) are not ideal for use with MTF Mapper.</p>
<p><b>--esf-only</b></p>
<p>Render only a cross-section across the edge of the rectangle at a 1/32th pixel spacing. This is mainly useful for performing synthetic image accuracy measurements, but can be used to generate Point Spread Functions (PSFs) for the <i>box</i> and <i>4dot-olpf</i> Airy pattern variants (these PSFs are hard to compute analytically). Default output filename is <i>profile.txt</i>, but can be specified with <b>-o</b>.</p>
<p><b>-o</b> <i>filename</i></p>
<p>Specify the name of the output file</p>
<p><b>-h</b></p>
<p>Displays usage information</p> <h2>NOISE OPTIONS</h2>
<p><b>-n</b> <i>std. dev</i></p>
<p>Specify the noise standard deviation [0-1) of the Gaussian noise that is added to the image. This invokes the simplified noise model (which is also the default), which produces noise that is independent of signal level. A more accurate sensor noise model can be obtained with the full sensor noise model (<b>--read-noise</b>, etc.); See examples below.</p>
<p><b>--adc-depth</b> <i>bits</i></p>
<p>Number of bits used in full noise model ADC. This parameter effectively scales photon shot noise. Recommended value is 12.</p>
<p><b>--adc-gain</b> <i>electrons</i></p>
<p>Number of electrons per DN, i.e., the ADC gain of the full noise model. Recommended value is 2.64.</p>
<p><b>--pattern-noise</b> <i>fraction</i></p>
<p>Magnitude of Pixel Response Non-Uniformity (PRNU) component of full noise model. Recommended value is 0.0085.</p>
<p><b>--read-noise</b> <i>std. dev</i></p>
<p>Standard deviation of read noise component of full noise model, in electrons. Recommended value is 3.7.</p>
<p><b>-c</b> <i>factor</i></p>
<p>Reduce edge contrast by <i>factor</i>, i.e., if <i>factor</i> is 0.3, then the edge contrast is 1 - 0.3 = 0.7.</p>
<p><b>-s</b> <i>seed</i></p>
<p>Specify the random seed for the RNG used to generate the additive Gaussian noise.</p> <h2>PSF/RENDERING OPTIONS</h2>
<p><b>-p</b> <i>gaussian|gaussian-sampled|airy|airy-box|airy-4dot-olpf|wavefront|wavefront-box</i></p>
<p>Specify the desired PSF type. PSF types <i>gaussian</i> and <i>gaussian-sampled</i> accept the <b>-m</b> and <b>-b</b> arguments to control PSF shape, and produce, unsurprisingly, Gaussian-shaped PSFs. Note that these PSFs are pure Gaussians, i.e., they have not been convolved with the photosite aperture, and are therefore not (directly) useful for sensor simulations.</p><p> </p>
<p>The remaining PSFs, namely <i>airy</i>, <i>airy-box</i>, <i>airy-4dot-olpf</i>, <i>wavefront</i> and <i>wavefront-box</i> simulate an Airy pattern PSF, such as would be observed when diffraction through a circular aperture is considered. These accept the <b>--lambda</b>, <b>--pixel-pitch</b> and <b>--aperture</b> arguments to control the diffraction pattern. The <i>airy</i> PSF models only diffraction, and does not include convolution with a photosite aperture. In contrast, the <i>airy-box</i> PSF includes this final convolution step, and is thus a useful PSF for simulating lens + sensor combinations that do not include an Optical Low-Pass Filter (OLPF), also commonly called an Anti-Aliasing (AA) filter.</p>
<p>The <i>wavefront</i> PSF is similar to the <i>airy</i> PSF, and the <i>wavefront-box</i> PSF is similar to the <i>airy-box</i> PSF; the main difference being that the wavefront-PSFs can model the effects of defocus and spherical aberration in addition to aperture diffraction. The <b>--w020</b> option controls the amount of defocus, and the <b>--w040</b> option controls the amount of spherical aberration.</p>
<p> </p>
<p>Lastly, the <i>airy-4dot-olpf</i> PSF simulates a lens + OLPF + sensor combination, assuming that the AA filter is a 4-way beam splitter (e.g., Lithium Niobate birefringent designs) with a displacement of 0.35 pixels, which appears to match current Nikon DSLR sensor designs.</p> <p><b>--airy-samples</b> <i>n</i></p>
<p>Number of half-samples (n) per axis per pixel for Airy PSFs (actual number of samples is (2n+1)^2).</p>
<p><b>--olpf-offset</b> <i>pixels</i></p>
<p>4-dot OLPF beam splitter offset, default value is 0.35.</p>
<p><b>--lambda</b> <i>micron</i></p>
<p>Specify the wavelength of the light to simulate when rendering diffraction PSFs, in micron.</p>
<p><b>--pixel-pitch</b> <i>micron</i></p>
<p>Specify the photosite pitch of the sensor. This is required to convert the wavelength parameter into a pixel-scale value.</p>
<p><b>--aperture</b> <i>f-number</i></p>
<p>Specify the relative aperture (f-number) of the lens used to render a diffraction PSF.</p>
<p><b>--w020</b> <i>magnitude</i></p>
<p>Specify the magnitude of defocus applied to the <i>wavefront</i> and <i>wavefront-box</i> PSF models. The <i>magnitude</i> is expressed as a multiple of the wavelength, meaning <b>--w020 1.0</b> results in a defocus wavefront distortion with a magnitude of one lambda (0.55 micron by default) at the edge of the simulated exit pupil. Note that changing the simulated lens aperture will change the size of the simulated exit pupil, and will therefore affect the amount of simulated defocus.</p><p>The recommended range for the defocus magnitude is [-20, 20]; values outside this range may lead to unacceptable truncation of the simulated PSF.</p> <p><b>--w040</b> <i>magnitude</i></p>
<p>Specify the magnitude of spherical aberration applied to the <i>wavefront</i> and <i>wavefront-box</i> PSF models. The <i>magnitude</i> is expressed as a multiple of the wavelength, meaning <b>--w040 1.0</b> results in a spherical aberration wavefront distortion with a magnitude of one lambda (0.55 micron by default) at the edge of the simulated exit pupil. Note that changing the simulated lens aperture will change the size of the simulated exit pupil, and will therefore affect the amount of simulated spherical aberration.</p><p>The recommended range for the spherical aberration magnitude is [-20, 20]; values outside this range may lead to unacceptable truncation of the simulated PSF.</p> <p><b>--target-poly</b> <i>filename</i></p>
<p>Target polygon data file. This option overrides the default target (a rectangle) with the geometry of the polygons specified in filename. The format of this file is just</p> <pre>_number_of_vertices_
_x1_ _y1_
_x2_ _y2_
...</pre> <p>which can be repeated for additional polygons. The polygons should be simple, but may be concave, and should have fewer than 400 vertices. The default ROI will range from (0,0) up to the extent of the vertices; see the <b>--roi-</b> options to override this behaviour.</p> <p><b>--photosite-geom</b> <i>square|circle|rounded-square</i></p>
<p>Photosite aperture geometry, default is <i>square</i>. The <i>circle</i> and <i>rounded-square</i> are 64-sided polygonal aproximations. If you require a more general aperture geometry, use the <b>--photosite-poly</b> option.</p>
<p><b>--photosite-poly</b> <i>filename</i></p>
<p>Photosite aperture polygon file name. The origin is (0,0), with a 100% fill-factor square pixel defined as the region (-0.5, -0.5) to (0.5, 0.5). The format of <i>filename</i> is the same as that of <b>--target-poly</b>.</p>
<p><b>--roi-height</b> <i>pixels</i>, <b>--roi-width</b> <i>pixels</i>, <b>--roi-col</b> <i>pixels</i>, <b>--roi-row</b> <i>pixels</i></p>
<p>Specify the Region Of Interest (ROI) that should be rendered, the region (row, col) to (row + height, col + width). This is useful for generating a fixed-size output image, or just rendering a subset of a larger geometry (see <b>--target-poly</b>).</p>
<p><b>--fill-factor</b> <i>factor</i></p>
<p>Fill-factor of photosite [0.01,1], default is 1.0.</p> <h2>EXAMPLES AND NOTES</h2>
<p>This utility supports both a simple Gaussian noise model, and a signal-dependent noise model that models sensor noise more accurately. If you just need <i>some</i> noise, then the simple model (specified with the <b>-n</b> parameter) will be sufficient. This method can also be used to generate noise-free images.</p>
<p><b>Noise free images</b></p>
<p>mtf_generate_rectangle -n 0 ...</p>
<p><b>Simple noise model</b></p>
<p>mtf_generate_rectangle -n 0.01 ...</p><p>#Additive Gaussian white noise with a standard deviation of 1%. This is the default option.</p> <p><b>Full noise model</b></p>
<p>mtf_generate_rectangle --pattern-noise 0.0085 --read-noise 3.7 --adc-gain 2.64 --adc-depth 12 -c 0.2</p><p>#Realistic simulation of Nikon D7000 noise.</p> <p><b>Dynamic range and headroom</b></p>
<p>The default <b>-c</b> parameter setting (0.1) will cause the edge to span the range [0.05, 0.95], leaving some dynamic range for subsequent processing steps. For example, the additive noise will be clipped if there is no headroom for the outer tails of the noise distribution. The headroom is also criticial for other types of image processing, e.g., sharpening or resizing. When in doubt, rather specify some extra headroom (<b>-c</b> 0.2), especially if you push the noise levels higher.</p>
<p><b>Linear vs. Gamma corrected values</b></p>
<p>By default, mtf_generate_rectangle will generate output files with linear intensities only when 16-bit output is specified (<b>--b16</b>). This implies that if no parameters are specified, then <b>mtf_generate_rectangle</b> will generate 8-bit files in the SRGB space, i.e., intensities will be gamma corrected. You can override this behaviour with the <b>-l</b> switch, which will force linear 8-bit values. It is crucial that you keep track of whether you are dealing with gamma-corrected intensities or not. For example, <b>mtf_mapper</b> will not measure correct MTF values if there is a gamma mismatch (i.e., generated with linear 8-bit intensities but processed as if images were gamma corrected). Please use the <b>-l</b> switch with <b>mtf_mapper</b> if you generated your test images with the <b>-l</b> switch of <b>mtf_generate_rectangle</b>.</p><p> </p>
<p>Better yet, always use 16-bit images, since all the MTF Mapper tools assume they are linear.</p> <p><b>Spherical aberration example</b></p>
<p>mtf_generate_rectangle -p wavefront-box --aperture 2.8 --w040 4.0</p><p>#Enough spherical aberration to produce the characteristic &quot;glow&quot;</p> <h2>AUTHOR</h2>
<p><b>Frans van den Bergh</b> &lt;fvdbergh@gmail.com&gt;</p>
<p>Author.</p>
