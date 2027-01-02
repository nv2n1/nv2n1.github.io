---
title: "notcurses_channels(3)"
name: "notcurses_channels"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_channels/"
description: "notcurses_channels – operations on notcurses channels"
---

<p>notcurses_channels – operations on notcurses channels</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;</code></pre><dl> 
 
<dd> <pre>#define NCCHANNEL_INITIALIZER(r, g, b) \
  (((uint32_t)r &lt;&lt; 16u) + ((uint32_t)g &lt;&lt; 8u) + (b) + NC_BGDEFAULT_MASK)
#define NCCHANNELS_INITIALIZER(fr, fg, fb, br, bg, bb) \
  ((NCCHANNEL_INITIALIZER(fr, fg, fb) &lt;&lt; 32ull) + \
   (NCCHANNEL_INITIALIZER(br, bg, bb)))
    </pre> </dd>
</dl><pre><code>uint32_t ncchannel_r(uint32_t channel);
uint32_t ncchannel_g(uint32_t channel);
uint32_t ncchannel_b(uint32_t channel);
uint32_t ncchannel_rgb(uint32_t channel);
uint32_t ncchannel_rgb8(uint32_t channel, uint32_t* restrict r, uint32_t* restrict g, uint32_t* restrict b);
int ncchannel_set_rgb8(uint32_t* channel, unsigned r, unsigned g, unsigned b);
int ncchannel_set(uint32_t* channel, uint32_t rgb);
uint32_t ncchannel_alpha(uint32_t channel);
int ncchannel_set_alpha(uint32_t* channel, unsigned alpha);
bool ncchannel_default_p(uint32_t channel);
uint32_t ncchannel_set_default(uint32_t* channel);
uint32_t ncchannels_fg_rgb(uint64_t channels);
uint32_t ncchannels_bg_rgb(uint64_t channels);
int ncchannels_set_fg_rgb(uint64_t* channels, uint32_t rgb);
int ncchannels_set_bg_rgb(uint64_t* channels, uint32_t rgb);
unsigned ncchannels_fg_alpha(uint64_t channels);
unsigned ncchannels_bg_alpha(uint64_t channels);
int ncchannels_set_fg_alpha(uint64_t* channels, int alpha);
int ncchannels_set_bg_alpha(uint64_t* channels, int alpha);
uint32_t ncchannels_fg_rgb8(uint64_t channels, unsigned* r, unsigned* g, unsigned* b);
uint32_t ncchannels_bg_rgb8(uint64_t channels, unsigned* r, unsigned* g, unsigned* b);
int ncchannels_set_fg_rgb8(uint64_t* channels, unsigned r, unsigned g, unsigned b);
int ncchannels_set_bg_rgb8(uint64_t* channels, unsigned r, unsigned g, unsigned b);
bool ncchannels_fg_default_p(uint64_t channels);
bool ncchannels_bg_default_p(uint64_t channels);
uint64_t ncchannels_set_fg_default(uint64_t* channels);
uint64_t ncchannels_set_bg_default(uint64_t* channels);
uint64_t ncchannels_reverse(uint64_t channels);
unsigned ncchannel_palindex(uint32_t channel);
bool ncchannel_palindex_p(uint32_t channel);
int ncchannel_set_palindex(uint32_t* channel, unsigned idx);
unsigned ncchannels_fg_palindex(uint64_t channels);
unsigned ncchannels_bg_palindex(uint64_t channels);
int ncchannels_set_fg_palindex(uint64_t* channels, unsigned idx);
int ncchannels_set_bg_palindex(uint64_t* channels, unsigned idx);
uint64_t ncchannels_set_channels(uint64_t* dst, uint64_t channels);
uint64_t ncchannels_channels(uint64_t channels);
uint64_t ncchannels_combine(uint32_t fchan, uint32_t bchan);</code></pre><h2>DESCRIPTION</h2>
<p>Channels ought not be manually manipulated. They contain several bits used &quot;behind the scenes&quot;, and e.g. direct assignment is likely to lead to strange and infrequent failures. To assign one channel pair to another, use <b>ncchannels_set_channels</b>. To assign a channel to a channel pair's foreground, use <b>ncchannels_set_fchannel</b>. To assign a channel to a channel pair's background, use <b>ncchannels_set_bchannel</b>.</p>
<p><b>ncchannel_palindex</b> extracts the palette index from a channel. The channel must be palette-indexed, or the return value is meaningless. Verify palette indexing with <b>ncchannel_palindex_p</b>. A channel can be set to palette indexed mode (and have the index set) with <b>ncchannel_set_palindex</b>. The index must be less than <b>NCPALETTESIZE</b>.</p>
<p><b>ncchannels_combine</b> creates a new channel pair using <b></b><b><i>fchan</i></b><b></b> as the foreground channel and <b></b><b><i>bchan</i></b><b></b> as the background channel.</p> <h2>RETURN VALUES</h2>
<p>Functions returning <b>int</b> return -1 on failure, or 0 on success. Failure is always due to invalid inputs. Functions returning <b>bool</b> are predicates, and return the requested value. Functions returning <b>unsigned</b> forms return the input, modified as requested.</p>
<p><b>ncchannels_reverse</b> inverts the color components of the two channels, while holding all other elements constant. It's the Notcurses approximation to reverse video.</p> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>notcurses_cell(3)</b>, <b>notcurses_plane(3)</b>, <b>notcurses_output(3)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
