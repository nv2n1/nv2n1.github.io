---
title: "notcurses_plane(3)"
name: "notcurses_plane"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_plane/"
description: "notcurses_plane – operations on ncplanes"
---

<p>notcurses_plane – operations on ncplanes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;</code></pre><dl> 
 
<dd> <pre>#define NCPLANE_OPTION_HORALIGNED   0x0001ull
#define NCPLANE_OPTION_VERALIGNED   0x0002ull
#define NCPLANE_OPTION_MARGINALIZED 0x0004ull
#define NCPLANE_OPTION_FIXED        0x0008ull
#define NCPLANE_OPTION_AUTOGROW     0x0010ull
#define NCPLANE_OPTION_VSCROLL      0x0020ull
typedef struct ncplane_options {
  int y;            // vertical placement relative to parent plane
  int x;            // horizontal placement relative to parent plane
  int rows;         // number of rows, must be positive
  int cols;         // number of columns, must be positive
  void* userptr;    // user curry, may be NULL
  const char* name; // name (used only for debugging), may be NULL
  int (*resizecb)(struct ncplane*); // called on parent resize
  uint64_t flags;   // closure over NCPLANE_OPTION_*
  unsigned margin_b, margin_r; // bottom and right margins
} ncplane_options;
#define NCSTYLE_MASK      0xffffu
#define NCSTYLE_ITALIC    0x0010u
#define NCSTYLE_UNDERLINE 0x0008u
#define NCSTYLE_UNDERCURL 0x0004u
#define NCSTYLE_BOLD      0x0002u
#define NCSTYLE_STRUCK    0x0001u
#define NCSTYLE_NONE      0
    </pre> </dd>
</dl><pre><code>struct ncplane* ncplane_create(struct ncplane* n, const ncplane_options* nopts);
struct ncplane* ncpile_create(struct notcurses* n, const ncplane_options* nopts);
struct ncplane* ncplane_reparent(struct ncplane* n, struct ncplane* newparent);
struct ncplane* ncplane_reparent_family(struct ncplane* n, struct ncplane* newparent);
int ncplane_descendant_p(const struct ncplane* n, const struct ncplane* ancestor);
int ncplane_resize_realign(struct ncplane* n);
int ncplane_resize_maximize(struct ncplane* n);
int ncplane_resize_marginalized(struct ncplane* n);
int ncplane_resize_placewithin(struct ncplane* n);
void ncplane_set_resizecb(struct ncplane* n, int(resizecb)(struct ncplane));</code></pre><p>int (ncplane_resizecb(const struct ncplane n**))(struct ncplane*);**</p><pre><code>struct ncplane* ncplane_dup(struct ncplane* n, void* opaque);
int ncplane_resize(struct ncplane* n, int keepy, int keepx, int keepleny, int keeplenx, int yoff, int xoff, int ylen, int xlen);
int ncplane_move_yx(struct ncplane* n, int y, int x);
int ncplane_move_rel(struct ncplane* n, int y, int x);
void ncplane_yx(const struct ncplane* n, int* restrict y, int* restrict x);
int ncplane_y(const struct ncplane* n);
int ncplane_x(const struct ncplane* n);
void ncplane_abs_yx(const struct ncplane* n, int* y, int* x);
int ncplane_abs_y(const struct ncplane* n);
int ncplane_abs_x(const struct ncplane* n);
struct ncplane* ncplane_parent(struct ncplane* n);
const struct ncplane* ncplane_parent_const(const struct ncplane* n);
int ncplane_set_base_cell(struct ncplane* ncp, const nccell* c);
int ncplane_set_base(struct ncplane* ncp, const char* egc, uint16_t stylemask, uint64_t channels);
int ncplane_base(struct ncplane* ncp, nccell* c);
static inline void ncplane_move_top(struct ncplane* n);
static inline void ncplane_move_bottom(struct ncplane* n);
void ncplane_move_family_top(struct ncplane* n);
void ncplane_move_family_bottom(struct ncplane* n);
int ncplane_move_above(struct ncplane* restrict n, struct ncplane* restrict targ);
int ncplane_move_below(struct ncplane* restrict n, struct ncplane* restrict targ);
int ncplane_move_family_above(struct ncplane* restrict n, struct ncplane* restrict targ);
int ncplane_move_family_below(struct ncplane* restrict n, struct ncplane* restrict targ);
struct ncplane* ncplane_below(struct ncplane* n);
struct ncplane* ncplane_above(struct ncplane* n);
char* ncplane_at_cursor(struct ncplane* n, uint16_t* stylemask, uint64_t* channels);
int ncplane_at_cursor_cell(struct ncplane* n, nccell* c);
char* ncplane_at_yx(const struct ncplane* n, int y, int x, uint16_t* stylemask, uint64_t* channels);
int ncplane_at_yx_cell(struct ncplane* n, int y, int x, nccell* c);
uint32_t* ncplane_as_rgba(const struct ncplane* nc, ncblitter_e blit, unsigned begy, unsigned begx, unsigned leny, unsigned lenx, unsigned* pxdimy, unsigned* pxdimx);
char* ncplane_contents(const struct ncplane* nc, int begy, int begx, unsigned leny, unsigned lenx);
void* ncplane_set_userptr(struct ncplane* n, void* opaque);
void* ncplane_userptr(struct ncplane* n);
void ncplane_dim_yx(const struct ncplane* n, unsigned* restrict rows, unsigned* restrict cols);
static inline unsigned ncplane_dim_y(const struct ncplane* n);
static inline unsigned ncplane_dim_x(const struct ncplane* n);
void ncplane_cursor_yx(const struct ncplane* n, unsigned* restrict y, unsigned* restrict x);
unsigned ncplane_cursor_y(const struct ncplane* n);
unsigned ncplane_cursor_x(const struct ncplane* n);
void ncplane_translate(const struct ncplane* src, const struct ncplane* dst, int* restrict y, int* restrict x);
bool ncplane_translate_abs(const struct ncplane* n, int* restrict y, int* restrict x);
uint64_t ncplane_channels(const struct ncplane* n);
void ncplane_set_channels(struct ncplane* nc, uint64_t channels);
static inline unsigned ncplane_bchannel(struct ncplane* nc);
static inline unsigned ncplane_fchannel(struct ncplane* nc);
uint64_t ncplane_set_bchannel(struct ncplane* nc, uint32_t channel);
uint64_t ncplane_set_fchannel(struct ncplane* nc, uint32_t channel);
static inline unsigned ncplane_fg_rgb(struct ncplane* nc);
static inline unsigned ncplane_bg_rgb(struct ncplane* nc);
int ncplane_set_fg_rgb(struct ncplane* n, uint32_t channel);
int ncplane_set_bg_rgb(struct ncplane* n, uint32_t channel);
static inline unsigned ncplane_fg_alpha(struct ncplane* nc);
static inline unsigned ncplane_bg_alpha(struct ncplane* nc);
int ncplane_set_fg_alpha(struct ncplane* n, unsigned alpha);
int ncplane_set_bg_alpha(struct ncplane* n, unsigned alpha);
static inline unsigned ncplane_fg_rgb8(struct ncplane* n, unsigned* r, unsigned* g, unsigned* b);
static inline unsigned ncplane_bg_rgb8(struct ncplane* n, unsigned* r, unsigned* g, unsigned* b);
int ncplane_set_fg_rgb8(struct ncplane* n, unsigned r, unsigned g, unsigned b);
int ncplane_set_bg_rgb8(struct ncplane* n, unsigned r, unsigned g, unsigned b);
void ncplane_set_fg_rgb8_clipped(struct ncplane* n, int r, int g, int b);
void ncplane_set_bg_rgb8_clipped(struct ncplane* n, int r, int g, int b);
void ncplane_set_fg_default(struct ncplane* n);
void ncplane_set_bg_default(struct ncplane* n);
int ncplane_set_fg_palindex(struct ncplane* n, unsigned idx);
int ncplane_set_bg_palindex(struct ncplane* n, unsigned idx);
uint16_t ncplane_styles(const struct ncplane* n);
void ncplane_set_styles(struct ncplane* n, unsigned stylebits);
void ncplane_on_styles(struct ncplane* n, unsigned stylebits);
void ncplane_off_styles(struct ncplane* n, unsigned stylebits);
void ncplane_greyscale(struct ncplane* n);
int ncplane_blit_bgrx(struct ncplane* nc, int placey, int placex, int linesize, ncblitter_e blitter, const unsigned char* data, int begy, int begx, int leny, int lenx);
int ncplane_blit_rgba(struct ncplane* nc, int placey, int placex, int linesize, ncblitter_e blitter, const unsigned char* data, int begy, int begx, int leny, int lenx);
int ncplane_destroy(struct ncplane* n);
int ncplane_family_destroy(struct ncplane n);
void notcurses_drop_planes(struct notcurses* nc);
int ncplane_mergedown(struct ncplane* src, struct ncplane* dst, int begsrcy, int begsrcx, unsigned leny, unsigned lenx, int dsty, int dstx);
int ncplane_mergedown_simple(struct ncplane* restrict src, struct ncplane* restrict dst);
void ncplane_erase(struct ncplane* n);
int ncplane_erase_region(struct ncplane* n, int ystart, int xstart, int ylen, int xlen);
bool ncplane_set_scrolling(struct ncplane* n, unsigned scrollp);
bool ncplane_scrolling_p(const struct ncplane* n);
bool ncplane_set_autogrow(struct ncplane* n, unsigned growp);
bool ncplane_autogrow_p(const struct ncplane* n);
int ncplane_scrollup(struct ncplane* n, int r);
int ncplane_scrollup_child(struct ncplane* n, const struct ncplane* child);
int ncplane_rotate_cw(struct ncplane* n);
int ncplane_rotate_ccw(struct ncplane* n);
void ncplane_pixel_geom(const struct notcurses* n, unsigned* restrict pxy, unsigned* restrict pxx, unsigned* restrict celldimy, unsigned* restrict celldimx, unsigned* restrict maxbmapy, unsigned* restrict maxbmapx);
int ncplane_set_name(struct ncplane* n, const char* name);
char* ncplane_name(const struct ncplane* n);</code></pre><h2>DESCRIPTION</h2>
<p>Ncplanes are the fundamental drawing object of Notcurses. All output functions take a <b>struct ncplane</b> as an argument. They can be any size, and placed anywhere. In addition to its framebuffer--a rectilinear matrix of <b>nccell</b>s (see <b>notcurses_cell(3)</b>)--an ncplane is defined by:</p>
<dl> 
<dt>•</dt> 
<dd>a base <b>nccell</b>, used for any cell on the plane without a glyph,</dd> 
<dt>•</dt> 
<dd>the egcpool backing its <b>nccell</b>s,</dd> 
<dt>•</dt> 
<dd>a current cursor location,</dd> 
<dt>•</dt> 
<dd>a current style, foreground channel, and background channel,</dd> 
<dt>•</dt> 
<dd>its geometry,</dd> 
<dt>•</dt> 
<dd>a configured user pointer,</dd> 
<dt>•</dt> 
<dd>position relative to the standard plane,</dd> 
<dt>•</dt> 
<dd>the plane, if any, to which it is bound,</dd> 
<dt>•</dt> 
<dd>the next plane bound by the plane to which it is bound,</dd> 
<dt>•</dt> 
<dd>the head of the list of its bound planes,</dd> 
<dt>•</dt> 
<dd>its resize methodology,</dd> 
<dt>•</dt> 
<dd>whether a sprixel (see <b>notcurses_visual(3)</b>) is associated,</dd> 
<dt>•</dt> 
<dd>its z-index, and</dd> 
<dt>•</dt> 
<dd>a name (used only for debugging).</dd>
</dl>
<p>New planes can be created with <b>ncplane_create</b>. If a plane is bound to another, x and y coordinates are relative to the plane to which it is bound, and if this latter plane moves, all its bound planes move along with it. When a plane is destroyed, all planes bound to it (directly or transitively) are destroyed.</p>
<p>If the <b>NCPLANE_OPTION_HORALIGNED</b> flag is provided, <b></b><b><i>x</i></b><b></b> is interpreted as an <b>ncalign_e</b> rather than an absolute position. If the <b>NCPLANE_OPTION_VERALIGNED</b> flag is provided, <b></b><b><i>y</i></b><b></b> is interpreted as an <b>ncalign_e</b> rather than an absolute postiion. Either way, all positions are relative to the parent plane. <b>ncplane_resize_realign</b> should usually be used together with these flags, so that the plane is automatically realigned upon a resize of its parent.</p>
<p>If the <b>NCPLANE_OPTION_MARGINALIZED</b> flag is provided, neither <b>NCPLANE_OPTION_HORALIGNED</b> nor <b>NCPLANE_OPTION_VERALIGNED</b> may be provided, and <b></b><b><i>rows</i></b><b></b> and <b></b><b><i>cols</i></b><b></b> must both be 0. <b></b><b><i>y</i></b><b></b> and <b></b><b><i>x</i></b><b></b> will be interpreted as top and left margins. <b></b><b><i>margin_b</i></b><b></b> and <b></b><b><i>margin_r</i></b><b></b> will be interpreted as bottom and right margins. The plane will take the maximum space possible subject to its parent planes and these margins. The plane cannot become smaller than 1x1 (the margins are best-effort). <b>ncplane_resize_marginalized</b> should usually be used together with this flag, so that the plane is automatically resized.</p>
<p><b>ncplane_reparent</b> detaches the plane <b></b><b><i>n</i></b><b></b> from any plane to which it is bound, and binds it to <b></b><b><i>newparent</i></b><b></b>. Its children are reparented to its previous parent. The standard plane cannot be reparented. If <b></b><b><i>newparent</i></b><b></b> is <b>NULL</b>, the plane becomes the root plane of a new, unrendered stack. When <b>ncplane_reparent_family</b> is used, all planes bound to <b></b><b><i>n</i></b><b></b> move along with it during a reparenting operation. See Piles below.</p>
<p><b>ncplane_destroy</b> destroys a particular ncplane, after which it must not be used again. <b>notcurses_drop_planes</b> destroys all ncplanes other than the stdplane. Any references to such planes are, of course, invalidated. It is undefined to destroy a plane concurrently with any other operation involving that plane, or any operation involving the z-axis.</p>
<p>It is an error for two threads to concurrently mutate a single ncplane. So long as rendering is not taking place, however, multiple threads may safely output to multiple ncplanes. So long as all threads are readers, multiple threads may work with a single ncplane. A reading function is any which accepts a <b>const struct</b> <b>ncplane</b>.</p>
<p>A plane can be moved relative to its parent plane's origin with <b>ncplane_move_yx</b>. If the plane has no parent, the move is relative to the rendering area. A plane can be moved off-screen entirely, in which case it will not be visible following rasterization; it can also be partially off-screen.</p>
<p>A plane has a virtual cursor; set its new position with <b>ncplane_cursor_move_yx</b>. Specifying -1 as one or both coordinates will hold that axis constant. You may move a cursor relatively to its current position with <b>ncplane_cursor_move_rel</b>. Unless coordinates are specified for a call, action takes place at the plane's virtual cursor, which automatically moves along with output. The current virtual cursor location can be acquired with <b>ncplane_cursor_yx</b>.</p>
<p><b>ncplane_yx</b> returns the coordinates of the specified plane's origin, relative to the plane to which it is bound. Either or both of <b></b><b><i>y</i></b><b></b> and <b></b><b><i>x</i></b><b></b> may be <b>NULL</b>. <b>ncplane_y</b> and <b>ncplane_x</b> allow a single component of this location to be retrieved. <b>ncplane_abs_yx</b> returns the coordinates of the specified plane's origin relative to its pile.</p>
<p><b>ncplane_translate</b> translates coordinates expressed relative to the plane <b></b><b><i>src</i></b><b></b>, and writes the coordinates of that cell relative to <b></b><b><i>dst</i></b><b></b>. The cell need not intersect with <b></b><b><i>dst</i></b><b></b>, though this will yield coordinates which are invalid for writing or reading on <b></b><b><i>dst</i></b><b></b>. If <b></b><b><i>dst</i></b><b></b> is <b>NULL</b>, it is taken to refer to the standard plane. <b>ncplane_translate_abs</b> takes coordinates expressed relative to the standard plane, and returns coordinates relative to <b></b><b><i>dst</i></b><b></b>, returning <b>false</b> if the coordinates are invalid for <b></b><b><i>dst</i></b><b></b>.</p>
<p><b>ncplane_mergedown</b> writes to <b></b><b><i>dst</i></b><b></b> the frame that would be rendered if only <b></b><b><i>src</i></b><b></b> and <b></b><b><i>dst</i></b><b></b> existed on the z-axis, ad <b></b><b><i>dst</i></b><b></b> represented the entirety of the rendering region. Only those cells where <b></b><b><i>src</i></b><b></b> intersects with <b></b><b><i>dst</i></b><b></b> might see changes. It is an error to merge a plane onto itself.</p>
<p><b>ncplane_erase</b> zeroes out every cell of the plane, dumps the egcpool, and homes the cursor. The base cell is preserved, as are the active attributes. <b>ncplane_erase_region</b> does the same for a subregion of the plane. For the latter, supply 0 for <b></b><b><i>ylen</i></b><b></b> and/or <b></b><b><i>xlen</i></b><b></b> to erase through that dimension, starting at the specified point. Supply -1 for <b></b><b><i>ystart</i></b><b></b> and/or <b></b><b><i>xstart</i></b><b></b> to use the cursor's current position along that axis for a starting point. Negative <b></b><b><i>ylen</i></b><b></b> and <b></b><b><i>xlen</i></b><b></b> move up and to the left from the starting coordinate; positive <b></b><b><i>ylen</i></b><b></b> and <b></b><b><i>xlen</i></b><b></b> move down and to the right from same. See BUGS below.</p>
<p>When a plane is resized (whether by <b>ncplane_resize</b>, <b>SIGWINCH</b>, or any other mechanism), a depth-first recursion is performed on its children. Each child plane having a non-<b>NULL</b> <b>resizecb</b> will see that callback invoked following resizing of its parent's plane. If it returns non-zero, the resizing cascade terminates, returning non-zero. Otherwise, resizing proceeds recursively.</p>
<p><b>ncplane_move_top</b> and <b>ncplane_move_bottom</b> extract their argument <b></b><b><i>n</i></b><b></b> from the z-axis, and reinsert it at the top or bottom, respectively, of its pile. These functions are both O(1). <b>ncplane_move_family_top</b> and <b>ncplane_move_family_bottom</b> do the same, and move any bound descendants along with the plane. Ordering among the plane and its descendants will be maintained. For example, assume a pile with A at the top of its z-axis, followed by B, C, D, and E, where E is bound to C. Calling <b>ncplane_move_family_top</b> on C will result in the order CEABD. Calling <b>ncplane_move_family_bottom</b> on C will result in the order ABDCE. Calling <b>ncplane_move_family_top</b> or <b>ncplane_move_top</b> on E will result in EABCD. Calling <b>ncplane_move_family_bottom</b> on E is a no-op. These two functions are O(N) on the number of planes in the pile.</p>
<p><b>ncplane_move_above</b> and <b>ncplane_move_below</b> move the argument <b></b><b><i>n</i></b><b></b> above or below, respectively, the argument <b></b><b><i>targ</i></b><b></b>. Both operate in O(1).</p>
<p><b>ncplane_at_yx</b> and <b>ncplane_at_yx_cell</b> retrieve the contents of the plane at the specified coordinate. The content is returned as it will be used during rendering, and thus integrates any base cell as appropriate. If called on the secondary columns of a wide glyph, <b>ncplane_at_yx</b> returns the EGC, and thus cannot be used to distinguish between primary and secondary columns. <b>ncplane_at_yx_cell</b>, however, preserves this information: retrieving a secondary column of a wide glyph with <b>ncplane_at_yx_cell</b> will fill in the <b>nccell</b> argument such that <b>nccell_extended_gcluster(3)</b> returns an empty string, and <b>nccell_wide_right_p(3)</b> returns <b>true</b>.</p>
<p>If <b>ncplane_at_yx</b> is invoked upon a sprixel plane, the control sequence will be returned for any valid coordinates (note that this may be quite large). This does not apply to <b>ncplane_at_yx_cell</b>, which will return an error.</p>
<p><b>ncplane_set_name</b> sets the plane's name, freeing any old name. <b></b><b><i>name</i></b><b></b> may be <b>NULL</b>. <b>ncplane_set_name</b> duplicates the provided name internally.</p> <h3>Base cells</h3>
<p>Each plane has a base cell, initialized to all zeroes. When rendering, the cells of the plane are examined in turn. Each cell has three independent rendering elements--its EGC, its foreground channel, and its background channel. Any default channel is replaced with the corresponding channel from that plane's base cell. <b>ncplane_erase</b> has no effect on the base cell. Calling <b>ncplane_erase</b> on a plane whose base cell is a purple 'A' results (for rendering purposes) in a plane made up entirely of purple 'A's.</p>
<p><b>ncplane_set_base_cell</b> uses the <b>nccell</b> <b></b><b><i>c</i></b><b></b> (which must be bound to the <b>ncplane</b> <b></b><b><i>ncp</i></b><b></b>, and must be the first <b>nccell</b> of a multicolumn sequence) to set the base cell. <b>ncplane_set_base</b> does the same with <b></b><b><i>egc</i></b><b></b>, <b></b><b><i>stylemask</i></b><b></b>, and <b></b><b><i>channels</i></b><b></b>.</p> <h3>Piles</h3>
<p>A single Notcurses context is made up of one or more piles. A pile is a set of one or more <b>ncplane</b>s, including the partial orderings made up of their binding and z-axis pointers. A pile has a top and bottom <b>ncplane</b> (this might be a single plane), and one or more root planes (planes which are bound to themselves). Multiple threads can concurrently operate on distinct piles, even changing one while rendering another.</p>
<p>Each plane is part of one and only one pile. By default, a plane is part of the same pile containing that plane to which it is bound. If <b>ncpile_create</b> is used in the place of <b>ncplane_create</b>, the returned plane becomes the root plane, top, and bottom of a new pile. As a root plane, it is bound to itself. A new pile can also be created by reparenting a plane to itself, though if the plane is already a root plane, this is a no-op.</p>
<p>When a plane is moved to a different pile (whether new or preexisting), any planes which were bound to it are rebound to its previous parent. If the plane was a root plane of some pile, any bound planes become root planes. The new plane is placed immediately atop its new parent on its new pile's z-axis. When <b>ncplane_reparent_family</b> is used, all planes bound to the reparented plane are moved along with it. Their relative z-order is maintained.</p>
<p>More information is available from <b>notcurses_pile(3)</b>.</p> <h3>Binding</h3>
<p>The planes of a pile make up a directed acyclic forest. Planes bound to themselves make up the root planes of the pile. Every plane is either a root plane, or bound to some other plane in its pile. A plane and its descendants make up a family. When a plane is moved using <b>ncplane_move_yx</b>, its family is moved along with it.</p> <h3>Scrolling</h3>
<p>All planes, including the standard plane, are created with scrolling disabled. Control scrolling on a per-plane basis with <b>ncplane_set_scrolling</b>. Attempting to print past the end of a line will stop at the plane boundary, and indicate an error. On a plane 10 columns wide and two rows high, printing &quot;0123456789&quot; at the origin should succeed, but printing &quot;01234567890&quot; will by default fail at the eleventh character. In either case, the cursor will be left at location 0x10; it must be moved before further printing can take place. If scrolling is enabled, the first row will be filled with 01234546789, the second row will have 0 written to its first column, and the cursor will end up at 1x1. Note that it is still an error to manually attempt to move the cursor off-plane, or to specify off-plane output. Box-drawing does not result in scrolling; attempting to draw a 2x11 box on our 2x10 plane will result in an error and no output. When scrolling is enabled, and output takes place while the cursor is past the end of the last row, the first row is discarded, all other rows are moved up, the last row is cleared, and output begins at the beginning of the last row. This does not take place until output is generated (i.e. it is possible to fill a plane when scrolling is enabled).</p>
<p>Creating a plane with the <b>NCPLANE_OPTION_VSCROLL</b> flag is equivalent to immediately calling <b>ncplane_set_scrolling</b> on that plane with an argument of <b>true</b>.</p>
<p>By default, planes bound to a scrolling plane will scroll along with it, if they intersect the plane. This can be disabled by creating them with the <b>NCPLANE_OPTION_FIXED</b> flag.</p> <h3>Autogrow</h3>
<p>Normally, once output reaches the right boundary of a plane, it is impossible to place more output unless the cursor is first moved. If scrolling is enabled, the cursor will automatically move down and to the left in this case, but upon reaching the bottom right corner of the plane, it is impossible to place more output without a scrolling event. If autogrow is in play, the plane will automatically be enlarged to accommodate output. If scrolling is disabled, growth takes place to the right; it otherwise takes place at the bottom. The plane only grows in one dimension. Autogrow cannot be enabled for the standard plane.</p>
<p>Creating a plane with the <b>NCPLANE_OPTION_AUTOGROW</b> flag is equivalent to immediately calling <b>ncplane_set_autogrow</b> on that plane with an argument of <b>true</b>.</p> <h3>Bitmaps</h3>
<p><b>ncplane_pixel_geom</b> retrieves pixel geometry details. <b>pxy</b> and <b>pxx</b> return the size of the plane in pixels. <b>celldimy</b> and <b>celldimx</b> return the size of a cell in pixels (these ought be the same across planes). <b>maxbmapy</b> and <b>maxbmapx</b> describe the largest bitmap which can be displayed in the plane. Any parameter (save <b>n</b>) may be <b>NULL</b>.</p>
<p>When a plane is blitted to using <b>ncvisual_blit</b> and <b>NCBLIT_PIXEL</b> (see <b>notcurses_visual(3)</b>), it ceases to accept cell-based output. The sprixel will remain associated until a new sprixel is blitted to the plane, the plane is resized, the plane is erased, or the plane is destroyed. The base cell of a sprixelated plane has no effect; if the sprixel is not even multiples of the cell geometry, the &quot;excess plane&quot; is ignored during rendering.</p> <h2>RETURN VALUES</h2>
<p><b>ncplane_create</b> and <b>ncplane_dup</b> return a new <b>struct ncplane</b> on success, or <b>NULL</b> on failure.</p>
<p><b>ncplane_userptr</b> returns the configured user pointer for the ncplane, and cannot fail.</p>
<p><b>ncplane_below</b> returns the plane below the specified ncplane. If the provided plane is the bottommost plane, NULL is returned. It cannot fail.</p>
<p><b>ncplane_set_scrolling</b> returns <b>true</b> if scrolling was previously enabled, and <b>false</b> otherwise.</p>
<p><b>ncplane_at_yx</b> and <b>ncplane_at_cursor</b> return a heap-allocated copy of the EGC at the relevant cell, or <b>NULL</b> if the cell is invalid. The caller should free this result. <b>ncplane_at_yx_cell</b> and <b>ncplane_at_cursor_cell</b> instead load these values into an <b>nccell</b>, which is invalidated if the associated plane is destroyed. The caller should release this <b>nccell</b> with <b>nccell_release</b>.</p>
<p><b>ncplane_as_rgba</b> returns a heap-allocated array of <b>uint32_t</b> values, each representing a single RGBA pixel, or <b>NULL</b> on failure.</p>
<p><b>ncplane_erase_region</b> returns -1 if <b>ystart</b> or <b>xstart</b> are less than -1, or outside the plane.</p>
<p><b>ncplane_cursor_move_yx</b> returns -1 if the coordinates are beyond the dimensions of the specified plane (except for the special value -1).</p>
<p><b>ncplane_cursor_move_rel</b> returns -1 if the coordinates are beyond the dimensions of the specified plane.</p>
<p><b>ncplane_name</b> returns a heap-allocated copy of the plane's name, or NULL if it has no name (or on error).</p>
<p>Functions returning <b>int</b> return 0 on success, and non-zero on error.</p>
<p>All other functions cannot fail (and return <b>void</b>).</p>  <h2>BUGS</h2>
<p><b>ncplane_at_yx</b> doesn't yet account for bitmap-based graphics (see <b>notcurses_visual(3)</b>). Whatever glyph-based contents existed on the plane when the bitmap was blitted will continue to be returned.</p>
<p>When the alternate screen is not used (see <b>notcurses_init(3)</b>), the contents of the terminal at startup remain present until obliterated on a cell-by-cell basis. <b>ncplane_erase</b> and <b>ncplane_erase_region</b> <b>cannot</b> be used to clear the terminal of startup content. If you want the screen cleared on startup, but do not want to use (or rely on) the alternate screen, use something like:</p>
<dl> 
 
<dd> <pre>ncplane_set_base(notcurses_stdplane(nc), &quot; &quot;, 0, 0);
notcurses_render(nc);
    </pre> </dd>
</dl>
<p>or simply:</p>
<dl> 
 
<dd> <pre>notcurses_refresh(nc);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>notcurses_capabilities(3)</b>, <b>notcurses_cell(3)</b>, <b>notcurses_output(3)</b>, <b>notcurses_pile(3)</b>, <b>notcurses_stdplane(3)</b>, <b>notcurses_visual(3)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
