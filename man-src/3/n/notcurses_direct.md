---
title: "notcurses_direct(3)"
name: "notcurses_direct"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_direct/"
description: "notcurses_direct – the Direct Mode API"
---

<p>notcurses_direct – the Direct Mode API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;notcurses/direct.h&gt;
#define NCDIRECT_OPTION_INHIBIT_SETLOCALE   0x0001ull
#define NCDIRECT_OPTION_INHIBIT_CBREAK      0x0002ull
#define NCDIRECT_OPTION_NO_QUIT_SIGHANDLERS 0x0008ull
#define NCDIRECT_OPTION_VERBOSE             0x0010ull
#define NCDIRECT_OPTION_VERY_VERBOSE        0x0020ull
    </pre> </dd>
</dl><pre><code>struct ncdirect* ncdirect_init(const char* termtype, FILE* fp, uint64_t flags);
unsigned ncdirect_palette_size(const struct ncdirect* nc);
int ncdirect_set_bg_rgb8(struct ncdirect* nc, unsigned r, unsigned g, unsigned b);
int ncdirect_set_fg_rgb8(struct ncdirect* nc, unsigned r, unsigned g, unsigned b);
int ncdirect_set_fg_rgb(struct ncdirect* nc, unsigned rgb);
int ncdirect_set_bg_rgb(struct ncdirect* nc, unsigned rgb);
int ncdirect_set_fg_default(struct ncdirect* nc);
int ncdirect_set_bg_default(struct ncdirect* nc);
int ncdirect_set_fg_palindex(struct ncdirect* nc, int pidx);
int ncdirect_set_bg_palindex(struct ncdirect* nc, int pidx);
unsigned ncdirect_dim_x(const struct ncdirect* nc);
unsigned ncdirect_dim_y(const struct ncdirect* nc);
unsigned ncdirect_supported_styles(const struct ncdirect* nc);
int ncdirect_styles_set(struct ncdirect* n, unsigned stylebits);
int ncdirect_styles_on(struct ncdirect* n, unsigned stylebits);
int ncdirect_styles_off(struct ncdirect* n, unsigned stylebits);
unsigned ncdirect_styles(struct ncdirect* n);
int ncdirect_clear(struct ncdirect* nc)
int ncdirect_stop(struct ncdirect* nc);
int ncdirect_cursor_move_yx(struct ncdirect* n, int y, int x);
int ncdirect_cursor_yx(struct ncdirect* n, unsigned* y, unsigned* x);
int ncdirect_cursor_enable(struct ncdirect* nc);
int ncdirect_cursor_disable(struct ncdirect* nc);
int ncdirect_cursor_up(struct ncdirect* nc, int num);
int ncdirect_cursor_left(struct ncdirect* nc, int num);
int ncdirect_cursor_right(struct ncdirect* nc, int num);
int ncdirect_cursor_down(struct ncdirect* nc, int num);
int ncdirect_putstr(struct ncdirect* nc, uint64_t channels, const char* utf8);
int ncdirect_putegc(struct ncdirect* nc, uint64_t channels, const char* utf8, int* sbytes);
int ncdirect_printf_aligned(struct ncdirect* n, int y, ncalign_e align, const char* fmt, ...);
const char* ncdirect_detected_terminal(const struct ncdirect* n);
int ncdirect_hline_interp(struct ncdirect* n, const char* egc, unsigned len, uint64_t h1, uint64_t h2);
int ncdirect_vline_interp(struct ncdirect* n, const char* egc, unsigned len, uint64_t h1, uint64_t h2);
int ncdirect_box(struct ncdirect* n, uint64_t ul, uint64_t ur, uint64_t ll, uint64_t lr, const wchar_t* wchars, int ylen, int xlen, unsigned ctlword);
int ncdirect_rounded_box(struct ncdirect* n, uint64_t ul, uint64_t ur, uint64_t ll, uint64_t lr, int ylen, int xlen, unsigned ctlword);
int ncdirect_double_box(struct ncdirect* n, uint64_t ul, uint64_t ur, uint64_t ll, uint64_t lr, int ylen, int xlen, unsigned ctlword);
ncdirectv* ncdirect_render_frame(struct ncdirect* n, const char* filename, ncblitter_e blitter, ncscale_e scale, int maxy, int maxx);
char* ncdirect_readline(struct ncdirect* n, const char* prompt);
bool ncdirect_cantruecolor(const struct ncdirect* nc);
bool ncdirect_canchangecolor(const struct ncdirect* nc);
bool ncdirect_canfade(const struct ncdirect* nc);
bool ncdirect_canopen_images(const struct ncdirect* nc);
bool ncdirect_canopen_videos(const struct ncdirect* nc);
bool ncdirect_canutf8(const struct ncdirect* nc);
int ncdirect_check_pixel_support(const struct ncdirect* nc);
bool ncdirect_canhalfblock(const struct ncdirect* nc);
bool ncdirect_canquadrant(const struct ncdirect* nc);
bool ncdirect_cansextant(const struct ncdirect* nc);
bool ncdirect_canoctant(const struct ncdirect* nc);
bool ncdirect_canbraille(const struct ncdirect* nc);
bool ncdirect_canget_cursor(const struct ncdirect* nc);
uint32_t ncdirect_get(struct ncdirect* n, const struct timespec* absdl, ncinput* ni);</code></pre><dl> 
 
<dd> <pre>typedef struct ncvgeom {
  int pixy, pixx;     // true pixel geometry of ncvisual data
  int cdimy, cdimx;   // terminal cell geometry when this was calculated
  int rpixy, rpixx;   // rendered pixel geometry
  int rcelly, rcellx; // rendered cell geometry
  int scaley, scalex; // pixels per filled cell
  // only defined for NCBLIT_PIXEL
  int maxpixely, maxpixelx;
} ncvgeom;
    </pre> </dd>
</dl><pre><code>int ncdirect_render_image(struct ncdirect* n, const char* filename, ncblitter_e blitter, ncscale_e scale);
int ncdirect_raster_frame(struct ncdirect* n, ncdirectv* ncdv, ncalign_e align);
int ncdirect_stream(struct ncdirect* n, const char* filename, ncstreamcb streamer, struct ncvisual_options* vopts, void* curry);
int ncdirect_raster_frame(struct ncdirect* n, ncdirectv* ncdv, ncalign_e align);</code></pre><p>struct ncdirectf* ncdirectf_from_file(struct ncdirect* n, const char* filename);*</p><pre><code>void ncdirectf_free(struct ncdirectf* frame);
ncdirectv* ncdirectf_render(struct ncdirect* n, struct ncdirectf* frame, const struct ncvisual_options vopts);
int ncdirectf_geom(struct ncdirect* n, struct ncdirectf* frame, const struct ncvisual_options vopts, ncvgeom* geom);</code></pre><h2>DESCRIPTION</h2>
<p><b>ncdirect_init</b> prepares the <b>FILE</b> provided as <b>fp</b> for colorizing and styling. On success, a pointer to a valid <b>struct ncdirect</b> is returned. <b>NULL</b> is returned on failure. Before the process exits, <b>ncdirect_stop</b> should be called to reset the terminal and free up resources. <b>ncdirect_init</b> places the terminal into &quot;cbreak&quot; (also known as &quot;rare&quot;) mode, disabling line-buffering and echo of input. <b>ncdirect_stop</b> restores the terminal state as it was when the corresponding <b>ncdirect_init</b> call was made. A process can have only one context active at once.</p>
<p>The following flags are defined:</p>
<dl> 
<dt>•</dt> 
<dd><b>NCDIRECT_OPTION_INHIBIT_SETLOCALE</b>: Unless this flag is set, <b>ncdirect_init</b> will call <b>setlocale(LC_ALL, NULL)</b>. If the result is either &quot;<b>C</b>&quot; or &quot;<b>POSIX</b>&quot;, it will print a diagnostic to <b>stderr</b>, and then call <b>setlocale(LC_ALL, &quot;&quot;).</b> This will attempt to set the locale based off the <b>LANG</b> environment variable. Your program should call <b><a href="/docs/linux/man/3-setlocale/">setlocale</a>(3)</b> itself, usually as one of the first lines.</dd> 
<dt>•</dt> 
<dd><b>NCDIRECT_OPTION_INHIBIT_CBREAK</b>: Unless this flag is set, <b>ncdirect_init</b> will place the terminal into cbreak mode (i.e. disabling echo and line buffering; see <b><a href="/docs/linux/man/3-tcgetattr/">tcgetattr</a>(3)</b>).</dd> 
<dt>•</dt> 
<dd><b>NCDIRECT_OPTION_DRAIN_INPUT</b>: Standard input may be freely discarded. If you do not intend to process input, pass this flag. Otherwise, input can buffer up, eventually preventing Notcurses from processing terminal messages. It will furthermore avoid wasting time processing useless input.</dd> 
<dt>•</dt> 
<dd><b>NCDIRECT_OPTION_NO_QUIT_SIGHANDLERS</b>: A signal handler will usually be installed for <b>SIGABRT</b>, <b>SIGBUS</b>, <b>SIGFPE</b>, <b>SIGILL</b>, <b>SIGINT</b>, <b>SIGQUIT</b>, <b>SIGSEGV</b>, and <b>SIGTERM</b>, cleaning up the terminal on such exceptions. With this flag, the handler will not be installed.</dd> 
<dt>•</dt> 
<dd><b>NCDIRECT_OPTION_VERBOSE</b>: Enable diagnostics to <b>stderr</b> at the level of <b>NCLOGLEVEL_WARNING</b>.</dd> 
<dt>•</dt> 
<dd><b>NCDIRECT_OPTION_VERY_VERBOSE</b>: Enable all diagnostics (equivalent to <b>NCLOGLEVEL_TRACE</b>). Implies <b>NCDIRECT_OPTION_VERBOSE</b>.</dd>
</dl>
<p>The loglevel can also be set externally using the <b>NOTCURSES_LOGLEVEL</b> environment variable. See <b>notcurses_init(3)</b> for more information.</p>
<p>An appropriate <b><a href="/docs/linux/man/5-terminfo/">terminfo</a>(5)</b> entry must exist for the terminal. This entry is usually selected using the value of the <b>TERM</b> environment variable (see <b><a href="/docs/linux/man/3-getenv/">getenv</a>(3)</b>), but a non-<b>NULL</b> value for <b>termtype</b> will override this. An invalid terminfo specification can lead to reduced performance, reduced display capabilities, and/or display errors. notcurses natively targets 24bpp/8bpc RGB color, and it is thus desirable to use a terminal with the <b>rgb</b> capability (e.g. xterm's <b>xterm-direct</b>).</p>
<p><b>ncdirect_dim_x</b> returns the current number of columns, and <b>ncdirect_dim_y</b> the current number of rows.</p>
<p><b>ncdirect_clear</b> clears the screen using a control code if one exists in terminfo. Otherwise, it prints successive newlines to scroll everything off.</p>
<p><b>ncdirect_cursor_move_yx</b> moves the cursor to the specified coordinate. -1 can be specified for either <b>y</b> or <b>x</b> to leave that axis unchanged.</p>
<p><b>ncdirect_enable_cursor</b> and <b>ncdirect_disable_cursor</b> always flush the output stream, taking effect immediately.</p>
<p><b>ncdirect_cursor_up</b> and friends all move relative to the current position. Attempting to e.g. move up while on the top row will return 0, but have no effect.</p>
<p><b>ncdirect_readline</b> reads a (heap-allocated) line of arbitrary length, supporting some libreadline-style line-editing controls. <b>NCDIRECT_OPTION_INHIBIT_CBREAK</b> should not be used if you intend to use <b>ncdirect_readline</b>; if used, line-editing keybindings cannot be implemented. Input will be echoed whether this option is used or not.</p>
<p><b>ncdirect_check_pixel_support</b> must be called (and successfully return) before <b>NCBLIT_PIXEL</b> can be used to render images; see <b>notcurses_visual(3)</b> for more details.</p>
<p>When rendering an image, <b></b><b><i>maxy</i></b><b></b> and <b></b><b><i>maxx</i></b><b></b> specify a maximum number of (cell) rows and columns to use, respectively. Passing 0 means &quot;use as much space as is necessary&quot;. It is an error to pass a negative number for either.</p> <h2>RETURN VALUES</h2>
<p><b>ncdirect_init</b> returns <b>NULL</b> on failure. Otherwise, the return value points to a valid <b>struct ncdirect</b>, which can be used until it is provided to <b>ncdirect_stop</b>.</p>
<p><b>ncdirect_printf_aligned</b> returns the number of bytes written on success. On failure, it returns some negative number.</p>
<p><b>ncdirect_putstr</b> returns a nonnegative number on success, and <b>EOF</b> on failure.</p>
<p><b>ncdirect_putegc</b> returns the number of columns consumed on success, or -1 on failure. If <b></b><b><i>sbytes</i></b><b></b> is not <b>NULL</b>, the number of bytes consumed will be written to it.</p>
<p><b>ncdirect_check_pixel_support</b> returns -1 on error, 0 if there is no pixel support, and 1 if pixel support is successfully detected.</p>
<p><b>ncdirect_styles</b> returns the current styling, a bitmask over the various <b>NCSTYLE_</b> constants.</p>
<p>All other functions return 0 on success, and non-zero on error.</p> <h2>NOTES</h2>
<p>You are recommended to accept <b>-v</b> and <b>-vv</b> as command-line options, mapping them to <b>NCDIRECT_OPTION_VERBOSE</b> and <b>NCDIRECT_OPTION_VERY_VERBOSE</b> respectively.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getenv/">getenv</a>(3)</b>, <b>notcurses(3)</b>, <b>notcurses_init(3)</b>, <b>notcurses_plane(3)</b>, <b>notcurses_visual(3)</b>, <b><a href="/docs/linux/man/5-terminfo/">terminfo</a>(5)</b>, <b><a href="/docs/linux/man/3-termios/">termios</a>(3)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
