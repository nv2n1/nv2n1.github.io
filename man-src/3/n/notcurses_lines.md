---
title: "notcurses_lines(3)"
name: "notcurses_lines"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_lines/"
description: "notcurses_lines – operations on lines and boxes"
---

<p>notcurses_lines – operations on lines and boxes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;
int ncplane_hline_interp(struct ncplane* n, const nccell* c, unsigned len, uint64_t c1, uint64_t c2);
static inline int ncplane_hline(struct ncplane* n, const nccell* c, unsigned len);
int ncplane_vline_interp(struct ncplane* n, const nccell* c, unsigned len, uint64_t c1, uint64_t c2);
static inline int ncplane_vline(struct ncplane* n, const nccell* c, unsigned len);</code></pre><dl> 
 
<dd> <pre>#define NCBOXMASK_TOP    0x0001
#define NCBOXMASK_RIGHT  0x0002
#define NCBOXMASK_BOTTOM 0x0004
#define NCBOXMASK_LEFT   0x0008
#define NCBOXGRAD_TOP    0x0010
#define NCBOXGRAD_RIGHT  0x0020
#define NCBOXGRAD_BOTTOM 0x0040
#define NCBOXGRAD_LEFT   0x0080
#define NCBOXCORNER_MASK 0x0300
#define NCBOXCORNER_SHIFT 8u
    </pre> </dd>
</dl><pre><code>int ncplane_box(struct ncplane* n, const nccell* ul, const nccell* ur, const nccell* ll, const nccell* lr, const nccell* hline, const nccell* vline, int ystop, int xstop, unsigned ctlword);
static inline int ncplane_box_sized(struct ncplane* n, const nccell* ul, const nccell* ur, const nccell* ll, const nccell* lr, const nccell* hline, const nccell* vline, int ylen, int xlen, unsigned ctlword);
static inline int ncplane_perimeter(struct ncplane* n, const nccell* ul, const nccell* ur, const nccell* ll, const nccell* lr, const nccell* hline, const nccell* vline, unsigned ctlword)
static inline int nccells_load_box(struct ncplane* n, uint16_t styles, uint64_t channels, nccell* ul, nccell* ur, nccell* ll, nccell* lr, nccell* hl, nccell* vl, const char* gclusters);
static inline int nccells_rounded_box(struct ncplane* n, uint16_t styles, uint64_t channels, nccell* ul, nccell* ur, nccell* ll, nccell* lr, nccell* hl, nccell* vl);
static inline int ncplane_rounded_box(struct ncplane* n, uint16_t styles, uint64_t channels, int ystop, int xstop, unsigned ctlword);
static inline int ncplane_rounded_box_sized(struct ncplane* n, uint16_t styles, uint64_t channels, int ylen, int xlen, unsigned ctlword);
static inline int nccells_double_box(struct ncplane* n, uint16_t styles, uint64_t channels, nccell* ul, nccell* ur, nccell* ll, nccell* lr, nccell* hl, nccell* vl);
static inline int ncplane_double_box(struct ncplane* n, uint16_t styles, uint64_t channels, int ystop, int xstop, unsigned ctlword);
static inline int ncplane_double_box_sized(struct ncplane* n, uint16_t styles, uint64_t channels, int ylen, int xlen, unsigned ctlword);
int ncplane_polyfill_yx(struct ncplane* n, unsigned y, unsigned x, const nccell* c);
int ncplane_gradient(struct ncplane* n, int y, int x, unsigned ylen, unsigned xlen, const char* egc, uint16_t stylemask, uint64_t ul, uint64_t ur, uint64_t ll, uint64_t lr);
int ncplane_highgradient2x1(struct ncplane* n, int y, int x, unsigned ylen, unsigned xlen, uint32_t ul, uint32_t ur, uint32_t ll, uint32_t lr);
int ncplane_format(struct ncplane* n, int y, int x, unsigned ylen, unsigned xlen, uint16_t stylemask);
int ncplane_stain(struct ncplane* n, int y, int x, unsigned ylen, unsigned xlen, uint64_t ul, uint64_t ur, uint64_t ll, uint64_t lr);</code></pre><h2>DESCRIPTION</h2>
<p><b>ncplane_polyfill_yx</b> starts at the specified <b></b><b><i>y</i></b><b></b> and <b></b><b><i>x</i></b><b></b> (provide -1 to use the cursor's position in the relevant dimension). The cell at these coordinates is replaced with <b></b><b><i>c</i></b><b></b>. All connected cells having the same content as this original cell are replaced with <b></b><b><i>c</i></b><b></b>, recursively. Two cells are connected if they are vertical or horizontal neighbors of one another.</p>
<p><b>ncplane_gradient</b> replaces all glyphs in the specified area with <b></b><b><i>egc</i></b><b></b>, and colors them with the specified gradient. All content within the specified area is destroyed.</p>
<p><b>ncplane_gradient2x1</b> draws a high-definition gradient in the specified area. It will return an error if UTF8 is not being used. The gradient is drawn using the UPPER HALF BLOCK glyph, with two vertical steps and one horizontal step in each cell. Since cells are often about twice as tall as they are wide, this tends to result in very even color differences. All content within the specified area is destroyed.</p>
<p><b>ncplane_format</b> sets the attributes of every cell in the region having its upper-left corner at <b></b><b><i>y</i></b><b></b> and <b></b><b><i>x</i></b><b></b> (provide -1 to use the cursor's position in the relevant dimension), and its area defined by <b></b><b><i>ylen</i></b><b></b> and <b></b><b><i>xlen</i></b><b></b> (provide 0 to use all remaining area to the right and below, respectively). Channels and glyphs will be unaffected.</p>
<p><b>ncplane_stain</b> works the same way, but sets channels. Standard linear interpolation is applied between the provided corner channels. Glyphs and their attributes will be unaffected.</p>
<p>Box- and line-drawing is unaffected by a plane's scrolling status.</p> <h2>RETURN VALUES</h2>
<p><b>ncplane_format</b>, <b>ncplane_stain</b>, <b>ncplane_gradient</b>, <b>ncplane_gradient2x1</b>, and <b>ncplane_polyfill_yx</b> return -1 if any coordinates are outside the plane, and otherwise the number of cells affected.</p>
<p><b>ncplane_hline_interp</b>, <b>ncplane_hline</b>, <b>ncplane_vline_interp</b>, and <b>ncplane_vline</b> all return the number of glyphs drawn on success, or -1 on failure. Passing a length of 0 is an error.</p> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>notcurses_cell(3)</b>, <b>notcurses_plane(3)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
