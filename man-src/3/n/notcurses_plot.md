---
title: "notcurses_plot(3)"
name: "notcurses_plot"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_plot/"
description: "notcurses_plot – high level widget for plotting"
---

<p>notcurses_plot – high level widget for plotting</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;</code></pre><dl> 
 
<dd> <pre>#define NCPLOT_OPTION_LABELTICKSD   0x0001u
#define NCPLOT_OPTION_EXPONENTIALD  0x0002u
#define NCPLOT_OPTION_VERTICALI     0x0004u
#define NCPLOT_OPTION_NODEGRADE     0x0008u
#define NCPLOT_OPTION_DETECTMAXONLY 0x0010u
#define NCPLOT_OPTION_PRINTSAMPLE   0x0020u
typedef struct ncplot_options {
  // channels for the maximum and minimum levels.
  // lerp across the domain between these two.
  uint64_t maxchannels;
  uint64_t minchannels;
  // styling used for labels (NCPLOT_OPTION_LABELTICKSD)
  uint16_t legendstyle;
  // pass NCBLIT_DEFAULT maps to NCBLIT_8x1 (assuming
  // UTF8) or NCBLIT_1x1 (in an ASCII environment)
  ncblitter_e gridtype;
  // independent variable can either be a contiguous range,
  // or a finite set of keys. for a time range, say the
  // previous hour sampled with second resolution, the
  // independent variable would be the range [0..3600): 3600.
  // if rangex is 0, it is dynamically set to the number
  // of columns.
  int rangex;
  const char* title;   // optional title
  uint64_t flags;      // bitfield over NCPLOT_OPTION_*
} ncplot_options;
    </pre> </dd>
</dl><pre><code>struct ncuplot* ncuplot_create(struct ncplane* n, const ncplot_options* opts, uint64_t miny, uint64_t maxy);
struct ncdplot* ncdplot_create(struct ncplane* n, const ncplot_options* opts, double miny, double maxy);
struct ncplane* ncuplot_plane(struct ncuplot* n);
struct ncplane* ncdplot_plane(struct ncdplot* n);
int ncuplot_add_sample(struct ncuplot* n, uint64_t x, uint64_t y);
int ncdplot_add_sample(struct ncdplot* n, uint64_t x, double y);
int ncuplot_set_sample(struct ncuplot* n, uint64_t x, uint64_t y);
int ncdplot_set_sample(struct ncdplot* n, uint64_t x, double y);
int ncuplot_sample(const struct ncuplot* n, uint64_t x, uint64_t* y);
int ncdplot_sample(const struct ncdplot* n, uint64_t x, double* y);
void ncuplot_destroy(struct ncuplot* n);
void ncdplot_destroy(struct ncdplot* n);</code></pre><h2>DESCRIPTION</h2>
<p>These functions support histograms. The independent variable is always an <b>uint64_t</b>. The samples are either <b>uint64_t</b>s (<b>ncuplot</b>) or <b>double</b>s (<b>ncdplot</b>). Only a window over the samples is retained at any given time, and this window can only move towards larger values of the independent variable. The window is moved forward whenever an <b>x</b> larger than the current window's maximum is supplied to <b>add_sample</b> or <b>set_sample</b>.</p>
<p><b>add_sample</b> increments the current value corresponding to this <b>x</b> by <b>y</b>. <b>set_sample</b> replaces the current value corresponding to this <b>x</b>.</p>
<p>If <b>rangex</b> is 0, or larger than the bound plane will support, it is capped to the available space. The domain can either be specified as <b>miny</b> and <b>maxy</b>, or domain autodetection can be invoked via setting both to 0. If the domain is specified, samples outside the domain are an error, and do not contribute to the plot. Supplying an <b>x</b> below the current window is an error, and has no effect.</p>
<p>More granular block glyphs means more resolution in your plots, but they can be difficult to differentiate at small text sizes. Octants, sextants, and Braille allow for more resolution on the independent variable. It can be difficult to predict how the Braille glyphs will look in a given font.</p>
<p>The same <b>ncplot_options</b> struct can be used with all ncplot types. The <b>flags</b> field is a bitmask composed of:</p>
<dl> 
<dt>•</dt> 
<dd><b>NCPLOT_OPTION_LABELTICKSD</b>: Label dependent axis ticks</dd> 
<dt>•</dt> 
<dd><b>NCPLOT_OPTION_EXPONENTIALD</b>: Use an exponential dependent axis</dd> 
<dt>•</dt> 
<dd><b>NCPLOT_OPTION_VERTICALI</b>: Vertical independent axis</dd> 
<dt>•</dt> 
<dd><b>NCPLOT_OPTION_NODEGRADE</b>: Fail rather than degrade blitter</dd> 
<dt>•</dt> 
<dd><b>NCPLOT_OPTION_DETECTMAXONLY</b>: Detect only max domain, not min</dd> 
<dt>•</dt> 
<dd><b>NCPLOT_OPTION_PRINTSAMPLE</b>: Print the most recent sample</dd>
</dl>
<p>If <b>NCPLOT_OPTION_LABELTICKSD</b> or <b>NCPLOT_OPTION_PRINTSAMPLE</b> is supplied, the <b>legendstyle</b> field will be used to style the labels. It is otherwise ignored.</p>
<p>The <b>label</b> is printed in the upper left, immediately to the right of the topmost axis tick (if <b>NCPLOT_OPTION_LABELTICKSD</b> was used). The most recent sample is printed opposite from the label along the independent axis (if <b>NCPLOT_OPTION_PRINTSAMPLE</b> was used).</p> <h2>NOTES</h2>
<p><b>NCPLOT_OPTION_VERTICALI</b> is not yet implemented.</p> <h2>RETURN VALUES</h2>
<p><b>create</b> will return an error if <b>miny</b> equals <b>maxy</b>, but they are non-zero. It will also return an error if <b>maxy</b> &lt; <b>miny</b>. An invalid <b>gridtype</b> will result in an error.</p>
<p><b>plane</b> returns the <b>ncplane</b> on which the plot is drawn. It cannot fail.</p> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>notcurses_plane(3)</b>, <b>notcurses_visual(3)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
