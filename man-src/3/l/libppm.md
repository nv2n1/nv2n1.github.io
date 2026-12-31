---

title: "libppm(3)"
name: "libppm"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libppm/"
description: "libppm – functions for PPM programs"
---

<p>libppm – functions for PPM programs</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netpbm/ppm.h&gt;
void ppm_init(int * argcP,
char * argv[]);</code></pre><p>pixel ** ppm_allocarray(</p><pre><code>int cols,int rows);
pixel * ppm_allocrow(int cols);
void ppm_freearray(pixel ** pixels,
int rows);
void ppm_freerow(pixel * pixelrow);</code></pre><p>void ppm_readppminit(FILE * fp, int * colsP, int * rowsP,</p><pre><code>pixval * maxvalP,int * formatP );
void ppm_readppmrow(FILE *fp,
pixel * pixelrow,
int cols,
pixval maxval,
int format);
pixel ** ppm_readppm(FILE * fp,
int * colsP,
int * rowsP,
pixval * maxvalP);
void ppm_writeppminit(FILE * fp,
int cols,
int rows,
pixval maxval,
int forceplain);
void ppm_writeppmrow(FILE * fp,
pixel * pixelrow,
int cols,
pixval maxval,
int forceplain);
void ppm_writeppm(FILE * fp,
pixel ** pixels,
int cols,
int rows,
pixval maxval,
int forceplain);
void ppm_writeppm(FILE * fp,
pixel ** pixels,
int cols,
int rows,
pixval maxval,
int forceplain);
void ppm_nextimage(FILE * file,
int * const eofP);
void ppm_check(FILE * file,
const enum pm_check_type check_type,
const int format,
const int cols,
const int rows,
const int maxval, enum pm_check_code * const retval);
typedef ... pixel;
typedef ... pixval;
#define PPM_MAXMAXVAL ...
#define PPM_OVERALLMAXVAL ...
#define PPM_FORMAT ...
#define RPPM_FORMAT ...
#define PPM_TYPE PPM_FORMAT
#define PPM_FORMAT_TYPE(format) ...
pixval PPM_GETR(pixel p)
pixval PPM_GETG(pixel p)
pixval PPM_GETB(pixel p)
void PPM_ASSIGN(pixel p,
pixval red,
pixval grn,
pixval blu)
int PPM_EQUAL(pixel p,
pixel q)
int PPM_ISGRAY(pixel p)
void
PPM_DEPTH(pixel newp,
pixel p,
pixval oldmaxval,
pixval newmaxval)
pixel ppm_parsecolor(char * colorname,
pixval maxval)
pixel ppm_parsecolor2( char * colorname, pixval maxval, int closeOk )
char * ppm_colorname(pixel * colorP,
pixval maxval,
int hexok)
void ppm_readcolornamefile(
const char *fileName,
int mustOpen,
colorhash_table * chtP,
const char *** colornamesP
)</code></pre><h2>DESCRIPTION</h2>
<p>These library functions are part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
 <h3>TYPES AND CONSTANTS</h3>
<p>Each <b>pixel</b> contains three <b>pixval</b>s, each of which should contain only the values between <b>0</b> and <b>PPM_MAXMAXVAL</b>.</p>

 <h3>MANIPULATING PIXELS</h3>
<p>The macros <b>PPM_GETR</b>, <b>PPM_GETG</b>, and <b>PPM_GETB</b> retrieve the red, green, or blue sample, respectively, from the given pixel.</p>
<p>The <b>PPM_ASSIGN</b> macro assigns the given values to the red, green, and blue samples of the given pixel.</p>
<p>The <b>PPM_EQUAL</b> macro tests two pixels for equality.</p>
<p>The <b>PPM_ISGRAY</b> macro tests a pixel for being gray. It returns true if and only if the color of pixel <i>p</i> is black, white, or gray.</p>
<p>The <b>PPM_DEPTH</b> macro scales the colors of pixel <i>p</i> according the old and new maxvals and assigns the new values to <i>newp</i>. It is intended to make writing ppmtowhatever easier.</p>
<p>The <b>PPM_LUMIN</b>, <b>PPM_CHROM_R</b>, and <b>PPM_CHROM_B</b> macros determine the luminance, red chrominance, and blue chrominance, respectively, of the pixel <i>p</i>. The scale of all these values is the same as the scale of the input samples (i.e. 0 to maxval for luminance, -maxval/2 to maxval/2 for chrominance).</p>
<p>Note that the macros do it by floating point multiplication. If you are computing these values over an entire image, it may be significantly faster to do it with multiplication tables instead. Compute all the possible products once up front, then for each pixel, just look up the products in the tables.</p>
 <h3>INITIALIZATION</h3>
<p><b>ppm_init()</b> is obsolete (at least since Netpbm 9.25 (March 2002)). Use <b>pm_proginit()</b> instead.</p>
<p><b>ppm_init()</b> is identical to <b>pm_proginit</b>.</p>

 <h3>MEMORY MANAGEMENT</h3>
<p><b>ppm_allocarray()</b> allocates an array of pixels.</p>
<p><b>ppm_allocrow()</b> allocates a row of the given number of pixels.</p>
<p><b>ppm_freearray()</b> frees the array allocated with <b>ppm_allocarray()</b> containing the given number of rows.</p>
<p><b>ppm_freerow()</b> frees a row of pixelss allocated with <b>ppm_allocrow()</b>.</p>
 <h3>READING FILES</h3>
<p>If a function in this section is called on a PBM or PGM format file, it translates the PBM or PGM file into a PPM file on the fly and functions as if it were called on the equivalent PPM file. The <i>format</i> value returned by <b>ppm_readppminit()</b> is, however, not translated. It represents the actual format of the PBM or PGM file.</p>
<p><b>ppm_readppminit()</b> reads the header of a PPM file, returning all the information from the header and leaving the file positioned just after the header.</p>
<p><b>ppm_readppmrow()</b> reads a row of pixels into the <i>pixelrow</i> array. <i>format</i>, <i>cols</i>, and <i>maxval</i> are the values returned by <b>ppm_readppminit()</b>.</p>
<p><b>ppm_readppm()</b> reads an entire PPM image into memory, returning the allocated array as its return value and returning the information from the header as <i>rows</i>, <i>cols</i>, and <i>maxval</i>. This function combines <b>ppm_readppminit()</b>, <b>ppm_allocarray()</b>, and <b>ppm_readppmrow()</b>.</p>

 <h3>WRITING FILES</h3>
<p><b>ppm_writeppminit()</b> writes the header for a PPM file and leaves it positioned just after the header.</p>
<p><i>forceplain</i> is a logical value that tells <b>ppm_writeppminit() </b> to write a header for a plain PPM format file, as opposed to a raw PPM format file.</p>
<p><b>ppm_writeppmrow()</b> writes the row <i>pixelrow</i> to a PPM file. For meaningful results, <i>cols</i>, <i>maxval</i>, and <i>forceplain</i> must be the same as was used with <b>ppm_writeppminit()</b>.</p>
<p><b>ppm_writeppm()</b> write the header and all data for a PPM image. This function combines <b>ppm_writeppminit()</b> and <b>ppm_writeppmrow()</b>.</p>
 <h3>MISCELLANEOUS</h3>
<p><b>ppm_nextimage()</b> positions a PPM input file to the next image in it (so that a subsequent <b>ppm_readppminit()</b> reads its header).</p>
<p><b>ppm_nextimage()</b> is analogous to <b>pbm_nextimage()</b>, but works on PPM, PGM, and PBM files.</p>
<p><b>ppm_check() </b> checks for the common file integrity error where the file is the wrong size to contain all the image data.</p>
<p><b>ppm_check() </b> is analogous to <b>pbm_check()</b>, but works on PPM, PGM, and PBM files.</p>

 <h3>COLOR</h3>
<p><b>Luminance, Chrominance (YcbCr)</b></p>

<pre>    float PPM_LUMIN(pixel p);
    float PPM_CHROM_B(pixel p);
    float PPM_CHROM_R(pixel p);

</pre>
<p><b>PPM_LUMIN</b> takes a <b>pixel</b> as an argument and returns the luminance of that pixel, with the same maxval as the pixel (e.g. if the pixel's maxval is 255, a <b>PPM_LUMIN</b> value of 255 means fully luminant).</p>
<p><b>PPM_CHROM_B</b> and <b>PPM_CHROM_R</b> are similar, for the red and blue chrominance values.</p>

<pre>    pixel
    ppm_color_from_ycbcr(unsigned int y, 
                         int          cb, 
                         int          cr);

</pre>
<p><b>ppm_color_from_ycbcr()</b> converts in the other direction. Given luminance and chrominance, it returns a pixel value.</p>
<p><b>Hue, Saturation, Value (HSV)</b></p>

<pre>    struct hsv {
        double h;  /* hue (degrees)  0..360 */
        double s;  /* saturation (0-1) */
        double v;  /* value (0-1) */
    };

</pre>

<pre>    pixel
    ppm_color_from_hsv(struct hsv const hsv,
                       pixval     const maxval);

</pre>

<pre>    struct hsv
    ppm_hsv_from_color(pixel  const color,
                       pixval const maxval);

</pre>
<p>These convert a color between from <b>pixel</b> (RGB) form and HSV.</p>

<pre>    pixval
    ppm_saturation(pixel  const p,
                   pixval const maxval);

</pre>
<p>This gives you the saturation of a color, as a pixval. (e.g. if the saturation of <i>p</i> is 50% and <i>maxval</i> is 100, <b>ppm_saturation()</b> returns 50).</p>

<p><b>Berlin-Kay Color</b></p>
<p>Brent Berlin and Paul Kay in 1969 did a study which identified a set of 11 basic colors people universally recognize. They are:</p>

<ul> <li>black</li> <li>gray</li> <li>white</li> <li>red</li> <li>orange</li> <li>yellow</li> <li>green</li> <li>blue</li> <li>violet</li> <li>purple</li> <li>brown  </li>
</ul>
<p>The <b>bk_color</b> type represents a color from this set:</p>

<pre>    typedef enum {
        BKCOLOR_BLACK = 0,
        BKCOLOR_GRAY,
        BKCOLOR_WHITE,
        BKCOLOR_RED,
        BKCOLOR_ORANGE,
        BKCOLOR_YELLOW,
        BKCOLOR_GREEN,
        BKCOLOR_BLUE,
        BKCOLOR_VIOLET,
        BKCOLOR_PURPLE,
        BKCOLOR_BROWN
    } bk_color;

</pre>
<p>You can use this as an index of an array, in which case you might also want macro <b>BKCOLOR_COUNT</b>, which is the number of colors in the set (11).</p>
<p>To translate between the <b>bk_color</b> type and the English names of the colors, use <b>ppm_bk_color_from_name()</b> and <b>ppm_name_from_bk_color()</b>:</p>

<pre>    bk_color
    ppm_bk_color_from_name(const char * name);
    
    const char *
    ppm_name_from_bk_color(bk_color bkColor);

</pre>
<p><b>ppm_bk_color_from_color()</b> tells you to which Berlin-Kay color a certain color is closest, by way of a fuzzy color matching algorithm:</p>

<pre>    bk_color
    ppm_bk_color_from_color(pixel  color,
                            pixval maxval);

</pre>
<p><i>maxval</i> is the maxval on which <i>color</i> is based.</p>
<p><b>ppm_color_from_bk_color()</b> converts the opposite way: given a Berlin-Kay color, it gives the color, in <b>pixel</b> form, that best represents it.</p>

<pre>    pixel
    ppm_color_from_bk_color(bk_color bkColor,
                            pixval   maxval);

</pre>
<p><i>maxval</i> is the maxval on which the returned color is based.</p>
<p>All of the facilities in this section were new in Netpbm 10.34 (June 2006).</p>
 <h3>COLOR NAMES</h3>
<p><b>System Color Dictionary</b></p>
<p>Netpbm uses the system's X11 color dictionary (usually in <b>/usr/lib/X11/rgb.txt</b>). This is the same file the X Window System typically uses to associate colors with their names.</p>
<p>The color dictionary that Netpbm uses is in the file whose name is the value of the <b>RGBDEF</b> environment variable. If <b>RGBDEF</b> is not set, Netpbm defaults to the first existing file from this list:</p>

<ul> <li><b>/usr/local/netpbm/rgb.txt</b></li> <li><b>/usr/share/netpbm/rgb.txt</b></li> <li><b>/etc/X11/rgb.txt</b></li> <li><b>/usr/lib/X11/rgb.txt</b></li> <li><b>/usr/openwinlib/rgb.txt</b></li> <li><b>/usr/X11R6/lib/X11/rgb.txt</b>  <p>This is the default list; it can vary based on options used when Netbpm is built.</p> </li>
</ul>
<p>You can see the color names from a typical X11 color dictionary, which is probably very close to what is on your system, along with the colors, on the <a href="http://people.csail.mit.edu/~jaffer/Color/x11.pdf">Aubrey Jaffer's website</a> . Jaffer also index a bunch of <a href="http://people.csail.mit.edu/~jaffer/Color/Dictionaries">other versions</a> you could use.</p>
<p>Netpbm accepts color dictionaries that have multiple colors for a given name and multiple names for a given color. Entries in a color dictionary are ordered, and when Netpbm looks up a color name, it ignores all but the first entry for that name, and when it looks up a color, it ignores all but the first entry for that color.</p>
<p>Before Netpbm 11.07 (June 2024), <b>ppm_readcolornamefile()</b> fails if your color dictionary has more than 1000 entries in it. So does <b>ppm_readcolordict</b> if you request the color name array. This means programs <b>ppmhist</b> with a <b>-colorname</b> option and <b>ppmtoxpm</b> without a <b>-hexonly</b> option fail.</p>

<p>Netpbm is packaged with a color dictionary. A standard Netpbm installation installs this file as &quot;misc/rgb.txt&quot; in the Netpbm directory. This color dictionary has colors from everywhere the Netpbm maintainer could find them, and is a superset of XFree 86's color dictionary.</p>
<p><b>ppm_parsecolor</b></p>
<p><b>ppm_parsecolor()</b> interprets a color specification and returns a pixel of the color that it indicates. It is the same as pnm_parsecolor , except that it returns a <b>pixel</b> instead of a <b>tuple</b>.</p>
<p><b>ppm_parsecolor2</b></p>
<p><b>ppm_parsecolor2()</b> interprets a color specification and returns a pixel of the color that it indicates and warns about rounding. It is the same as pnm_parsecolor2 , except that it returns a <b>pixel</b> instead of a <b>tuple</b>.</p>
<p><b>ppm_colorname</b></p>
<p><b>ppm_colorname()</b> returns a string that describes the color of the given pixel. If a system color dictionary is available and the color appears in it, <b>ppm_colorname()</b> returns the name of the color from the file. If the color does not appear in a system color dictionary and <i>hexok</i> is true, <b>ppm_colorname()</b> returns a hexadecimal color specification triple (#rrggbb). If a system color dictionary is available but the color does not appear in it and <i>hexok</i> is false, <b>ppm_colorname()</b> returns the name of the closest matching color in the color file. Finally, if there is no system color dictionary available and <i>hexok</i> is false, <b>ppm_colorname()</b> fails and throws an error .</p>
<p>The string returned is in static libppm library storage which is overwritten by every call to <b>ppm_colorname()</b>.</p>

<p><b>ppm_readcolornamefile</b></p>
<p><b>ppm_readcolornamefile()</b> reads the entire contents of the color dictionary in the file named <i>fileName</i> into data structures you can use to access it easily.</p>
<p>The function returns all the color names as an array of null-terminated strings. It mallocs the space for this array and returns its address at <i>colornamesP</i>. <b>(*colornamesP)[</b><i>i</i><b>]</b> is the address of the first character in the null-terminated string that is the name of the <i>i</i>th color in the dictionary.</p>
<p>The function also returns a <b>colorhash_table</b> (see COLOR INDEXING ) that matches all these color names up to the colors they represent. It mallocs the space for the <b>colorhash_table</b> and returns its address at <i>chtP</i>. The number that the <b>colorhash_table</b> associates with each color is the index into the color name array described above of the name of that color.</p>
<p>You may specify a null pointer for <i>fileName</i> to indicate the default color dictionary.</p>
<p><i>mustOpen</i> is a boolean. If it is nonzero, the function fails and aborts the program if it is unable to open the specified color dictionary file. If it is zero, though, it simply treats an unopenable color dictionary as an empty one. The colorhash and color name array it returns contain no colors or names.</p>
<p><b>ppm_readcolornamefile()</b> was new in Netpbm 10.15 (April 2003).</p>

 <h3>COLOR INDEXING</h3>
<p>Sometimes in processing images, you want to associate a value with a particular color. Most often, that's because you're generating a color mapped graphics format. In a color mapped graphics format, the raster contains small numbers, and the file contains a color map that tells what color each of those small numbers refers to. If your image has only 256 colors, but each color takes 24 bits to describe, this can make your output file much smaller than a straightforward RGB raster would.</p>
<p>So, continuing the above example, say you have a <b>pixel</b> value for chartreuse and in your output file and you are going to represent chartreuse by the number 12. You need a data structure that allows your program quickly to find out that the number for a chartreuse <b>pixel</b> is 12. Netpbm's color indexing data types and functions give you that.</p>
<p><b>colorhash_table</b> is a C data type that associates an integer with each of an arbitrary number of colors. It is a hash table, so it uses far less space than an array indexed by the color's RGB values would.</p>
<p>The problem with a <b>colorhash_table</b> is that you can only look things up in it. You can't find out what colors are in it. So Netpbm has another data type for representing the same information, the poorly but historically named <b>colorhist_vector</b>. A <b>colorhist_vector</b> is just an array. Each entry represents a color and contains the color's value (as a <b>pixel</b>) and the integer value associated with it. The entries are filled in starting with subscript 0 and going consecutively up for the number of colors in the histogram.</p>
<p>(The reason the name is poor is because a color histogram is only one of many things that could be represented by it).</p>
<p><b>colorhash_table ppm_alloccolorhash()</b></p>
<p>This creates a <b>colorhash_table</b> using dynamically allocated storage. There are no colors in it. If there is not enough storage, throws an error .</p>
<p><b>void ppm_freecolorhash()</b></p>
<p>This destroys a <b>ppm_freecolorhash </b> and frees all the storage associated with it.</p>
<p><b>int ppm_addtocolorhash( colorhash_table cht, const pixel * const</b> <b>colorP, const int value)</b></p>
<p>This adds the specified color to the specified <b>colorhash_table</b> <b></b> and associates the specified value with it.</p>
<p>You must ensure that the color you are adding isn't already present in the <b>colorhash_table</b>.</p>
<p>There is no way to update an entry or delete an entry from a <b>colorhash_table</b>.</p>
<p><b>int ppm_lookupcolor( const colorhash_table cht, const pixel *</b> <b>const colorP )</b></p>
<p>This looks up the specified color in the specified <b>colorhash_table</b>. It returns the integer value associated with that color.</p>
<p>If the specified color is not in the hash table, the function returns -1. (So if you assign the value -1 to a color, the return value is ambiguous).</p>
<p><b>colorhist_vector ppm_colorhashtocolorhist( const colorhash_table cht,</b></p>
<p><b>const int ncolors )</b></p>
<p>This converts a <b>colorhash_table</b> to a <b>colorhist_vector</b>. The return value is a new <b>colorhist_vector</b> which you must eventually free with <b>ppm_freecolorhist()</b>.</p>
<p><b>ncolors</b> is the number of colors in <b>cht</b>. If it has more colors than that, <b>ppm_colorhashtocolorhist</b> does not create a <b>colorhist_vector</b> and returns NULL.</p>
<p><b>colorhash_table ppm_colorhisttocolorhash( const colorhist_vector chv,</b> <b>const int ncolors ) </b></p>
<p>This poorly named function does <i>not</i> convert from a <b>colorhist_vector</b> to a <b>colorhash_table</b>.</p>
<p>It does create a <b>colorhash_table</b> based on a <b>colorhist_vector</b> input, but the integer value for a given color in the output is not the same as the integer value for that same color in the input. <b>ppm_colorhisttocolorhash()</b> ignores the integer values in the input. In the output, the integer value for a color is the index in the input <b>colorhist_vector</b> for that color.</p>
<p>You can easily create a color map for an image by running <b>ppm_computecolorhist() </b> over the image, then <b>ppm_colorhisttocolorhash()</b> over the result. Now you can use <b>ppm_lookupcolor()</b> to find a unique color index for any pixel in the input.</p>
<p>If the same color appears twice in the input, <b>ppm_colorhisttocolorhash()</b> throws an error .</p>
<p><b>ncolors</b> is the number of colors in <b>chv</b>.</p>
<p>The return value is a new <b>colorhash_table</b> which you must eventually free with <b>ppm_freecolorhash()</b>.</p>
 <h3>COLOR HISTOGRAMS</h3>
<p>The Netpbm libraries give you functions to examine a Netpbm image and determine what colors are in it and how many pixels of each color are in it. This information is known as a color histogram. Netpbm uses its <b>colorhash_table</b> data type to represent a color histogram.</p>
<p><b>colorhash_table ppm_computecolorhash( pixel ** const pixels,</b> <b>const int cols, const int rows, const int maxcolors, int* const colorsP )</b></p>
<p>This poorly but historically named function generates a <b>colorhash_table</b> whose value for each color is the number of pixels in a specified image that have that color. (I.e. a color histogram). As a bonus, it returns the number of colors in the image.</p>
<p>(It's poorly named because not all <b>colorhash_table</b>s are color histograms, but that's all it generates).</p>
<p><b>pixels</b>, <b>cols</b>, and <b>rows</b> describe the input image.</p>
<p><b>maxcolors</b> is the maximum number of colors you want processed. If there are more colors that that in the input image, <b>ppm_computecolorhash()</b> returns NULL as its return value and stops processing as soon as it discovers this. This makes it run faster and use less memory. One use for <b>maxcolors</b> is when you just want to find out whether or not the image has more than N colors and don't want to wait to generate a huge color table if so. If you don't want any limit on the number of colors, specify <b>maxcolors</b>=<b>0</b>.</p>
<p><b>ppm_computecolorhash()</b> returns the actual number of colors in the image as <b>*colorsP</b>, but only if it is less than or equal to <b>maxcolors</b>.</p>
<p><b>colorhash_table ppm_computecolorhash2( FILE * const ifp,</b> <b>const int cols, const int rows, const pixval maxval, const int format,</b></p>
<p><b>const int maxcolors, int* const colorsP )</b></p>
<p>This is the same as <b>ppm_computecolorhash()</b> except that instead of feeding it an array of pixels in storage, you give it an open file stream and it reads the image from the file. The file must be positioned after the header, at the raster. Upon return, the file is still open, but its position is undefined.</p>
<p><b>maxval</b> and <b>format</b> are the values for the image (i.e. information from the file's header).</p>
<p><b>colorhist_vector ppm_computecolorhist( pixel ** pixels,</b> <b>int cols, int rows, int maxcolors, int * colorsP )</b></p>
<p>This is like <b>ppm_computecolorhash()</b> except that it creates a <b>colorhist_vector</b> instead of a <b>colorhash_table</b>.</p>
<p>If you supply a nonzero <b>maxcolors</b> argument, that is the maximum number of colors you expect to find in the input image. If there are more colors than you say in the image, <b>ppm_computecolorhist()</b> returns a null pointer as its return value and nothing meaningful as <b>*colorsP</b>.</p>
<p>If not, the function returns the new <b>colorhist_vector </b> as its return value and the actual number of colors in the image as <b>*colorsP</b>. The returned array has space allocated for the specified number of colors regardless of how many actually exist. The extra space is at the high end of the array and is available for your use in expanding the <b>colorhist_vector</b>.</p>
<p>If you specify <b>maxcolors</b>=<b>0</b>, there is no limit on the number of colors returned and the return array has space for 5 extra colors at the high end for your use in expanding the <b>colorhist_vector</b>.</p>
<p><b>colorhist_vector ppm_computecolorhist2( FILE * ifp,</b> <b>int cols, int rows, int maxcolors, pixval maxval, int format,</b> <b>int * colorsP )</b></p>
<p>This is the same as <b>ppm_computecolorhist()</b> except that instead of feeding it an array of pixels in storage, you give it an open file stream and it reads the image from the file. The file must be positioned after the header, at the raster. Upon return, the file is still open, but its position is undefined.</p>
 <h2>SEE ALSO</h2>
<p><b>pbm</b>(1), <b>pgm</b>(1), <b>libpbm</b>(1)</p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 1989, 1991 by Tony Hansen and Jef Poskanzer.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/libppm.html</b></dd>
</dl>
