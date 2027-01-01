---
title: "TIFFcolor(3)"
name: "tiffcolor"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffcolor/"
description: "TIFFcolor – color conversion routines"
---

<p>TIFFcolor – color conversion routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>int TIFFYCbCrToRGBInit(TIFFYCbCrToRGB *ycbcr, float *luma, float *refBlackWhite)</b></dt> 

</dl><dl> 
<dt><b>void TIFFYCbCrtoRGB(TIFFYCbCrToRGB *ycbcr, uint32_t Y, int32_t Cb, int32_t Cr, uint32_t *R, uint32_t *G, uint32_t *B)</b></dt> 

</dl><dl> 
<dt><b>int TIFFCIELabToRGBInit(TIFFCIELabToRGB *cielab, const TIFFDisplay *displayw, float *refWhite)</b></dt> 

</dl><dl> 
<dt><b>void TIFFCIELabToXYZ(TIFFCIELabToRGB *cielab, uint32_t L, int32_t a, int32_t b, float *X, float *Y, float *Z)</b></dt> 

</dl><dl> 
<dt><b>void TIFFXYZToRGB(TIFFCIELabToRGB *cielab, float X, float Y, float Z, uint32_t *R, uint32_t *G, uint32_t *B)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>TIFF supports several color spaces for images stored in that format. There is usually a problem of application to handle the data properly and convert between different colorspaces for displaying and printing purposes. To simplify this task <b>libtiff</b> implements several color conversion routines itself. In particular, these routines used in the TIFFRGBAImage interface.</p>
<p><b>TIFFYCbCrToRGBInit()</b> used to initialize <i>YCbCr</i> to <i>RGB</i> conversion state.</p>
<p><b>Note:</b></p> <p>The calling program is responsible for allocating and releasing the required buffer for the structure <b>TIFFYCbCrToRGB</b> and its required tables, pointed to by <i>ycbcr</i>. The pointers to these tables are stored in the structure <b>TIFFYCbCrToRGB</b>, which is located at the beginning of that buffer. Thus, this memory has to be allocated as shown in the example below.</p><p><b>TIFFYCbCrToRGB</b> is defined in <b>tiffio.h</b> as:</p> 
<pre>typedef struct {                /* YCbCr-&gt;RGB support */
        TIFFRGBValue* clamptab; /* range clamping table */
        int*          Cr_r_tab;
        int*          Cb_b_tab;
        int32_t*      Cr_g_tab;
        int32_t*      Cb_g_tab;
        int32_t*      Y_tab;
} TIFFYCbCrToRGB;
</pre>
<p><i>luma</i> is a float array of three values representing proportions of the red, green and blue in luminance, Y (see section 21 of the TIFF 6.0 specification, where YCbCr images are discussed). <b>TIFFTAG_YCBCRCOEFFICIENTS</b> hold these values in TIFF file. <i>refBlackWhite</i> is a float array of 6 values which specifies a pair of headroom and footroom image data values (codes) for each image component (see section 20 of the TIFF 6.0 specification where the colorimetry fields are discussed). <b>TIFFTAG_REFERENCEBLACKWHITE</b> is responsible for storing these values in TIFF file. The following code snippet should help to understand the the technique:</p> 
<pre>float *luma, *refBlackWhite;
uint16_t hs, vs;
/* Initialize structures */
TIFFYCbCrToRGB *ycbcr = (TIFFYCbCrToRGB*)
    _TIFFmalloc(TIFFroundup(sizeof(TIFFYCbCrToRGB), sizeof(long))
        + 4*256*sizeof(TIFFRGBValue)
        + 2*256*sizeof(int)
        + 3*256*sizeof(int32_t));
if (ycbcr == NULL) {
    TIFFError(&quot;YCbCr-&gt;RGB&quot;,
    &quot;No space for YCbCr-&gt;RGB conversion state&quot;);
    exit(0);
}
TIFFGetFieldDefaulted(tif, TIFFTAG_YCBCRCOEFFICIENTS, &amp;luma);
TIFFGetFieldDefaulted(tif, TIFFTAG_REFERENCEBLACKWHITE, &amp;refBlackWhite);
if (TIFFYCbCrToRGBInit(ycbcr, luma, refBlackWhite) &lt; 0) {
    exit(0);
}
/* Start conversion */
uint32_t r, g, b;
uint32_t Y;
int32_t Cb, Cr;
for each pixel in image {
    TIFFYCbCrtoRGB(img-&gt;ycbcr, Y, Cb, Cr, &amp;r, &amp;g, &amp;b);
}
/* Free state structure */
_TIFFfree(ycbcr);
</pre>
<p><b>TIFFCIELabToRGBInit()</b> initializes the <i>CIE L*a*b* 1976</i> to <i>RGB</i> conversion state. <b>TIFFCIELabToRGB</b> is defined as:</p> 
<pre>#define CIELABTORGB_TABLE_RANGE 1500
typedef struct {                                /* CIE Lab 1976-&gt;RGB support */
    int      range;                             /* Size of conversion table */
    float    rstep, gstep, bstep;
    float    X0, Y0, Z0;                        /* Reference white point */
    TIFFDisplay display;
    float    Yr2r[CIELABTORGB_TABLE_RANGE + 1]; /* Conversion of Yr to r */
    float    Yg2g[CIELABTORGB_TABLE_RANGE + 1]; /* Conversion of Yg to g */
    float    Yb2b[CIELABTORGB_TABLE_RANGE + 1]; /* Conversion of Yb to b */
} TIFFCIELabToRGB;
</pre>
<p><i>display</i> is a display device description, declared as:</p> 
<pre>typedef struct {
    float d_mat[3][3]; /* XYZ -&gt; luminance matrix */
    float d_YCR;       /* Light o/p for reference white */
    float d_YCG;
    float d_YCB;
    uint32_t d_Vrwr;   /* Pixel values for ref. white */
    uint32_t d_Vrwg;
    uint32_t d_Vrwb;
    float d_Y0R;       /* Residual light for black pixel */
    float d_Y0G;
    float d_Y0B;
    float d_gammaR;    /* Gamma values for the three guns */
    float d_gammaG;
    float d_gammaB;
} TIFFDisplay;
</pre>
<p>For example, one can use sRGB device, which has the following parameters:</p> 
<pre>TIFFDisplay display_sRGB = {
    {   /* XYZ -&gt; luminance matrix */
        {  3.2410F, -1.5374F, -0.4986F },
        {  -0.9692F, 1.8760F, 0.0416F },
        {  0.0556F, -0.2040F, 1.0570F }
    },
    100.0F, 100.0F, 100.0F, /* Light o/p for reference white */
    255, 255, 255,          /* Pixel values for ref. white */
    1.0F, 1.0F, 1.0F,       /* Residual light o/p for black pixel */
    2.4F, 2.4F, 2.4F,       /* Gamma values for the three guns */
};
</pre>
<p><i>refWhite</i> is a color temperature of the reference white. The <b>TIFFTAG_WHITEPOINT</b> contains the chromaticity of the white point of the image from where the reference white can be calculated using following formulae:</p> 
<pre>refWhite_Y = 100.0
refWhite_X = whitePoint_x / whitePoint_y * refWhite_Y
refWhite_Z = (1.0 - whitePoint_x - whitePoint_y) / whitePoint_y * refWhite_X
</pre>
<p>The conversion itself performed in two steps: at the first one we will convert <i>CIE L*a*b* 1976</i> to <i>CIE XYZ</i> using the <b>TIFFCIELabToXYZ()</b> routine, and at the second step we will convert <i>CIE XYZ</i> to <i>RGB</i> using <b>TIFFXYZToRGB()</b>. Look at the code sample below:</p> 
<pre>float   *whitePoint;
float   refWhite[3];
/* Initialize structures */
img-&gt;cielab = (TIFFCIELabToRGB *)
    _TIFFmalloc(sizeof(TIFFCIELabToRGB));
if (!cielab) {
    TIFFError(&quot;CIE L*a*b*-&gt;RGB&quot;,
        &quot;No space for CIE L*a*b*-&gt;RGB conversion state.&quot;);
    exit(0);
}
TIFFGetFieldDefaulted(tif, TIFFTAG_WHITEPOINT, &amp;whitePoint);
refWhite[1] = 100.0F;
refWhite[0] = whitePoint[0] / whitePoint[1] * refWhite[1];
refWhite[2] = (1.0F - whitePoint[0] - whitePoint[1])
    / whitePoint[1] * refWhite[1];
if (TIFFCIELabToRGBInit(cielab, &amp;display_sRGB, refWhite) &lt; 0) {
    TIFFError(&quot;CIE L*a*b*-&gt;RGB&quot;,
        &quot;Failed to initialize CIE L*a*b*-&gt;RGB conversion state.&quot;);
    _TIFFfree(cielab);
    exit(0);
}
/* Now we can start to convert */
uint32_t r, g, b;
uint32_t L;
int32_t a, b;
float X, Y, Z;
for each pixel in image {
    TIFFCIELabToXYZ(cielab, L, a, b, &amp;X, &amp;Y, &amp;Z);
    TIFFXYZToRGB(cielab, X, Y, Z, &amp;r, &amp;g, &amp;b);
}
/* Don't forget to free the state structure */
_TIFFfree(cielab);
</pre>
<h2>SEE ALSO</h2>
<p>TIFFRGBAImage (3tiff), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
