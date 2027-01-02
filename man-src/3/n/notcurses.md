---
title: "notcurses(3)"
name: "notcurses"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses/"
description: "notcurses – TUI library for modern terminal emulators"
---

<p>notcurses – TUI library for modern terminal emulators</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt; or #include &lt;notcurses/notcurses-core.h&gt;</code></pre><p>-lnotcurses-core -lnotcurses or -lnotcurses-core</p><h2>DESCRIPTION</h2>
<p>Notcurses builds atop the <b><a href="/docs/linux/man/5-terminfo/">terminfo</a>(5)</b> abstraction layer to provide reasonably portable vivid character displays. It is an intellectual descendant of <b>ncurses(3NCURSES)</b>, but goes beyond that library (and the X/Open Curses API it implements).</p>
<p>A program wishing to use Notcurses will need to link it, ideally using the output of <b>pkg-config --libs notcurses</b> (see <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a>(1)</b>). It is advised to compile with the output of <b>pkg-config --cflags</b> <b>notcurses</b>. If using CMake, a support file is provided, and can be accessed as <b>Notcurses</b> (see <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b>). If multimedia capabilities are not needed, it is possible to link against a minimal Notcurses using <b>pkg-config --libs</b> <b>notcurses-core</b>.</p>
<p><b>notcurses_init(3)</b> can then be used to initialize a Notcurses instance for a given <b>FILE</b>* (usually <b>stdout</b>, usually attached to a terminal).</p> <h3>The alternate screen</h3>
<p>Many terminals provide an &quot;alternate screen&quot; with its own contents, no scrollback buffer, and no scrolling. Entering the alternate screen replaces the current visible contents wholesale, as does returning to the regular screen. Notcurses refers to the alternate screen's semantics as &quot;TUI mode&quot;, and the regular screen's semantics as &quot;CLI mode&quot;. It is possible to swap between the two modes at runtime using <b>notcurses_leave_alternate_screen(3)</b> and <b>notcurses_enter_alternate_screen(3)</b>. Notcurses will enter TUI mode by default on startup; to prevent this, use <b>NCOPTION_NO_ALTERNATE_SCREEN</b> as described in <b>notcurses_init(3)</b>. On program exit, Notcurses will always return to the regular screen, independent of the screen being used on program start.</p> <h3>Construction</h3>
<p>Before calling into Notcurses—and usually as one of the first calls of the program—be sure to call <b>setlocale</b> with an appropriate UTF-8 <b>LC_ALL</b> locale. It is usually appropriate to use <b>setlocale(LC_ALL,</b> <b>&quot;&quot;)</b>, relying on the user to properly set the <b>LANG</b> environment variable. Notcurses will refuse to start if <b><a href="/docs/linux/man/3-nl_langinfo/">nl_langinfo</a>(3)</b> doesn't indicate UTF-8 or ANSI_X3.4-1968 (aka US-ASCII). Be aware that capabilities are substantially reduced in ASCII.</p>
<p><b>notcurses_init(3)</b> accepts a <b>struct notcurses_options</b> allowing fine-grained control of Notcurses behavior, including signal handlers, alternative screens, and overriding the TERM environment variable. A <b>terminfo</b> entry appropriate for the actual terminal must be available.</p>
<p><b>ncdirect_init(3)</b> makes available a restricted subset of Notcurses functionality. This subset is intended to be interleaved with user-generated output, and is limited to coloring and styling. Direct mode is documented in <b>notcurses_direct(3)</b>.</p>
<p>Only one context can be active in a process at a time, whether direct mode (<b>struct ncdirect</b>) or rendered mode (<b>struct</b> <b>notcurses</b>).</p> <h3>Output</h3>
<p>All output is performed on <b>struct ncplane</b>s (see Ncplanes below). Output is not visible until explicitly rendered via <b>notcurses_render(3)</b>. Information on drawing functions is available at <b>notcurses_output(3)</b>.</p> <h3>Input</h3>
<p>Notcurses supports input from keyboards (via <b>stdin</b>) and pointing devices (via a broker such as GPM, X, or Wayland). Input is delivered as 32-bit Unicode code points. Synthesized events such as mouse button presses and arrow keys are mapped into Unicode's <a href="https://unicode.org/charts/PDF/U100000.pdf">Supplementary Private Use Area-B</a>. Information on input is available at <b>notcurses_input(3)</b>. The included tool <b>notcurses-input(1)</b> can be used to test input decoding.</p> <h3>Ncpiles</h3>
<p>A given <b>notcurses</b> context is made up of one or more piles. Piles provide distinct rendering contexts: a thread can be rendering or mutating one pile, while another thread concurrently renders or mutates another pile. A pile is made up of planes, totally ordered on a z-axis. In addition to the z-ordering, the planes of a pile are bound in a forest (a set of directed, acyclic graphs). Those planes which are not bound to some other plane constitute the root planes of a pile. A pile is destroyed when all its planes are destroyed, or moved to other piles. Since the standard plane (see below) always exists, and cannot be moved to another pile, one pile always exists, known as the standard pile.</p>
<p>Note that rasterizing a pile will replace all content within its margins.</p>
<p>For more information, see <b>notcurses_pile(3)</b>.</p> <h3>Ncplanes</h3>
<p>Following initialization, a single ncplane exists, the &quot;standard plane&quot; (see <b>notcurses_stdplane(3)</b>). This plane cannot be destroyed nor manually resized, and is always exactly as large as the screen (if run without a TTY, the &quot;screen&quot; is assumed to be 80x24 cells). Further ncplanes can be created with <b>ncplane_create(3)</b>. A total z-ordering always exists on the set of ncplanes, and new ncplanes are placed at the top of the z-buffer. Ncplanes can be larger, smaller, or the same size as the physical screen, and can be placed anywhere relative to it (including entirely off-screen). Ncplanes are made up of <b>nccell</b>s (see NcCells below). Information on ncplanes is available at <b>notcurses_plane(3)</b>.</p> <h3>NcCells</h3>
<p><b>nccell</b>s make up the framebuffers backing each ncplane, one cell per coordinate, one extended grapheme cluster (see <b><a href="/docs/linux/man/7-unicode/">unicode</a>(7)</b>) per cell. An <b>nccell</b> consists of a gcluster (either a directly-encoded 7-bit ASCII character (see <b><a href="/docs/linux/man/7-ascii/">ascii</a>(7)</b>), or a 25-bit index into the ncplane's egcpool), a set of attributes, and two channels (one for the foreground, and one for the background—see <b>notcurses_channels(3)</b>). Information on cells is available at <b>notcurses_cell(3)</b>.</p>
<p>It is not usually necessary for users to interact directly with <b>nccell</b>s. They are typically encountered when retrieving data from ncplanes or the rendered scene (see e.g. <b>ncplane_at_yx(3)</b>), or to achieve peak performance when a particular EGC is heavily reused within a plane.</p> <h3>Visuals</h3>
<p>Bitmaps can be loaded from disk or memory, or even synthesized from the content of existing planes. These are stored in <b>ncvisual</b> objects, described in <b>notcurses_visual(3)</b>. Visuals can be rendered to arbitrarily many planes using a variety of blitters, varying in their aspect ratios and resolution. If the terminal supports a pixel protocol such as Sixel or Kitty, it is possible to render bitmaps at the pixel level (as opposed to the cell level, using geometric glyphs). Otherwise, various Unicode-based blitters are available to render bitmaps in the text paradigm.</p> <h3>Widgets</h3>
<p>A few high-level widgets are included, all built atop ncplanes:</p>
<dl> 
<dt>•</dt> 
<dd><b>notcurses_fds(3)</b> for dumping file descriptors/subprocesses to a plane</dd> 
<dt>•</dt> 
<dd><b>notcurses_menu(3)</b> for menu bars at the top or bottom of the screen</dd> 
<dt>•</dt> 
<dd><b>notcurses_multiselector(3)</b> for selecting one or more items from a set</dd> 
<dt>•</dt> 
<dd><b>notcurses_plot(3)</b> for drawing histograms and lineplots</dd> 
<dt>•</dt> 
<dd><b>notcurses_progbar(3)</b> for drawing progress bars</dd> 
<dt>•</dt> 
<dd><b>notcurses_reader(3)</b> for free-form input data</dd> 
<dt>•</dt> 
<dd><b>notcurses_reel(3)</b> for hierarchal display of block-based data</dd> 
<dt>•</dt> 
<dd><b>notcurses_tabbed(3)</b> for tabbed interfaces</dd> 
<dt>•</dt> 
<dd><b>notcurses_selector(3)</b> for selecting one item from a set</dd> 
<dt>•</dt> 
<dd><b>notcurses_tree(3)</b> for hierarchal display of line-based data</dd>
</dl> <h3>Threads</h3>
<p>Notcurses explicitly supports use in multithreaded environments, but it does not itself perform any locking.</p>
<dl> 
<dt>•</dt> 
<dd>Only one pile's rendered frame can be rasterized at a time, and it is <b>not</b> safe to concurrently render that pile. It is safe to rasterize a frame while rendering some other pile.</dd> 
<dt>•</dt> 
<dd>It is otherwise always safe to operate concurrently on distinct piles.</dd> 
<dt>•</dt> 
<dd>It is not safe to render a pile while concurrently modifying that pile.</dd> 
<dt>•</dt> 
<dd>It is safe to output to multiple distinct ncplanes at the same time, even within the same pile.</dd> 
<dt>•</dt> 
<dd>It is safe to output to ncplanes while adding or deleting some other ncplane.</dd> 
<dt>•</dt> 
<dd>It is <b>not</b> safe for multiple threads to output to the same ncplane.</dd> 
<dt>•</dt> 
<dd>It is <b>not</b> safe to add, delete, or reorder ncplanes within a single pile from multiple threads.</dd>
</dl>
<p>Only one thread may call <b>notcurses_get(3)</b> or any other input-related thread at a time, but it <b>is</b> safe to call for input while another thread renders.</p>
<p>Since multiple threads can concurrently manipulate distinct ncplanes, peak performance might require dividing the screen into several planes, and manipulating them from multiple threads.</p> <h3>Destruction</h3>
<p>Before exiting, <b>notcurses_stop(3)</b> should be called. In addition to freeing up resources, this is necessary to restore the terminal to a state useful for the shell. By default, <b>notcurses_init(3)</b> installs signal handlers to catch all signals which would normally terminate the process. The new handlers will try to call <b>notcurses_stop(3)</b>, and then propagate the received signal to the previous action.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The <b>TERM</b> environment variable ought be correctly defined. It will be used to index into the <b><a href="/docs/linux/man/5-terminfo/">terminfo</a>(5)</b> database by way of <b>setupterm(3NCURSES)</b>. Notcurses will additionally use <b>TERM_PROGRAM</b> to distinguish certain terminals.</p>
<p>If the <b>COLORTERM</b> environment variable is defined as &quot;<b>24bit</b>&quot; or &quot;<b>truecolor</b>&quot;, Notcurses will assume the terminal capable of 24-bit RGB color, even in the absence of &quot;<b>RGB</b>&quot; or &quot;<b>Tc</b>&quot; capabilities in terminfo.</p>
<p>If the <b>NOTCURSES_LOGLEVEL</b> environment variable is defined as a number between -1 and 8, inclusive, that will override any logging level specified in the <b>struct notcurses_options</b> provided to <b>notcurses_init(3)</b>.</p>
<p>The <b>LOGNAME</b> environment variable, if defined, will be used for <b>notcurses_accountname(3)</b>.</p> <h2>NOTES</h2>
<p>When using the C++ wrappers, <b>NCPP_EXCEPTIONS_PLEASE</b> can be defined in order to turn most error returns into exceptions.</p> <h2>SEE ALSO</h2>
<p><b>ncurses(3NCURSES)</b>, <b>notcurses-demo(1)</b>, <b>notcurses-input(1)</b>, <b>notcurses_capabilities(3)</b>, <b>notcurses_cell(3)</b>, <b>notcurses_channels(3)</b>, <b>notcurses_direct(3)</b>, <b>notcurses_fade(3)</b>, <b>notcurses_fds(3)</b>, <b>notcurses_init(3)</b>, <b>notcurses_input(3)</b>, <b>notcurses_lines(3)</b>, <b>notcurses_menu(3)</b>, <b>notcurses_multiselector(3)</b>, <b>notcurses_output(3)</b>, <b>notcurses_palette(3)</b>, <b>notcurses_pile(3)</b>, <b>notcurses_plane(3)</b>, <b>notcurses_plot(3)</b>, <b>notcurses_progbar(3)</b>, <b>notcurses_reader(3)</b>, <b>notcurses_reel(3)</b>, <b>notcurses_refresh(3)</b>, <b>notcurses_render(3)</b>, <b>notcurses_selector(3)</b>, <b>notcurses_stats(3)</b>, <b>notcurses_stdplane(3)</b>, <b>notcurses_stop(3)</b>, <b>notcurses_tabbed(3)</b>, <b>notcurses_tree(3)</b>, <b>notcurses_visual(3)</b>, <b><a href="/docs/linux/man/5-terminfo/">terminfo</a>(5)</b>, <b><a href="/docs/linux/man/7-ascii/">ascii</a>(7)</b>, <b><a href="/docs/linux/man/7-utf-8/">utf-8</a>(7)</b>, <b><a href="/docs/linux/man/7-unicode/">unicode</a>(7)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
