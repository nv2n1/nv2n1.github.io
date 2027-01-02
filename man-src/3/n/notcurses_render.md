---
title: "notcurses_render(3)"
name: "notcurses_render"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_render/"
description: "notcurses_render – sync the physical display to a virtual pile"
---

<p>notcurses_render – sync the physical display to a virtual pile</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;
int ncpile_render(struct ncplane* n);
int ncpile_rasterize(struct ncplane* n);
int notcurses_render(struct notcurses* nc);
char* notcurses_at_yx(struct notcurses* nc, unsigned yoff, unsigned xoff, uint16_t* styles, uint64_t* channels);
int ncpile_render_to_file(struct ncplane* p, FILE* fp);
int ncpile_render_to_buffer(struct ncplane* p, char** buf, size_t* buflen);</code></pre><h2>DESCRIPTION</h2>
<p>Rendering reduces a pile of <b>ncplane</b>s to a single plane, proceeding from the top to the bottom along a pile's z-axis. The result is a matrix of <b>nccell</b>s (see <b>notcurses_cell</b>). Rasterizing takes this matrix, together with the current state of the visual area, and produces a stream of optimized control sequences and EGCs for the terminal. By writing this stream to the terminal, the physical display is synced to some pile's planes.</p>
<p><b>ncpile_render</b> performs the first of these tasks for the pile of which <b>n</b> is a part. The output is maintained internally; calling <b>ncpile_render</b> again on the same pile will replace this state with a fresh render. Multiple piles can be concurrently rendered. <b>ncpile_rasterize</b> performs rasterization, and writes the result to the terminal. It is a blocking call, and only one rasterization operation may proceed at a time. <b>notcurses_render</b> calls <b>ncpile_render</b> and <b>ncpile_rasterize</b> on the standard plane, for backwards compatibility. It is an exclusive blocking call.</p>
<p>It is necessary to call <b>ncpile_rasterize</b> or <b>notcurses_render</b> to generate any visible output; the various notcurses_output(3) calls only draw to the virtual ncplanes. Most of the notcurses statistics are updated as a result of a render (see <b>notcurses_stats(3)</b>), and screen geometry is refreshed (similarly to <b>notcurses_refresh(3)</b>) <i>following</i> the render.</p>
<p>While <b>notcurses_render</b> is called, you <b>must not call any</b> <b>other functions modifying the same pile</b>. Other piles may be freely accessed and modified. The pile being rendered may be accessed, but not modified.</p>
<p><b>ncpile_render_to_buffer</b> performs the render and raster processes of <b>ncpile_render</b> and <b>ncpile_rasterize</b>, but does not write the resulting buffer to the terminal. The user is responsible for writing the buffer to the terminal in its entirety. If there is an error, subsequent frames will be out of sync, and <b>notcurses_refresh(3)</b> must be called.</p>
<p>A render operation consists of two logical phases: generation of the rendered scene, and blitting this scene to the terminal (these two phases might actually be interleaved, streaming the output as it is rendered). Frame generation requires determining an extended grapheme cluster, foreground color, background color, and style for each cell of the physical terminal. Writing the scene requires synthesizing a set of UTF-8-encoded characters and escape codes appropriate for the terminal (relying on <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5)), and writing this sequence to the output <b>FILE</b>.</p>
<p>Each cell can be rendered in isolation, though synthesis of the stream carries dependencies between cells.</p> <h3>Cell rendering algorithm</h3>
<p>Recall that there is a total ordering on the N ncplanes, and that the standard plane always exists, with geometry equal to the physical screen. Each cell of the physical screen is thus intersected by some totally ordered subset of planes <b>P0</b>, <b>P1</b>...<b>Pi</b>, where 0 &lt; <b>i</b> ≤ <b>N</b>. At each cell, rendering starts at the topmost intersecting plane <b>P0</b>. The algorithm descends until either:</p>
<dl> 
<dt>•</dt> 
<dd>it has locked in an extended grapheme cluster, and fore/background colors, or</dd> 
<dt>•</dt> 
<dd>all <b>i</b> planes have been examined</dd>
</dl>
<p>At each plane <b>P</b>, we consider a cell <b>C</b>. This cell is the intersecting cell, unless that cell has no EGC. In that case, <b>C</b> is the plane's default cell.</p>
<dl> 
<dt>•</dt> 
<dd>If we have not yet determined an EGC, and <b>C</b> has a non-zero EGC, use the EGC and style of <b>C</b>.</dd> 
<dt>•</dt> 
<dd>If we have not yet locked in a foreground color, and <b>C</b> is not foreground-transparent, use the foreground color of <b>C</b> (see BUGS below). If <b>C</b> is <b>NCALPHA_OPAQUE</b>, lock the color in.</dd> 
<dt>•</dt> 
<dd>If we have not yet locked in a background color, and <b>C</b> is not background-transparent, use the background color of <b>C</b> (see BUGS below). If <b>C</b> is <b>NCALPHA_OPAQUE</b>, lock the color in.</dd>
</dl>
<p>If the algorithm concludes without an EGC, the cell is rendered with no glyph and a default background. If the algorithm concludes without a color locked in, the color as computed thus far is used.</p>
<p><b>notcurses_at_yx</b> retrieves a cell <i>as rendered</i>. The EGC in that cell is copied and returned; it must be <b><a href="/docs/linux/man/3-free/">free</a>(3)</b>d by the caller. If the cell is a secondary column of a wide glyph, the glyph is still returned.</p> <h2>RETURN VALUES</h2>
<p>On success, 0 is returned. On failure, a non-zero value is returned. A success will result in the <b>renders</b> stat being increased by 1. A failure will result in the <b>failed_renders</b> stat being increased by 1.</p>
<p><b>notcurses_at_yx</b> returns a heap-allocated copy of the cell's EGC on success, and <b>NULL</b> on failure.</p> <h2>BUGS</h2>
<p>In addition to the RGB colors, it is possible to use the &quot;default foreground color&quot; and &quot;default background color&quot; inherited from the terminal. Since notcurses doesn't know what these colors are, they are not considered for purposes of color blending.</p> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>notcurses_cell(3)</b>, <b>notcurses_input(3)</b>, <b>notcurses_output(3)</b>, <b>notcurses_plane(3)</b>, <b>notcurses_refresh(3)</b>, <b>notcurses_stats(3)</b>, <b>notcurses_visual(3)</b>, <b><a href="/docs/linux/man/4-console_codes/">console_codes</a>(4)</b>, <b><a href="/docs/linux/man/7-utf-8/">utf-8</a>(7)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
