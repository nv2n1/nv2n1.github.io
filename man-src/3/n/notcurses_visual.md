---
title: "notcurses_visual(3)"
name: "notcurses_visual"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_visual/"
description: "notcurses_visual – notcurses multimedia"
---

<p>notcurses_visual – notcurses multimedia</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;</code></pre><dl> 
 
<dd> <pre>typedef enum {
  NCSCALE_NONE,
  NCSCALE_SCALE,
  NCSCALE_STRETCH,
  NCSCALE_NONE_HIRES,
  NCSCALE_SCALE_HIRES,
} ncscale_e;
typedef enum {
  NCBLIT_DEFAULT, // let the ncvisual pick
  NCBLIT_1x1,     // spaces only
  NCBLIT_2x1,     // halves + 1x1
  NCBLIT_2x2,     // quadrants + 2x1
  NCBLIT_3x2,     // sextants + 1x1
  NCBLIT_4x2,     // octants + quadrants + 2x1 + 1x1
  NCBLIT_BRAILLE, // 4 rows, 2 cols (braille)
  NCBLIT_PIXEL,   // pixel graphics
  NCBLIT_4x1,     // four vertical levels, (plots)
  NCBLIT_8x1,     // eight vertical levels, (plots)
} ncblitter_e;
#define NCVISUAL_OPTION_NODEGRADE     0x0001ull
#define NCVISUAL_OPTION_BLEND         0x0002ull
#define NCVISUAL_OPTION_HORALIGNED    0x0004ull
#define NCVISUAL_OPTION_VERALIGNED    0x0008ull
#define NCVISUAL_OPTION_ADDALPHA      0x0010ull
#define NCVISUAL_OPTION_CHILDPLANE    0x0020ull
#define NCVISUAL_OPTION_NOINTERPOLATE 0x0040ull
struct ncvisual_options {
  struct ncplane* n;
  ncscale_e scaling;
  int y, x;
  int begy, begx; // origin of rendered region
  int leny, lenx; // size of rendered region
  ncblitter_e blitter; // glyph set to use
  uint64_t flags; // bitmask over NCVISUAL_OPTION_*
  uint32_t transcolor; // use this color for ADDALPHA
  unsigned pxoffy, pxoffx; // pixel offset from origin
};
typedef int (*streamcb)(struct notcurses*, struct ncvisual*, void*);
typedef struct ncvgeom {
  unsigned pixy, pixx;     // true pixel geometry of ncvisual data
  unsigned cdimy, cdimx;   // terminal cell geometry when this was calculated
  unsigned rpixy, rpixx;   // rendered pixel geometry (per visual_options)
  unsigned rcelly, rcellx; // rendered cell geometry (per visual_options)
  unsigned scaley, scalex; // pixels per filled cell (scale == c for bitmaps)
  unsigned begy, begx;     // upper-left corner of used region
  unsigned leny, lenx;     // geometry of used region
  unsigned maxpixely, maxpixelx; // only defined for NCBLIT_PIXEL
  ncblitter_e blitter;     // blitter that will be used
} ncvgeom;
    </pre> </dd>
</dl><pre><code>struct ncvisual* ncvisual_from_file(const char* file);
struct ncvisual* ncvisual_from_rgba(const void* rgba, int rows, int rowstride, int cols);
struct ncvisual* ncvisual_from_rgb_packed(const void* rgba, int rows, int rowstride, int cols, int alpha);
struct ncvisual* ncvisual_from_rgb_loose(const void* rgba, int rows, int rowstride, int cols, int alpha);
struct ncvisual* ncvisual_from_bgra(const void* bgra, int rows, int rowstride, int cols);
struct ncvisual* ncvisual_from_palidx(const void* data, int rows, int rowstride, int cols, int palsize, int pstride, const uint32_t* palette);
struct ncvisual* ncvisual_from_plane(struct ncplane* n, ncblitter_e blit, unsigned begy, unsigned begx, unsigned leny, unsigned lenx);
int ncvisual_geom(const struct notcurses* nc, const struct ncvisual* n, const struct ncvisual_options* vopts, ncvgeom* geom);
void ncvisual_destroy(struct ncvisual* ncv);
int ncvisual_decode(struct ncvisual* ncv);
int ncvisual_decode_loop(struct ncvisual* ncv);
struct ncplane* ncvisual_blit(struct notcurses* nc, struct ncvisual* ncv, const struct ncvisual_options* vopts);
struct ncplane* ncvisualplane_create(struct notcurses* nc, const struct ncplane_options* opts, struct ncvisual* ncv, struct ncvisual_options* vopts);
int ncvisual_simple_streamer(struct ncplane* n, struct ncvisual* ncv, const struct timespec* disptime, void* curry);
int ncvisual_stream(struct notcurses* nc, struct ncvisual* ncv, float timescale, streamcb streamer, const struct ncvisual_options* vopts, void* curry);
int ncvisual_rotate(struct ncvisual* n, double rads);
int ncvisual_resize(struct ncvisual* n, int rows, int cols);
int ncvisual_resize_noninterpolative(struct ncvisual* n, int rows, int cols);
int ncvisual_polyfill_yx(struct ncvisual* n, int y, int x, uint32_t rgba);
int ncvisual_at_yx(const struct ncvisual* n, unsigned y, unsigned x, uint32_t* pixel);
int ncvisual_set_yx(const struct ncvisual* n, unsigned y, unsigned x, uint32_t pixel);
struct ncplane* ncvisual_subtitle_plane(struct ncplane* parent, const struct ncvisual* ncv);
int notcurses_lex_scalemode(const char* op, ncscale_e* scaling);
const char* notcurses_str_scalemode(ncscale_e scaling);
int notcurses_lex_blitter(const char* op, ncblitter_e* blitter);
const char* notcurses_str_blitter(ncblitter_e blitter);
ncblitter_e ncvisual_media_defblitter(const struct notcurses nc, ncscale_e scaling);
int ncplane_qrcode(struct ncplane* n, unsigned* ymax, unsigned* xmax, const void* data, size_t len)
struct ncvisual* ncvisual_from_sixel(const char* s, unsigned leny, unsigned lenx);</code></pre><h2>DESCRIPTION</h2>
<p>An <b>ncvisual</b> is a virtual pixel framebuffer. They can be created from RGBA/BGRA data in memory (<b>ncvisual_from_rgba</b>/<b>ncvisual_from_bgra</b>), or from the content of a suitable <b>ncplane</b> (<b>ncvisual_from_ncplane</b>). If Notcurses was built against a multimedia engine (FFMpeg or OpenImageIO), image and video files can be loaded into visuals using <b>ncvisual_from_file</b>. <b>ncvisual_from_file</b> discovers the container and codecs, but does not verify that the entire file is well-formed. If Notcurses was built against FFMpeg, <b>ncvisual_from_file</b> can also handle multimedia devices such as webcams. <b>ncvisual_decode</b> ought be invoked to recover subsequent frames, once per frame. <b>ncvisual_decode_loop</b> will return to the first frame, as if <b>ncvisual_decode</b> had never been called.</p>
<p>Once the visual is loaded, it can be transformed using <b>ncvisual_rotate</b>, <b>ncvisual_resize</b>, and <b>ncvisual_resize_noninterpolative</b>. These are persistent operations, unlike any scaling that takes place at render time. If a subtitle is associated with the frame, it can be acquired with <b>ncvisual_subtitle_plane</b>. <b>ncvisual_resize</b> uses the media layer's best scheme to enlarge or shrink the original data, typically involving some interpolation. <b>ncvisual_resize_noninterpolative</b> performs a naive linear sampling, retaining only original colors.</p>
<p><b>ncvisual_from_rgba</b> and <b>ncvisual_from_bgra</b> both require a number of <b></b><b><i>rows</i></b><b></b>, a number of image columns <b>cols</b>, and a virtual row length of <b></b><b><i>rowstride</i></b><b></b> / 4 columns. The input data must provide 32 bits per pixel, and thus must be at least <b></b><b><i>rowstride</i></b><b></b> * <b></b><b><i>rows</i></b><b></b> bytes, of which a <b></b><b><i>cols</i></b><b></b> * <b></b><b><i>rows</i></b><b></b> * 4-byte subset is used. It is not possible to <b><a href="/docs/linux/man/2-mmap/">mmap</a>(2)</b> an image file and use it directly--decompressed, decoded data is necessary. The resulting plane will be ceil(<b>rows</b>/2) rows, and <b>cols</b> columns.</p>
<p><b>ncvisual_from_rgb_packed</b> performs the same using 3-byte RGB source data. <b>ncvisual_from_rgb_loose</b> uses 4-byte RGBx source data. Both will fill in the alpha component of every target pixel with the specified <b>alpha</b>.</p>
<p><b>ncvisual_from_palidx</b> requires a <b></b><b><i>palette</i></b><b></b> of at least <b></b><b><i>palsize</i></b><b></b> <b>ncchannel</b>s. Pixels are <b></b><b><i>pstride</i></b><b></b> bytes each, arranged as <b></b><b><i>cols</i></b><b></b> pixels per row, with each row occupying <b></b><b><i>rowstride</i></b><b></b> bytes, across <b></b><b><i>rows</i></b><b></b> rows.</p>
<p><b>ncvisual_from_plane</b> requires specification of a rectangle via <b></b><b><i>begy</i></b><b></b>, <b></b><b><i>begx</i></b><b></b>, <b></b><b><i>leny</i></b><b></b>, and <b></b><b><i>lenx</i></b><b></b>, and also a blitter. The only valid glyphs within this region are those used by the specified blitter.</p>
<p><b>ncvisual_rotate</b> executes a rotation of <b></b><b><i>rads</i></b><b></b> radians, in the clockwise (positive) or counterclockwise (negative) direction.</p>
<p><b>ncvisual_subtitle_plane</b> returns a <b>struct ncplane</b> suitable for display, if the current frame had such a subtitle. Note that the same subtitle might be returned for multiple frames, or might not. It is atypical for all frames to have subtitles. Subtitles can be text or graphics.</p>
<p><b>ncvisual_blit</b> draws the visual to an <b>ncplane</b>, based on the contents of its <b>struct ncvisual_options</b>. If <b></b><b><i>n</i></b><b></b> is not <b>NULL</b>, it specifies the plane on which to render, and <b></b><b><i>y</i></b><b></b>/<b></b><b><i>x</i></b><b></b> specify a location within that plane. Otherwise, a new plane will be created, and placed at <b></b><b><i>y</i></b><b></b>/<b></b><b><i>x</i></b><b></b> relative to the rendering area. <b></b><b><i>begy</i></b><b></b>/<b></b><b><i>begx</i></b><b></b> specify the upper left corner of a subregion of the <b>ncvisual</b> to render, while <b></b><b><i>leny</i></b><b></b>/<b></b><b><i>lenx</i></b><b></b> specify the geometry of same. <b></b><b><i>flags</i></b><b></b> is a bitfield over:</p>
<dl> 
<dt>•</dt> 
<dd><b>NCVISUAL_OPTION_NODEGRADE</b> If the specified blitter is not available, fail rather than degrading.</dd> 
<dt>•</dt> 
<dd><b>NCVISUAL_OPTION_BLEND</b>: Render with <b>NCALPHA_BLEND</b>. Not available with <b>NCBLIT_PIXEL</b> when using Sixel graphics. When used with <b>NCBLIT_PIXEL</b> when using Kitty graphics, the alpha channel is divided by 2 for each pixel.</dd> 
<dt>•</dt> 
<dd><b>NCVISUAL_OPTION_HORALIGNED</b>: Interpret <b></b><b><i>x</i></b><b></b> as an <b>ncalign_e</b>.</dd> 
<dt>•</dt> 
<dd><b>NCVISUAL_OPTION_VERALIGNED</b>: Interpret <b></b><b><i>y</i></b><b></b> as an <b>ncalign_e</b>.</dd> 
<dt>•</dt> 
<dd><b>NCVISUAL_OPTION_ADDALPHA</b>: Interpret the lower 24 bits of <b></b><b><i>transcolor</i></b><b></b> as a transparent color.</dd> 
<dt>•</dt> 
<dd><b>NCVISUAL_OPTION_CHILDPLANE</b>: Make a new plane, as a child of <b></b><b><i>n</i></b><b></b>.</dd>
</dl>
<p><b>ncvisual_geom</b> allows the caller to determine any or all of the visual's pixel geometry, the blitter to be used, and that blitter's scaling in both dimensions. Any but the final argument may be <b>NULL</b>, though at least one of <b></b><b><i>nc</i></b><b></b> and <b></b><b><i>n</i></b><b></b> must be non-<b>NULL</b>. If <b></b><b><i>nc</i></b><b></b> is <b>NULL</b>, only properties intrinsic to the visual are returned (i.e. its original pixel geometry). If <b></b><b><i>n</i></b><b></b> is <b>NULL</b>, only properties independent of the visual are returned (i.e. cell-pixel geometry and maximum bitmap geometry). If both are supplied, all fields of the <b>ncvgeom</b> structure are filled in.</p>
<p><b>ncplane_qrcode</b> draws an ISO/IEC 18004:2015 QR Code for the <b>len</b> bytes of <b>data</b> using <b>NCBLIT_2x1</b> (this is the only blitter that will work with QR Code scanners, due to its 1:1 aspect ratio).</p> <h2>OPTIONS</h2>
<p><b></b><b><i>begy</i></b><b></b> and <b></b><b><i>begx</i></b><b></b> specify the upper left corner of the image to start drawing. <b></b><b><i>leny</i></b><b></b> and <b></b><b><i>lenx</i></b><b></b> specify the area of the subimage drawn. <b></b><b><i>leny</i></b><b></b> and/or <b></b><b><i>lenx</i></b><b></b> may be specified as a negative number to draw through the bottom right corner of the image.</p>
<p>The <b></b><b><i>n</i></b><b></b> field specifies the plane to use. If this is <b>NULL</b>, a new plane will be created, having the precise geometry necessary to blit the specified region of the image. This might be larger (or smaller) than the visual area.</p>
<p><b></b><b><i>y</i></b><b></b> and <b></b><b><i>x</i></b><b></b> have different meanings depending on whether or not <b></b><b><i>n</i></b><b></b> is <b>NULL</b>. If not (drawing onto a preexisting plane), they specify where in the plane to start drawing. If <b>n</b> was <b>NULL</b> (new plane), they specify the origin of the new plane relative to the visible area. If the <b></b><b><i>flags</i></b><b></b> field contains <b>NCVISUAL_OPTION_HORALIGNED</b>, the <b></b><b><i>x</i></b><b></b> parameter is interpreted as an <b>ncalign_e</b> rather than an absolute position. If the <b></b><b><i>flags</i></b><b></b> field contains <b>NCVISUAL_OPTION_VERALIGNED</b>, the <b></b><b><i>y</i></b><b></b> parameter is interpreted as an <b>ncalign_e</b> rather than an absolute position. If the <b></b><b><i>flags</i></b><b></b> field contains <b>NCVISUAL_OPTION_CHILDPLANE</b>, <b></b><b><i>n</i></b><b></b> must be non-<b>NULL</b>, and the <b></b><b><i>x</i></b><b></b> and <b></b><b><i>y</i></b><b></b> parameters are interpreted relative to that plane.</p> <h2>BLITTERS</h2>
<p>The different <b>ncblitter_e</b> values select from among available glyph sets:</p>
<dl> 
<dt>•</dt> 
<dd><b>NCBLIT_DEFAULT</b>: Let the <b>ncvisual</b> choose its own blitter.</dd> 
<dt>•</dt> 
<dd><b>NCBLIT_1x1</b>: Spaces only. Works in ASCII, unlike most other blitters.</dd> 
<dt>•</dt> 
<dd><b>NCBLIT_2x1</b>: Adds the half blocks (▄▀) to <b>NCBLIT_1x1</b>.</dd> 
<dt>•</dt> 
<dd><b>NCBLIT_2x2</b>: Adds left and right half blocks (▌▐) and quadrants (▖▗▟▙) to <b>NCBLIT_2x1</b>.</dd> 
<dt>•</dt> 
<dd><b>NCBLIT_3x2</b>: Adds sextants to <b>NCBLIT_1x1</b>.</dd> 
<dt>•</dt> 
<dd><b>NCBLIT_4x2</b>: Adds octants to <b>NCBLIT_2x2</b>.</dd> 
<dt>•</dt> 
<dd><b>NCBLIT_BRAILLE</b>: 4 rows and 2 columns of braille (⡀⡄⡆⡇⢀⣀⣄⣆⣇⢠⣠⣤⣦⣧⢰⣰⣴⣶⣷⢸⣸⣼⣾⣿).</dd> 
<dt>•</dt> 
<dd><b>NCBLIT_PIXEL</b>: Adds pixel graphics (these also work in ASCII).</dd>
</dl>
<p>Two more blitters exist for plots, but are unsuitable for generic media:</p>
<dl> 
<dt>•</dt> 
<dd><b>NCBLIT_4x1</b>: Adds ¼ and ¾ blocks (▂▆) to <b>NCBLIT_2x1</b>.</dd> 
<dt>•</dt> 
<dd><b>NCBLIT_8x1</b>: Adds ⅛, ⅜, ⅝, and ⅞ blocks (▇▅▃▁) to <b>NCBLIT_4x1</b>.</dd>
</dl>
<p><b>NCBLIT_4x1</b> and <b>NCBLIT_8x1</b> are intended for use with plots, and are not really applicable for general visuals. <b>NCBLIT_BRAILLE</b> doesn't tend to work out very well for images, but (depending on the font) can be very good for plots.</p>
<p>A string can be transformed to a blitter with <b>notcurses_lex_blitter</b>, recognizing <b>ascii</b>, <b>half</b>, <b>quad</b>, <b>sex</b>, <b>oct</b>, <b>fourstep</b>, <b>braille</b>, <b>eightstep</b>, and <b>pixel</b>. Conversion in the opposite direction is performed with <b>notcurses_str_blitter</b>.</p>
<p>In the absence of scaling, for a given set of pixels, more rows and columns in the blitter will result in a smaller output image. An image rendered with <b>NCBLIT_1x1</b> will be twice as tall as the same image rendered with <b>NCBLIT_2x1</b>, which will be twice as wide as the same image rendered with <b>NCBLIT_2x2</b>, and double the height and width of the same image rendered with <b>NCBLIT_4x2</b>. The same image rendered with <b>NCBLIT_3x2</b> will be one-third as tall and one-half as wide as the original <b>NCBLIT_1x1</b> render (again, this depends on <b>NCSCALE_NONE</b>). If the output size is held constant (using for instance <b>NCSCALE_SCALE_HIRES</b> and a large image), more rows and columns will result in more effective resolution.</p>
<p>A string can be transformed to a scaling mode with <b>notcurses_lex_scalemode</b>, recognizing <b>stretch</b>, <b>scalehi</b>, <b>hires</b>, <b>scale</b>, and <b>none</b>. Conversion in the opposite direction is performed with <b>notcurses_str_scalemode</b>.</p>
<p>Assuming a cell is twice as tall as it is wide, <b>NCBLIT_1x1</b> (and indeed any NxN blitter) will stretch an image by a factor of 2 in the vertical dimension. <b>NCBLIT_2x1</b> will not distort the image whatsoever, as it maps a vector two pixels high and one pixel wide to a single cell. <b>NCBLIT_3x2</b> will stretch an image by a factor of 1.5. <b>NCBLIT_4x2</b> will preserve the aspect ratio similarly to <b>NCBLIT_2x1</b>, but can lose color fidelity (there can be more than two colors in a block of eight pixels).</p>
<p>The cell's dimension in pixels is ideally evenly divisible by the blitter geometry. If <b>NCBLIT_3x2</b> is used together with a cell 8 pixels wide and 14 pixels tall, two of the vertical segments will be 5 pixels tall, while one will be 4 pixels tall. Such unequal distributions are more likely with larger blitter geometries. Likewise, there are only ever two colors available to us in a given cell. <b>NCBLIT_1x1</b> and <b>NCBLIT_2x2</b> can be perfectly represented with two colors per cell. Blitters of higher geometry are increasingly likely to require some degree of interpolation. Transparency is always honored with complete fidelity.</p>
<p>Finally, rendering operates slightly differently when two planes have both been blitted, and one lies atop the other. See <b>notcurses_render(3)</b> for more information.</p> <h2>PIXEL BLITTING</h2>
<p>Some terminals support pixel-based output via one of a number of protocols. <b>NCBLIT_PIXEL</b> has some stringent requirements on the type of planes it can be used with; it is usually best to let <b>ncvisual_blit</b> create the backing plane by providing a <b>NULL</b> value for <b>n</b>. If you must bring your own plane, it must be perfectly sized for the bitmap (i.e. large enough, and not more than a full cell larger in either dimension--the bitmap, always placed at the origin, must at least partially cover every cell of the plane). Using <b>NCSCALE_STRETCH</b> means that the second condition will always be met. Once a sprixel is blitted to a plane, cell methods (including cell blitting) may not be used with it. Resizing the plane eliminates the sprixel, as does destroying the plane. A sprixelated plane may be moved in all three dimensions, duplicated, and reparented. The base cell of a sprixelated plane is meaningless; if the sprixel is not an even multiple of the cell geometry, any excess cell material is ignored during rendering.</p>
<p>Only one bitmap can be blitted onto a plane at a time (but multiple planes with bitmaps may be visible); blitting a second to the same plane will delete the original.</p>
<p><b>pxoffy</b> and <b>pxoffx</b> can specify an offset from the origin of the upper left cell. This can be used for absolute positioning of a bitmap, or for smooth movement of same. It is an error if <b>pxoffy</b> exceeds the cell height in pixels, or <b>pxoffx</b> exceeds the cell width in pixels. If <b>NCBLIT_PIXEL</b> is not used, these fields are ignored.</p> <h2>RETURN VALUES</h2>
<p><b>ncvisual_from_file</b> returns an <b>ncvisual</b> object on success, or <b>NULL</b> on failure. Success indicates that the specified <b>file</b> was opened, and enough data was read to make a firm codec identification. It does not imply that the entire file is properly-formed.</p>
<p><b>ncvisual_decode</b> returns 0 on success, or 1 on end of file, or -1 on failure. It is only necessary for multimedia-based visuals. It advances one frame for each call. <b>ncvisual_decode_loop</b> has the same return values: when called following decoding of the last frame, it will return 1, but a subsequent <b>ncvisual_blit</b> will return the first frame.</p>
<p><b>ncvisual_from_plane</b> returns <b>NULL</b> if the <b>ncvisual</b> cannot be created and bound. This is usually due to illegal content in the source <b>ncplane</b>.</p>
<p><b>ncvisual_blit</b> returns <b>NULL</b> on error, and otherwise the plane to which the visual was rendered. If <b>opts-&gt;n</b> is provided, this will be <b>opts-&gt;n</b>. Otherwise, a plane will be created, perfectly sized for the visual and the specified blitter.</p>
<p><b>ncvisual_geom</b> returns non-zero if the specified configuration is invalid, or if both <b></b><b><i>nc</i></b><b></b> and <b></b><b><i>n</i></b><b></b> are <b>NULL</b>.</p>
<p><b>ncvisual_media_defblitter</b> returns the blitter selected by <b>NCBLIT_DEFAULT</b> in the specified configuration. If UTF8 is not enabled, this will always be <b>NCBLIT_1x1</b>. If <b></b><b><i>scale</i></b><b></b> is <b>NCSCALE_NONE</b> or <b>NCSCALE_SCALE</b>, the aspect-preserving <b>NCBLIT_2x1</b> will be returned. For <b>NCSCALE_STRETCH</b>, <b>NCBLIT_4x2</b> is chosen if octants are available (see <b>notcurses_canoctant</b>), otherwise <b>NCBLIT_3x2</b> if sextants are available (see <b>notcurses_cansextant</b>), and otherwise <b>NCBLIT_2x2</b>.</p> <h2>NOTES</h2>
<p>Multimedia decoding requires that Notcurses be built with either FFmpeg or OpenImageIO support. What formats can be decoded is totally dependent on the linked library. OpenImageIO does not support subtitles. Functions requiring a multimedia backend include <b>ncvisual_from_file</b> and <b>ncvisual_subtitle_plane</b>.</p>
<p>Sixel documentation can be found at <a href="https://nick-black.com/dankwiki/index.php?title=Sixel">Dankwiki</a>. Kitty's graphics protocol is specified in <a href="https://sw.kovidgoyal.net/kitty/graphics-protocol.html">its documentation</a>.</p>
<p>Bad font support can ruin <b>NCBLIT_2x2</b>, <b>NCBLIT_3x2</b>, <b>NCBLIT_4x1</b>, <b>NCBLIT_4x2</b>, <b>NCBLIT_BRAILLE</b>, and <b>NCBLIT_8x1</b>. Braille glyphs ought ideally draw only the raised dots, rather than drawing all eight dots with two different styles. It's often best for the emulator to draw these glyphs itself.</p>
<p>Several emulators claim to implement Sixel, but do so in a more or less broken fashion. I consider <b>XTerm</b> and <b>foot</b> to be reference Sixel implementations on X.org and Wayland, respectively.</p>
<p>Sixels are fundamentally expressed in terms of six-line bands. If the rendered bitmap is not a multiple of six rows, the necessary rows will be faked via transparent rows. All sprixels have a height in rows, and if this height is not a multiple of the cell height in rows, the last rows will only partially obstruct a row of cells. This can lead to undesirable redraws and flicker if the cells underneath the sprixel change. A sprixel which is both a multiple of the cell height and a multiple of six is the most predictable possible sprixel.</p>
<p>When using non-interpolative blitting together with scaling, unless your goal includes minimizing the total area required, lower-resolution blitters will generally look just as good as higher resolution blitters, and be faster.</p>
<p>The results of <b>ncvisual_geom</b> are invalidated by a terminal resize.</p> <h2>BUGS</h2>
<p>Functions which describe rendered state such as <b>ncplane_at_yx</b> and <b>notcurses_at_yx</b> will return an <b>nccell</b> with a sprixel ID, but this sprixel cannot be accessed.</p>
<p><b>ncvisual_rotate</b> currently supports only <b>M_PI</b>/2 and -<b>M_PI</b>/2 radians for <b>rads</b>, but this will change soon.</p>
<p><b>ncvisual_blit</b> should be able to create new planes in piles other than the standard pile. This ought become a reality soon.</p>
<p><b>ncvisual_stream</b> currently requires a multimedia engine, which is silly. This will change in the near future.</p>
<p>Sprixels interact poorly with multiple planes, and such usage is discouraged. This situation might improve in the future.</p>
<p>Multiple threads may not currently call <b>ncvisual_blit</b> concurrently using the same <b>ncvisual</b>, even if targeting distinct <b>ncplane</b>s. This will likely change in the future.</p>
<p><b>pxoffy</b> and <b>pxoffx</b> are not yet implemented.</p> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>notcurses_capabilities(3)</b>, <b>notcurses_plane(3)</b>, <b>notcurses_render(3)</b>, <b><a href="/docs/linux/man/7-utf-8/">utf-8</a>(7)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
