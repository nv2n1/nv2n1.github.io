---
title: "xdot(3)"
name: "xdot"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdot/"
description: "libxdot – parsing and deparsing of xdot operations"
---

<p><b>libxdot</b> - parsing and deparsing of xdot operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;graphviz/xdot.h&gt;
typedef enum {
    xd_none,
    xd_linear,
    xd_radial
} xdot_grad_type;
typedef struct {
    float frac;
    char* color;
} xdot_color_stop;
typedef struct {
    double x0, y0;
    double x1, y1;
    int n_stops;
    xdot_color_stop* stops;
} xdot_linear_grad;
typedef struct {
    double x0, y0, r0;
    double x1, y1, r1;
    int n_stops;
    xdot_color_stop* stops;
} xdot_radial_grad;
typedef struct {
    xdot_grad_type type;
    union {
	char* clr;
	xdot_linear_grad ling;
	xdot_radial_grad ring;
    } u;
} xdot_color;
typedef enum {
    xd_left, xd_center, xd_right
} xdot_align;
typedef struct {
    double x, y, z;
} xdot_point;
typedef struct {
    double x, y, w, h;
} xdot_rect;
typedef struct {
    int cnt;
    xdot_point* pts;
} xdot_polyline;
typedef struct {
  double x, y;
  xdot_align align;
  double width;
  char* text;
} xdot_text;
typedef struct {
    xdot_rect pos;
    char* name;
} xdot_image;
typedef struct {
    double size;
    char* name;
} xdot_font;
typedef enum {
    xd_filled_ellipse, xd_unfilled_ellipse,
    xd_filled_polygon, xd_unfilled_polygon,
    xd_filled_bezier,  xd_unfilled_bezier,
    xd_polyline,       xd_text,
    xd_fill_color,     xd_pen_color, xd_font, xd_style, xd_image,
    xd_grad_fill_color,     xd_grad_pen_color,
    xd_fontchar
} xdot_kind; 
    
typedef enum {
    xop_ellipse,
    xop_polygon,
    xop_bezier,
    xop_polyline,       xop_text,
    xop_fill_color,     xop_pen_color, xop_font, xop_style, xop_image,
    xop_grad_color,
    xop_fontchar
} xop_kind; 
    
typedef struct _xdot_op xdot_op;
typedef void (*drawfunc_t)(xdot_op*, int);
typedef void (*freefunc_t)(xdot_op*);
struct _xdot_op {
    xdot_kind kind;
    union {
      xdot_rect ellipse;       /* xd_filled_ellipse, xd_unfilled_ellipse */
      xdot_polyline polygon;   /* xd_filled_polygon, xd_unfilled_polygon */
      xdot_polyline polyline;  /* xd_polyline */
      xdot_polyline bezier;    /* xd_filled_bezier,  xd_unfilled_bezier */
      xdot_text text;          /* xd_text */
      xdot_image image;        /* xd_image */
      char* color;             /* xd_fill_color, xd_pen_color */
      xdot_color grad_color;   /* xd_grad_fill_color, xd_grad_pen_color */
      xdot_font font;          /* xd_font */
      char* style;             /* xd_style */
      unsigned int fontchar;   /* xd_fontchar */
    } u;
    drawfunc_t drawfunc;
};
#define XDOT_PARSE_ERROR 1
typedef struct {
    int cnt;
    int sz;
    xdot_op* ops;
    freefunc_t freefunc;
    int flags;
} xdot;
typedef struct {
    int cnt;  /* no. of xdot ops */
    int n_ellipse;
    int n_polygon;
    int n_polygon_pts;
    int n_polyline;
    int n_polyline_pts;
    int n_bezier;
    int n_bezier_pts;
    int n_text;
    int n_font;
    int n_style;
    int n_color;
    int n_image;
    int n_gradcolor;
    int n_fontchar;
} xdot_stats;
xdot* parseXDotF (char*, drawfunc_t opfns[], int sz);
xdot* parseXDotFOn (char*, drawfunc_t opfns[], int sz, xdot*);
xdot* parseXDot (char*);
char* sprintXDot (xdot*);
void fprintXDot (FILE*, xdot*);
void jsonXDot (FILE*, xdot*);
void freeXDot (xdot*);
int statXDot (xdot*, xdot_stats*);
xdot_grad_type colorType (char*);
xdot_color* parseXDotColor (char*);
void freeXDotColor (xdot_color*);</code></pre><h2>DESCRIPTION</h2>
<p><i>libxdot</i> provides support for parsing and deparsing graphical operations specified by the <i>xdot</i> language.</p> <h3>Types</h3> <h3>xdot</h3>
<p>This encapsulates a series of <i>cnt</i> xdot operations, stored in the array pointed to by <i>ops</i>. The <i>sz</i> indicates the size of each item stored in <i>ops</i>. If the user sets the <i>freefunc</i> field, this function will be called on each item in <i>ops</i> during <i>freeXDot</i> before the library does its own clean up of the item. This allows the user to free any resources stored in the item by using an expansion of the <i>xdot_op</i> structure.</p> <h3>xdot_op</h3>
<p>A value of this type represents one xdot operation. The operation is specified by the <i>kind</i> field. The corresponding data is stored in the union <i>u</i>, with the subfield associated with a given <i>kind</i> indicated by the comments.</p>
<p>The <i>drawfunc</i> field allows the user to attach a drawing-specific function to the operation, providing an object-based interface. These functions can be automatically attached during parsing by providing a non-NULL second argument to <b>parseXDotF</b>.</p> <h3>xop_kind</h3>
<p>This type provides an enumeration of the allowed xdot operations. See <br/> https://graphviz.org/docs/outputs/canon/#xdot <br/> for the specific semantics associated with each operation.</p> <h3>xdot_rect</h3>
<p>This represents a rectangle. For ellipses, the <i>x</i> and <i>x</i> fields represent the center of the rectangle, and <i>w</i> and <i>h</i> give the half-width and half-height, respectively. For images, (<i>x</i>,<i>y</i>) gives the lower left corner of the rectangle, and <i>w</i> and <i>h</i> give the width and height, respectively.</p> <h3>xdot_polyline</h3>
<p>This type encapsulates a series of <i>cnt</i> points.</p> <h3>xdot_text</h3>
<p>A value of this type corresponds to printing the string <i>text</i> using the baseline point (<i>x</i>,<i>y</i>). The <i>width</i> field gives an approximation of how wide the printed string will be using the current font and font size. The <i>align</i> field indicates how the text should be horizontally aligned with the point (<i>x</i>,<i>y</i>).</p> <h3>xdot_image</h3>
<p>This denotes the insertion of an image. The image source is given by <i>name</i>. The images is to be placed into the rectangle <i>pos</i>.</p> <h3>xdot_font</h3>
<p>The fields give the name and size, in points, of a font.</p> <h3>xdot_align</h3>
<p>This enumeration type corresponds to the xdot alignment values -1, 0 and 1 used with the text operator, or '\l', '\n' and '\r' used in dot text.</p> <h3>Functions</h3> <h3>xdot* parseXDotF (char *str, drawfunc_t* opfns, int sz)</h3>
<p>Parses the string <i>str</i> as a sequence of xdot operations and returns a pointer to the resulting <i>xdot</i> structure. The function parses as many xdot operations as it can. If some unknown or incorrect input was encountered in <i>str</i>, the <i>ops</i> and <i>cnt</i> fields will reflect the operations parsed before the error, and the <i>XDOT_PARSE_ERROR</i> bit will be set in the <i>flags</i> field. The function returns NULL if it cannot parse anything.</p>
<p>If <i>sz</i> is non-zero, it is assumed to be the size of some structure type containing <i>xdot_op</i> as a prefix. In this case, the elements in the array pointed to by <i>ops</i> will each have size <i>sz</i>.</p>
<p>If <i>opfns</i> is non-zero, it is taken to be any array of functions indexed by <i>xop_kind</i>. During parsing, the <i>drawfunc</i> member of <i>xop_op</i> will be set to the corresponding function in <i>opfns</i>.</p> <h3>xdot* parseXDotFOn (char *str, drawfunc_t* opfns, int sz, xdot* x)</h3>
<p>The same as <i>parseXDotF</i>, but append to the given <i>xdot</i> object <i>x</i>.</p> <h3>xdot* parseXDot (char *str)</h3>
<p>This is equivalent to <i>parseXDotF(str, 0, 0)</i> .</p> <h3>void freeXDot (xdot* xp)</h3>
<p>This frees the resources associated with the argument. If <i>xp</i> is NULL, nothing happens.</p> <h3>extern char* sprintXDot (xdot* xp)</h3> <h3>extern void fprintXDot (FILE* fp, xdot* xp)</h3>
<p>These two functions deparse the argument xdot structure, producing a string representation. <i>fprintXDot</i> writes the output onto the open stream <i>fp</i>; <i>sprintXDot</i> returns a heap-allocated string.</p>
<p>The color string with fill and draw operations can encode linear and radial gradients. These values are parsed automatically by <b>parseXDotF</b> or <b>parseXDot</b>, with <i>xdot_op</i> having kind <i>xd_grad_pen_color</i> or <i>xd_grad_fill_color</i> and the value is stored in <i>grad_color</i>.</p>
<p>For an application that handles its own parsing of xdot, the library provides three helper functions.</p> <h3>void jsonXDot(FILE * fp, xdot * x)</h3>
<p>Translate a given <i>xdot</i> object to a JSON representation. This functionality is currently considered experimental and the format of the JSON output may not be stable across Graphviz releases.</p> <h3>xdot_grad_type colorTypeXDot (char *str)</h3>
<p>returns the color type described by the input string.</p> <h3>char* parseXDotColor (char *str, xdot_color* clr)</h3>
<p>attempts to parse the string <i>str</i> as a color value, storing the result in <i>clr</i>. It returns NULL on failure.</p> <h3>void freeXDotColor (xdot_color* cp)</h3>
<p>This frees the resources associated with a value of type <i>xdot_color</i>.</p> <h3>int statXDot (xdot *x, xdot_stats *sp)</h3>
<p>This function is provided for retrieving various statistics about an <i>xdot</i> object. Returns 0 on success and populates the output parameter <i>sp</i> with counts of various entities in the <i>xdot</i> object.</p>
 <h2>BUGS</h2>
<p>Although some small checking is done on the <i>sz</i> argument to <i>parseXDotF</i>, it is assumed it is a valid value from <i>sizeof</i> applied to some structure type containing <i>xdot_op</i> as its first field. There can be no validation of the <i>opfns</i> argument.</p> <h2>AUTHORS</h2>
<p>Emden R. Gansner (erg@research.att.com).</p>
