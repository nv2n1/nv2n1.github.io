---
title: "notcurses_stats(3)"
name: "notcurses_stats"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_stats/"
description: "notcurses_stats – notcurses runtime statistics"
---

<p>notcurses_stats – notcurses runtime statistics</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;</code></pre><dl> 
 
<dd> <pre>typedef struct ncstats {
  // purely increasing stats
  uint64_t renders;          // successful ncpile_render() runs
  uint64_t writeouts;        // successful ncpile_rasterize() runs
  uint64_t failed_renders;   // aborted renders, should be 0
  uint64_t failed_writeouts; // aborted writes
  uint64_t raster_bytes;     // bytes emitted to ttyfp
  int64_t raster_max_bytes;  // max bytes emitted for a frame
  int64_t raster_min_bytes;  // min bytes emitted for a frame
  uint64_t render_ns;        // nanoseconds spent rendering
  int64_t render_max_ns;     // max ns spent for a frame
  int64_t render_min_ns;     // min ns spent for a frame
  uint64_t raster_ns;        // nanoseconds spent rasterizing
  int64_t raster_max_ns;     // max ns spent in raster for a frame
  int64_t raster_min_ns;     // min ns spent in raster for a frame
  uint64_t writeout_ns;      // ns spent writing frames to terminal
  int64_t writeout_max_ns;   // max ns spent writing out a frame
  int64_t writeout_min_ns;   // min ns spent writing out a frame
  uint64_t cellelisions;     // cells elided entirely
  uint64_t cellemissions;    // cells emitted
  uint64_t fgelisions;       // RGB fg elision count
  uint64_t fgemissions;      // RGB fg emissions
  uint64_t bgelisions;       // RGB bg elision count
  uint64_t bgemissions;      // RGB bg emissions
  uint64_t defaultelisions;  // default color was emitted
  uint64_t defaultemissions; // default color was elided
  uint64_t refreshes;        // refreshes (unoptimized redraws)
  uint64_t sprixelemissions; // sprixel draw count
  uint64_t sprixelelisions;  // sprixel elision count
  uint64_t sprixelbytes;     // sprixel bytes emitted
  uint64_t appsync_updates;  // application-synchronized updates
  uint64_t input_events;     // inputs received or synthesized
  uint64_t input_errors;     // errors processing input
  uint64_t hpa_gratuitous;   // gratuitous HPAs issued
  uint64_t cell_geo_changes; // cell geometry changes (resizes)
  uint64_t pixel_geo_changes;// pixel geometry changes (font resize)
  // current state -- these can decrease
  uint64_t fbbytes;          // bytes devoted to framebuffers
  unsigned planes;           // planes currently in existence
} ncstats;
    </pre> </dd>
</dl><pre><code>ncstats* notcurses_stats_alloc(struct notcurses* nc);
void notcurses_stats(struct notcurses* nc, ncstats* stats);
void notcurses_stats_reset(struct notcurses* nc, ncstats* stats);</code></pre><h2>DESCRIPTION</h2>
<p><b>notcurses_stats_alloc</b> allocates an <b>ncstats</b> object. This should be used rather than allocating the object in client code, to future-proof against the struct being enlarged by later Notcurses versions.</p>
<p><b>notcurses_stats</b> acquires an atomic snapshot of statistics, primarily related to notcurses_render(3). <b>notcurses_stats_reset</b> does the same, but also resets all cumulative stats (immediate stats such as <b>fbbytes</b> are not reset).</p>
<p><b>renders</b> is the number of successful calls to <b>notcurses_render(3)</b> or <b>ncpile_render_to_buffer(3)</b>. <b>failed_renders</b> is the number of unsuccessful calls to these functions. <b>failed_renders</b> should be 0; renders are not expected to fail except under exceptional circumstances. should <b>notcurses_render(3)</b> fail while writing out a frame to the terminal, it counts as a failed render.</p>
<p><b>raster_max_bytes</b> and <b>raster_min_bytes</b> track the maximum and minimum number of bytes used rasterizing a frame. A given state of Notcurses does not correspond to a unique number of bytes; the size is also dependent on the existing terminal state. As a first approximation, the time a terminal takes to ingest and reflect a frame is dependent on the size of the rasterized frame.</p>
<p><b>render_ns</b>, <b>render_max_ns</b>, and <b>render_min_ns</b> track the total amount of time spent rendering frames in nanoseconds. Rendering takes place in <b>ncpile_render</b> (called by <b>notcurses_render(3)</b> and <b>ncpile_render_to_buffer</b>). This step is independent of the terminal.</p>
<p><b>raster_ns</b>, <b>raster_max_ns</b>, and <b>raster_min_ns</b> track the total amount of time spent rasterizing frames in nanoseconds. Rasterizing takes place in <b>ncpile_raster</b> (called by <b>notcurses_raster(3)</b> and <b>ncpile_render_to_buffer</b>). This step depends on the terminal definitions. The same frame might not rasterize to the same bytes for different terminals.</p>
<p><b>writeout_ns</b>, <b>writeout_max_ns</b>, and <b>writeout_min_ns</b> track the total amount of time spent writing frames to the terminal. This takes place in <b>ncpile_rasterize</b> (called by <b>notcurses_render(3)</b>).</p>
<p><b>cellemissions</b> reflects the number of EGCs written to the terminal. <b>cellelisions</b> reflects the number of cells which were not written, due to damage detection.</p>
<p><b>refreshes</b> is the number of times <b>notcurses_refresh</b> has been successfully executed.</p>
<p><b>fbbytes</b> is the total number of bytes devoted to framebuffers throughout the <b>struct notcurses</b> context. <b>planes</b> is the number of planes in the context. Neither of these stats can reach 0, due to the mandatory standard plane.</p>
<p><b>sprixelemissions</b> is the number of sprixel draws. <b>sprixelelisions</b> is the number of times a sprixel was elided--essentially, the number of times a sprixel appeared in a rendered frame without freshly drawing it. <b>sprixelbytes</b> is the number of bytes used for sprixel drawing. It does not include move/delete operations, nor glyphs used to erase sprixels.</p>
<p><b>input_errors</b> is the number of errors while processing input, e.g. malformed control sequences or invalid UTF-8 (see <b><a href="/docs/linux/man/7-utf8/">utf8</a>(7)</b>).</p>
<p><b>hpa_gratuitous</b> is the number of <b>hpa</b> (horizontal position absolute, see <b><a href="/docs/linux/man/5-terminfo/">terminfo</a>(5)</b>) control sequences issued where not strictly necessary. This is done to cope with fundamental ambiguities regarding glyph width. It is not generally possible to know how wide a glyph will be rendered on a given combination of font, font rendering engine, and terminal. Indeed, it is not even generally possible to know how many glyphs will result from a sequence of EGCs. As a result, Notcurses sometimes issues &quot;gratuitous&quot; <b>hpa</b> controls.</p>
<p><b>cell_geo_changes</b> is the number of changes to the visible area's cell geometry. The cell geometry changes whenever the visible area is resized without a corresponding cell-pixel geometry change. <b>pixel_geo_changes</b> is the number of changes to cells' pixel geometry (i.e. the height and width of each cell), and changes whenever the font size changes. Both can change at the same time if e.g. a terminal undergoes a font size change without changing its total size.</p> <h2>NOTES</h2>
<p>Unsuccessful render operations do not contribute to the render timing stats.</p>
<p>Linux framebuffer bitmaps are not written through the terminal device, but instead directly into the memory-mapped framebuffer (see <b><a href="/docs/linux/man/2-mmap/">mmap</a>(2)</b>). Bytes used for framebuffer graphics are thus independent of bytes written to the terminal. This explains why <b>sprixelbytes</b> may be surprising given the value of <b>raster_bytes</b>.</p> <h2>RETURN VALUES</h2>
<p>Neither <b>notcurses_stats</b> nor <b>notcurses_stats_reset</b> can fail. Neither returns any value. <b>notcurses_stats_alloc</b> returns a valid <b>ncstats</b> object on success, or <b>NULL</b> on allocation failure.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mmap/">mmap</a>(2)</b>, <b>notcurses(3)</b>, <b>notcurses_render(3)</b>, <b><a href="/docs/linux/man/5-terminfo/">terminfo</a>(5)</b>, <b><a href="/docs/linux/man/7-utf8/">utf8</a>(7)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
