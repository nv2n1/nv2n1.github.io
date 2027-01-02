---
title: "notcurses_input(3)"
name: "notcurses_input"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_input/"
description: "notcurses_input – input via notcurses"
---

<p>notcurses_input – input via notcurses</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;</code></pre><dl> 
 
<dd> <pre>struct timespec;
struct notcurses;
typedef enum {
  NCTYPE_UNKNOWN,
  NCTYPE_PRESS,
  NCTYPE_REPEAT,
  NCTYPE_RELEASE,
} ncintype_e;
// An input event. Cell coordinates are currently defined only for mouse
// events. It is not guaranteed that we can set the modifiers for a given
// ncinput. We encompass single Unicode codepoints, not complete EGCs.
// FIXME for abi4, combine the bools into |modifiers|
typedef struct ncinput {
  uint32_t id;       // Unicode codepoint or synthesized NCKEY event
  int y, x;          // y/x cell coordinate of event, -1 for undefined
  char utf8[5];      // utf8 representation, if one exists
  // DEPRECATED do not use! going away in 4.0
  bool alt;          // was alt held?
  bool shift;        // was shift held?
  bool ctrl;         // was ctrl held?
  // END DEPRECATION
  ncintype_e evtype;
  unsigned modifiers;// bitmask over NCKEY_MOD_*
  int ypx, xpx;      // pixel offsets within cell, -1 for undefined
  uint32_t eff_text[5];  // Effective utf32 representation, taking 
                     // modifier keys into account. This can be multiple
                     // codepoints. Array is zero-terminated.
} ncinput;
#define NCMICE_NO_EVENTS     0
#define NCMICE_MOVE_EVENT    0x1
#define NCMICE_BUTTON_EVENT  0x2
#define NCMICE_DRAG_EVENT    0x4
#define NCMICE_ALL_EVENTS    0x7
    </pre> </dd>
</dl><pre><code>bool nckey_mouse_p(uint32_t r);
bool ncinput_nomod_p(const ncinput* ni);
uint32_t notcurses_get(struct notcurses* n, const struct timespec* ts, ncinput* ni);
int notcurses_getvec(struct notcurses* n, const struct timespec* ts, ncinput* ni, int vcount);
uint32_t notcurses_get_nblock(struct notcurses* n, ncinput* ni);
uint32_t notcurses_get_blocking(struct notcurses* n, ncinput* ni);
int notcurses_mice_enable(struct notcurses* n, unsigned eventmask);
int notcurses_mice_disable(struct notcurses* n);
int notcurses_inputready_fd(struct notcurses* n);
static inline bool ncinput_equal_p(const ncinput* n1, const ncinput* n2);
int notcurses_linesigs_disable(struct notcurses* n);
int notcurses_linesigs_enable(struct notcurses* n);
bool ncinput_shift_p(const struct ncinput* n);
bool ncinput_ctrl_p(const struct ncinput* n);
bool ncinput_alt_p(const struct ncinput* n);
bool ncinput_meta_p(const struct ncinput* n);
bool ncinput_super_p(const struct ncinput* n);
bool ncinput_hyper_p(const struct ncinput* n);</code></pre><h2>DESCRIPTION</h2>
<p>notcurses supports input from keyboards and mice, and any device that looks like them. Mouse support requires a broker such as GPM, Wayland, or Xorg, and must be explicitly enabled via <b>notcurses_mice_enable</b>. The full 32-bit range of Unicode is supported (see <b><a href="/docs/linux/man/7-unicode/">unicode</a>(7)</b>), with synthesized events mapped above the 1,114,112 codepoints of Unicode 14.0's seventeen Planes. Unicode characters are returned directly as UCS-32, one codepoint at a time. When the input has a UTF8 representation, it is written to <b>utf8</b>; this field is always NUL-terminated.</p>
<p>notcurses takes its keyboard input from <b>stdin</b>, which will be placed into non-blocking mode for the duration of operation. The terminal is put into non-canonical mode (see <b><a href="/docs/linux/man/3-termios/">termios</a>(3)</b>), and thus keys are received without line-buffering. notcurses maintains its own buffer of input characters, which it will attempt to fill whenever it reads.</p>
<p><b>notcurses_get</b> allows a <b>struct timespec</b> to be specified as a timeout. If <b></b><b><i>ts</i></b><b></b> is <b>NULL</b>, <b>notcurses_get</b> will block until it reads input, or is interrupted by a signal. If its values are zeroes, there will be no blocking. Otherwise, <b></b><b><i>ts</i></b><b></b> specifies an absolute deadline (taken against <b>CLOCK_MONOTONIC</b>; see <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a>(2)</b>). On timeout, 0 is returned. Event details will be reported in <b></b><b><i>ni</i></b><b></b>, unless <b></b><b><i>ni</i></b><b></b> is NULL.</p>
<p><b>notcurses_inputready_fd</b> provides a file descriptor suitable for use with I/O multiplexors such as <b><a href="/docs/linux/man/2-poll/">poll</a>(2)</b>. This file descriptor might or might not be the actual input file descriptor. If it readable, <b>notcurses_get</b> can be called without the possibility of blocking.</p>
<p><b>ncinput_equal_p</b> compares two <b>ncinput</b> structs for data equality (i.e. not considering padding), returning <b>true</b> if they represent the same input (though not necessarily the same input event). Note that <b>NCTYPE_UNKNOWN</b> and <b>NCTYPE_PRESS</b> are considered equivalent for the purposes of <b>ncinput_equal_p</b>.</p>
<p><b>notcurses_linesigs_disable</b> disables conversion of inputs <b>INTR</b>, <b>QUIT</b>, <b>SUSP</b>, and <b>DSUSP</b> into <b>SIGINT</b>, <b>SIGQUIT</b>, and <b>SIGTSTP</b>. These conversions are enabled by default. <b>notcurses_linesigs_enable</b> undoes this action, but signals in the interim are permanently lost.</p>
<p><b>ncinput_shift_p</b>, <b>ncinput_ctrl_p</b>, <b>ncinput_alt_p</b>, and <b>ncinput_meta_p</b> test <b></b><b><i>n</i></b><b></b> to see if the relevant modifier is set. This is preferably to directly accessing the struct members.</p> <h3>Mice</h3>
<p>For mouse events, the additional fields <b></b><b><i>y</i></b><b></b>, <b></b><b><i>x</i></b><b></b>, <b></b><b><i>ypx</i></b><b></b>, and <b></b><b><i>xpx</i></b><b></b> are set. These fields are not meaningful for keypress events. Mouse events can be distinguished using the <b>nckey_mouse_p</b> predicate. <b>NCMICE_MOVE_EVENT</b> requests events whenever the mouse moves when no buttons are held down. <b>NCMICE_DRAG_EVENT</b> requests events when the mouse is moving with buttons held down. <b>NCMICE_BUTTON_EVENT</b> requests events then the button state changes. <b>NCMICE_ALL_EVENTS</b> is provided for convenience and future-proofing against API (though not ABI) changes.</p> <h3>Synthesized keypresses</h3>
<p>Many keys do not have a Unicode representation, let alone ASCII. Examples include the modifier keys (Alt, Meta, etc.), the &quot;function&quot; keys, and the arrow keys on the numeric keypad. The special keys available to the terminal are defined in the <b><a href="/docs/linux/man/5-terminfo/">terminfo</a>(5)</b> entry, which notcurses loads on startup. Upon receiving an escape code matching a terminfo input capability, notcurses synthesizes a special value. An escape sequence must arrive in its entirety to notcurses; running out of input in the middle of an escape sequence will see it rejected. Likewise, any error while handling an escape sequence will see the lex aborted, and the sequence thus far played back as independent literal keystrokes.</p>
<p>The full list of synthesized keys (there are well over one hundred) can be found in <b>&lt;notcurses/notcurses.h&gt;</b>. For more details, consult <b><a href="/docs/linux/man/5-terminfo/">terminfo</a>(5)</b>.</p> <h3><b>NCKEY_RESIZE</b></h3>
<p>Unless the <b>SIGWINCH</b> handler has been inhibited (see <b>notcurses_init</b>), Notcurses will automatically catch screen resizes, and synthesize an <b>NCKEY_RESIZE</b> event. Upon receiving this event, the user may call <b>notcurses_refresh</b> to force an immediate reflow, or just wait until the next call to <b>notcurses_render</b>, when notcurses will pick up the resize itself. If the <b>SIGWINCH</b> handler is inhibited, <b>NCKEY_RESIZE</b> is never generated.</p> <h3><b>NCKEY_SIGNAL</b></h3>
<p>Unless the <b>SIGWINCH</b> handler has been inhibited (see <b>notcurses_init</b>), Notcurses will catch <b>SIGCONT</b>, and synthesize an <b>NCKEY_SIGNAL</b> event. This typically indicates that the program has been restarted after being paused or placed in the background. The next rasterization will be a full rebuild of the screen, as if <b>notcurses_refresh</b> had been called; the user might wish to immediately call <b>notcurses_refresh</b> themselves.</p> <h3><b>NCKEY_EOF</b></h3>
<p>Upon reaching the end of input, <b>NCKEY_EOF</b> will be returned. At this point, any further calls will immediately return <b>NCKEY_EOF</b>. Note that this does not necessarily result from pressing e.g. Ctrl+D.</p> <h2>RETURN VALUES</h2>
<p>On error, the <b>get</b> family of functions return <b>(uint32_t)-1</b>. The cause of the error may be determined using <b><a href="/docs/linux/man/3-errno/">errno</a>(3)</b>. Unless the error was a temporary one (especially e.g. <b>EINTR</b>), <b>notcurses_get</b> probably cannot be usefully called forthwith. On a timeout, 0 is returned. Otherwise, the UCS-32 value of a Unicode codepoint, or a synthesized event, is returned.</p>
<p>If an error is encountered before <b>notcurses_getvec</b> has read any input, it will return -1. If it times out before reading any input, it will return 0. Otherwise, it returns the number of <b>ncinput</b> objects written back.</p>
<p><b>notcurses_mice_enable</b> returns 0 on success, and non-zero on failure, as does <b>notcurses_mice_disable</b>. Success does not necessarily mean that a mouse is available nor that all requested events will be generated.</p>
<p><b>ncinput_equal_p</b> returns <b>true</b> if the two <b>ncinput</b> structs represent the same input (though not necessarily the same input event), and <b>false</b> otherwise.</p> <h2>NOTES</h2>
<p>Like any other notcurses function, it is an error to call <b>notcurses_get</b> during or after a call to <b>notcurses_stop</b>. If a thread is always sitting on blocking input, it can be tricky to guarantee that this doesn't happen.</p>
<p>Only one thread may call into the input stack at once, but unlike almost every other function in notcurses, <b>notcurses_get</b> and friends can be called concurrently with <b>notcurses_render</b>.</p>
<p>Do not simply <b>poll</b> the file descriptor associated with <b>stdin</b> to test for input readiness. Instead, use the file descriptor returned by <b>notcurses_inputready_fd</b> to ensure compatibility with future versions of Notcurses (it is possible that future versions will process input in their own contexts).</p>
<p>The full list of synthesized events is available in <b>&lt;notcurses/nckeys.h&gt;</b>.</p>
<p>In API4, the various <b>bool</b> modifier fields will go away, and these statuses will be merged into the <b></b><b><i>modifiers</i></b><b></b> bitmask. You are encouraged to use <b>ncinput_shift_p</b> and friends to future-proof your code.</p> <h2>BUGS</h2>
<p>Notcurses attempts to use the XTMODKEYS and Kitty keyboard disambiguation protocols. When supported, they eliminate most of these issues.</p>
<p>The Shift key is traditionally not indicated in conjunction with typical Unicode text. If e.g. Shift is used to generate a capital letter 'A', <b></b><b><i>id</i></b><b></b> will equal 'A', and <b></b><b><i>shift</i></b><b></b> will be <b>false</b>. Similarly, when Ctrl is pressed along with a letter, the letter will currently always be reported in its uppercase form. E.g., if Shift, Ctrl, and 'a' are all pressed, this is indistinguishable from Ctrl and 'A'.</p>
<p>Ctrl pressed along with 'J' or 'M', whether Shift is pressed or not, currently registers as <b>NCKEY_ENTER</b>. This will likely change in the future.</p>
<p>When the Kitty keyboard disambiguation protocol is used, most of these issues are resolved. You can determine whether the protocol is in use by examining the output of <b>notcurses-info(1)</b>. If the <b>kbd</b> property is indicated, you're using the Kitty protocol.</p>
<p>Note that eff_text will always return the effective text value of the key, taking into account any meta keys pressed. (So shift-a will always return 'A' in this field, regardless of if the Kitty keyboard disambiguation protocol is used.) This field generally only can be trusted on <b>NCTYPE_PRESS</b> and <b>NCTYPE_REPEAT</b> events, however. Also note that this is a (zero-terminated) array as it can return multiple codepoints.</p>
<p>Mouse events in the left margins will never be delivered to the application (as is intended), but mouse events in the bottom and right margins sometimes can be if the event occurs prior to a window resize.</p>
<p>The <b></b><b><i>ypx</i></b><b></b> and <b></b><b><i>xpx</i></b><b></b> fields are never currently valid (i.e. they are always -1). This ought be fixed in the future using the SGR PixelMode mouse protocol.</p>
<p>On some operating systems, <b>CLOCK_REALTIME</b> is used as the basis for timeouts instead of <b>CLOCK_MONOTONIC</b>. This ought be fixed.</p> <h2>SEE ALSO</h2>
<p><b>notcurses-info(1)</b>, <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a>(2)</b>, <b><a href="/docs/linux/man/2-poll/">poll</a>(2)</b>, <b>notcurses(3)</b>, <b>notcurses_refresh(3)</b>, <b>notcurses_render(3)</b>, <b><a href="/docs/linux/man/3-termios/">termios</a>(3)</b>, <b><a href="/docs/linux/man/5-terminfo/">terminfo</a>(5)</b>, <b><a href="/docs/linux/man/7-ascii/">ascii</a>(7)</b>, <b><a href="/docs/linux/man/7-signal/">signal</a>(7)</b>, <b><a href="/docs/linux/man/7-unicode/">unicode</a>(7)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
