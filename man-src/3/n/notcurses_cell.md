---
title: "notcurses_cell(3)"
name: "notcurses_cell"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_cell/"
description: "notcurses_cell – operations on nccell objects"
---

<p>notcurses_cell – operations on nccell objects</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;</code></pre><dl> 
 
<dd> <pre>// See DESCRIPTION below for information on EGC encoding
typedef struct nccell {
  uint32_t gcluster;          // 4B → 4B
  uint8_t gcluster_backstop;  // 1B → 5B (8 bits of zero)
  uint8_t width;              // 1B → 6B (8 bits of column width)
  uint16_t stylemask;         // 2B → 8B (16 bits of NCSTYLE_* attributes)
  uint64_t channels;
} nccell;
#define NCCELL_TRIVIAL_INITIALIZER \
 { .gcluster = '\0', .stylemask = 0, .channels = 0, }
#define NCCELL_CHAR_INITIALIZER(c) \
 { .gcluster = (c), .stylemask = 0, .channels = 0, }
#define NCCELL_INITIALIZER(c, s, chan) \
 { .gcluster = (c), .stylemask = (s), .channels = (chan), }
#define NCALPHA_HIGHCONTRAST  0x30000000ull
#define NCALPHA_TRANSPARENT   0x20000000ull
#define NCALPHA_BLEND         0x10000000ull
#define NCALPHA_OPAQUE        0x00000000ull
    </pre> </dd>
</dl><pre><code>void nccell_init(nccell* c);
int nccell_load(struct ncplane* n, nccell* c, const char* gcluster);
int nccell_prime(struct ncplane* n, nccell* c, const char* gcluster, uint32_t stylemask, uint64_t channels);
int nccell_duplicate(struct ncplane* n, nccell* targ, const nccell* c);
void nccell_release(struct ncplane* n, nccell* c);
int nccell_cols(const nccell* c);
void nccell_styles_set(nccell* c, unsigned stylebits);
unsigned nccell_styles(const nccell* c);
bool nccellcmp(const struct ncplane* n1, const nccell* c1, const struct ncplane* n2, const nccell* c2);
void nccell_on_styles(nccell* c, unsigned stylebits);
void nccell_off_styles(nccell* c, unsigned stylebits);
void nccell_set_fg_default(nccell* c);
void nccell_set_bg_default(nccell* c);
int nccell_set_fg_alpha(nccell* c, unsigned alpha);
int nccell_set_bg_alpha(nccell* c, unsigned alpha);
bool nccell_double_wide_p(const nccell* c);
const char* nccell_extended_gcluster(const struct ncplane* n, const nccell* c);
char* nccell_strdup(const struct ncplane* n, const nccell* c);
int nccell_load_char(struct ncplane* n, nccell* c, char ch);
int nccell_load_egc32(struct ncplane* n, nccell* c, uint32_t egc);
int nccell_load_ucs32(struct ncplane* n, nccell* c, uint32_t u);
char* nccell_extract(const struct ncplane* n, const nccell* c, uint16_t* stylemask, uint64_t* channels);
uint64_t nccell_channels(const nccell* c);
uint32_t nccell_bchannel(const nccell* c);
uint32_t nccell_fchannel(const nccell* c);
uint64_t nccell_set_channels(nccell* c, uint64_t channels);
uint64_t nccell_set_bchannel(nccell* c, uint32_t channel);
uint64_t nccell_set_fchannel(nccell* c, uint32_t channel);
uint32_t nccell_fg_rgb(const nccell* c);
uint32_t nccell_bg_rgb(const nccell* c);
unsigned nccell_fg_alpha(const nccell* c);
unsigned nccell_bg_alpha(const nccell* c);
unsigned nccell_fg_rgb8(const nccell* c, unsigned* r, unsigned* g, unsigned* b);
unsigned nccell_bg_rgb8(const ncell* c, unsigned* r, unsigned* g, unsigned* b);
int nccell_set_fg_rgb8(nccell* c, unsigned r, unsigned g, unsigned b);
int nccell_set_bg_rgb8(nccell* c, unsigned r, unsigned g, unsigned b);
void nccell_set_fg_rgb8_clipped(nccell* c, int r, int g, int b);
void nccell_set_bg_rgb8_clipped(nccell* c, int r, int g, int b);
int nccell_set_fg_rgb(nccell* c, uint32_t channel);
int nccell_set_bg_rgb(nccell* c, uint32_t channel);
bool nccell_fg_default_p(const nccell* c);
bool nccell_bg_default_p(const nccell* c);
int nccell_set_fg_palindex(nccell* cl, unsigned idx);
int nccell_set_bg_palindex(nccell* cl, unsigned idx);
uint32_t nccell_fg_palindex(const nccell* cl);
uint32_t nccell_bg_palindex(const nccell* cl);
bool nccell_fg_palindex_p(const nccell* cl);
bool nccell_bg_palindex_p(const nccell* cl);
int ncstrwidth(const char* text);
int ncstrwidth_valid(const char* text, int* validbytes, int* validwidth);</code></pre><h2>DESCRIPTION</h2>
<p>Cells make up the framebuffer associated with each plane, with one cell per addressable coordinate. You should not usually need to interact directly with <b>nccell</b>s.</p>
<p>Each <b>nccell</b> contains exactly one extended grapheme cluster. If the EGC is encoded in UTF-8 with four or fewer bytes (all Unicode codepoints as of Unicode 13 can be encoded in no more than four UTF-8 bytes), it is encoded directly into the <b>nccell</b>'s <b>gcluster</b> field, and no additional storage is necessary. Otherwise, the EGC is stored as a nul-terminated UTF-8 string in some backing egcpool. Egcpools are associated with <b>ncplane</b>s, so <b>nccell</b>s must be considered associated with <b>ncplane</b>s. Indeed, <b>ncplane_erase</b> destroys the backing storage for all a plane's cells, invalidating them. This association is formed at the time of <b>nccell_load</b>, <b>nccell_prime</b>, or <b>nccell_duplicate</b>. All of these functions first call <b>nccell_release</b>, as do <b>nccell_load_egc32</b>, <b>nccell_load_char</b>, and <b>nccell_load_ucs32</b>. When done using a <b>nccell</b> entirely, call <b>nccell_release</b>. <b>ncplane_destroy</b> will free up the memory used by the <b>nccell</b>, but the backing egcpool has a maximum size of 16MiB, and failure to release <b>nccell</b>s can eventually block new output. Writing over an <b>ncplane</b>'s cells releases them automatically.</p>
<p><b>nccell_extended_gcluster</b> provides a nul-terminated handle to the EGC. This ought be considered invalidated by changes to the <b>nccell</b> or <b>egcpool</b>. The handle is <b>not</b> heap-allocated; do <b>not</b> attempt to <b><a href="/docs/linux/man/3-free/">free</a>(3)</b> it. A heap-allocated copy can be acquired with <b>nccell_strdup</b>.</p>
<p><b>ncstrwidth_valid</b> returns the number of columns occupied by a valid UTF-8 string, or -1 if an error is encountered. In either case, the number of valid bytes and columns, respectively, consumed before error into <b></b><b><i>validbytes</i></b><b></b> and <b></b><b><i>validwidth</i></b><b></b> (assuming them to not be <b>NULL</b>).</p>
<p><b>nccell_fg_palindex</b> extracts the palette index from a cell's foreground channel. The channel must be palette-indexed, or the return value is meaningless. Verify palette indexing with <b>nccell_fg_palindex_p</b>. A cell's foreground channel can be set to palette-indexed mode (and have the index set) with <b>nccell_set_fg_palindex</b>. The index must be less than <b>NCPALETTESIZE</b>. Replace <b>fg</b> with <b>bg</b> to operate on the background channel.</p> <h2>RETURN VALUES</h2>
<p><b>nccell_load</b> and similar functions return the number of bytes loaded from the EGC, or -1 on failure. They can fail due to either an invalid UTF-8 input, or the backing egcpool reaching its maximum size.</p>
<p><b>nccell_set_fg_rgb8</b> and similar functions will return -1 if provided invalid inputs, and 0 otherwise.</p>
<p><b>nccellcmp</b> returns a negative integer, 0, or a positive integer if <b></b><b><i>c1</i></b><b></b> is less than, equal to, or more than <b></b><b><i>c2</i></b><b></b>, respectively.</p>
<p><b>nccell_extended_gcluster</b> returns <b>NULL</b> if called on a sprixel (see <b>notcurses_visual(3)</b>.</p>
<p><b>nccell_cols</b> returns the number of columns occupied by <b></b><b><i>c</i></b><b></b>, according to <b><a href="/docs/linux/man/3-wcwidth/">wcwidth</a>(3)</b>*. <b>ncstrwidth</b> is an equivalent for strings. <b>ncstrwidth_valid</b> returns the same value as <b>ncstrwidth</b>.</p> <h2>NOTES</h2>
<p><b>cell</b> was renamed to <b>nccell</b> in Notcurses 2.2.0, so as not to bleed such a common term into the (single, global) C namespace. <b>cell</b> will be retained as an alias until Notcurses 3.0. Likewise, many functions prefixed with <b>cell</b> have been renamed to start with <b>nccell</b>.</p> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>notcurses_channels(3)</b>, <b>notcurses_plane(3)</b>, <b>notcurses_output(3)</b>, <b>notcurses_visual(3)</b>, <b><a href="/docs/linux/man/3-wcwidth/">wcwidth</a>(3)</b>, <b><a href="/docs/linux/man/7-utf8/">utf8</a>(7)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
