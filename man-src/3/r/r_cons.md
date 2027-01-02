---
title: "r_cons(3)"
name: "r_cons"
section: "3"
letter: "r"
url: "/docs/linux/man/3-r_cons/"
description: "r_cons – Radare2 Console Input/Output Library API"
---

<p><code>r_cons</code> – Radare2 Console Input/Output Library API</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;r_cons.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>r_cons</code> library provides console input/output functionality for radare2, including text output, input handling, color management, canvas drawing, and line editing. It abstracts terminal operations and provides a unified interface for console interactions.</p>
<p>Key concepts:</p>
<ul> <li><code>RCons</code> is the main console structure managing output, input, and state.</li> <li><code>RConsCanvas</code> allows drawing text-based graphics and layouts.</li> <li><code>RLine</code> handles line editing and command history.</li> <li>Color palettes support theming and syntax highlighting.</li> <li>Grep functionality filters and processes output.</li>
</ul> <h2>INITIALIZATION</h2>
<p>Initialization functions create, clone and free console contexts and ancillary state used throughout radare2; these are intended to establish a working `RCons` instance (or duplicate its execution context) before any I/O or visual operations are performed.</p>
<p><var>RCons *</var> <code>r_cons_new</code>(<var>void</var>)</p>
<p>Creates a new console context.</p>
<p><var>void</var> <code>r_cons_free</code>(<var>RCons *cons</var>)</p>
<p>Frees a console context.</p>
<p><var>RCons *</var> <code>r_cons_singleton</code>(<var>void</var>)</p>
<p>Returns the global console singleton instance.</p> <h2>OUTPUT</h2>
<p>Output helpers format, buffer and emit text to the active console. They are the primary API used by radare2 command handlers to present results, so they are designed to be safe for repeated, high-frequency use and to cooperate with grep/pager/visual layers.</p>
<p><var>int</var> <code>r_cons_printf</code>(<var>RCons *cons</var>, <var>const char *format</var>, <var>...</var>)</p>
<p>Prints formatted text to the console.</p>
<p><var>void</var> <code>r_cons_print</code>(<var>RCons *cons</var>, <var>const char *str</var>)</p>
<p>Prints a string to the console.</p>
<p><var>void</var> <code>r_cons_println</code>(<var>RCons *cons</var>, <var>const char *str</var>)</p>
<p>Prints a string followed by a newline.</p>
<p><var>void</var> <code>r_cons_flush</code>(<var>RCons *cons</var>)</p>
<p>Flushes the console output buffer.</p>
<p><var>void</var> <code>r_cons_newline</code>(<var>RCons *cons</var>)</p>
<p>Prints a newline character.</p> <h2>INPUT</h2>
<p>Input helpers provide both simple blocking reads and richer prompts with optional editing; these are used by interactive commands and the visual layer to collect user keystrokes or whole lines, and support timeouts and pushed input for remote/automated workflows.</p>
<p><var>int</var> <code>r_cons_readchar</code>(<var>RCons *cons</var>)</p>
<p>Reads a single character from input.</p>
<p><var>int</var> <code>r_cons_fgets</code>(<var>RCons *cons</var>, <var>char *buf</var>, <var>int len</var>, <var>int argc</var>, <var>const char **argv</var>)</p>
<p>Reads a line from input into the buffer.</p>
<p><var>char *</var> <code>r_cons_input</code>(<var>RCons *cons</var>, <var>const char *msg</var>)</p>
<p>Prompts for user input with a message.</p>
<p><var>bool</var> <code>r_cons_yesno</code>(<var>RCons *cons</var>, <var>int def</var>, <var>const char *fmt</var>, <var>...</var>)</p>
<p>Prompts for a yes/no answer with default value.</p>
<p><var>int</var> <code>r_cons_yesnobut</code>(<var>RCons *cons</var>, <var>int def</var>, <var>int but</var>, <var>const char *fmt</var>, <var>...</var>)</p>
<p>Prompts for a yes/no answer with an extra single-key action. Returns ‘y’, ‘n’, or the lower-case <var>but</var> key.</p> <h2>CONTROL</h2>
<p>Control routines manipulate the terminal state (cursor, screen, raw mode, mouse and similar settings). They are used to prepare the terminal for visual rendering or to temporarily change behaviour while a command runs.</p>
<p><var>void</var> <code>r_cons_clear</code>(<var>RCons *cons</var>)</p>
<p>Clears the console screen.</p>
<p><var>void</var> <code>r_cons_gotoxy</code>(<var>RCons *cons</var>, <var>int x</var>, <var>int y</var>)</p>
<p>Moves the cursor to the specified position.</p>
<p><var>void</var> <code>r_cons_show_cursor</code>(<var>RCons *cons</var>, <var>int cursor</var>)</p>
<p>Shows or hides the cursor.</p>
<p><var>void</var> <code>r_cons_set_raw</code>(<var>RCons *cons</var>, <var>bool is_raw</var>)</p>
<p>Sets raw mode for direct input handling.</p> <h2>COLORS</h2>
<p>Color management APIs maintain palettes and convert palette entries into escape sequences; these functions are used by output and canvas codepaths to apply consistent theming and highlighting across the UI.</p>
<p><var>RColor</var> <code>r_cons_pal_get</code>(<var>RCons *cons</var>, <var>const char *key</var>)</p>
<p>Gets a color from the palette by key.</p>
<p><var>bool</var> <code>r_cons_pal_set</code>(<var>RCons *cons</var>, <var>const char *key</var>, <var>const char *val</var>)</p>
<p>Sets a color in the palette.</p>
<p><var>void</var> <code>r_cons_pal_init</code>(<var>RCons *cons</var>)</p>
<p>Initializes the color palette.</p>
<p><var>void</var> <code>r_cons_pal_random</code>(<var>RCons *cons</var>)</p>
<p>Sets random colors in the palette.</p>
<p><var>char *</var> <code>r_cons_rgb_str</code>(<var>RCons *cons</var>, <var>char *outstr</var>, <var>size_t sz</var>, <var>RColor *rcolor</var>)</p>
<p>Converts a color to ANSI escape sequence string.</p> <h2>CANVAS</h2>
<p>Canvas APIs implement an off-screen textual drawing surface that can be composed and flushed to the console; the visual subsystem and custom UI widgets use canvases to build complex layouts without scattering escape sequences through business logic.</p>
<p><var>RConsCanvas *</var> <code>r_cons_canvas_new</code>(<var>RCons *cons</var>, <var>int w</var>, <var>int h</var>, <var>int flags</var>)</p>
<p>Creates a new canvas with specified dimensions.</p>
<p><var>void</var> <code>r_cons_canvas_free</code>(<var>RConsCanvas *c</var>)</p>
<p>Frees a canvas.</p>
<p><var>void</var> <code>r_cons_canvas_write</code>(<var>RConsCanvas *c</var>, <var>const char *_s</var>)</p>
<p>Writes text to the canvas.</p>
<p><var>void</var> <code>r_cons_canvas_gotoxy</code>(<var>RConsCanvas *c</var>, <var>int x</var>, <var>int y</var>)</p>
<p>Moves the canvas cursor.</p>
<p><var>void</var> <code>r_cons_canvas_box</code>(<var>RConsCanvas *c</var>, <var>int x</var>, <var>int y</var>, <var>int w</var>, <var>int h</var>, <var>const char *color</var>)</p>
<p>Draws a box on the canvas.</p>
<p><var>void</var> <code>r_cons_canvas_line</code>(<var>RConsCanvas *c</var>, <var>int x</var>, <var>int y</var>, <var>int x2</var>, <var>int y2</var>, <var>RCanvasLineStyle *style</var>)</p>
<p>Draws a line on the canvas.</p> <h2>GREP</h2>
<p>Grep helpers provide filtering and tokenization of textual output so command code can set filters that limit what is displayed; these are typically applied before printing long command outputs to the console.</p>
<p><var>void</var> <code>r_cons_grep</code>(<var>RCons *cons</var>, <var>const char *grep</var>)</p>
<p>Sets grep filtering for output.</p>
<p><var>void</var> <code>r_cons_grep_expression</code>(<var>RCons *cons</var>, <var>const char *str</var>)</p>
<p>Sets a grep expression.</p>
<p><var>char *</var> <code>r_cons_grep_strip</code>(<var>char *cmd</var>, <var>const char *quotestr</var>)</p>
<p>Strips grep commands from a string.</p> <h2>LINE EDITING</h2>
<p>Line-editing utilities expose an editable input line with history and basic editing shortcuts; they are used by interactive modes that accept commands from the user and by higher-level shells embedded in radare2.</p>
<p><var>RLine *</var> <code>r_line_new</code>(<var>RCons *cons</var>)</p>
<p>Creates a new line editor.</p>
<p><var>void</var> <code>r_line_free</code>(<var>RLine *line</var>)</p>
<p>Frees a line editor.</p>
<p><var>const char *</var> <code>r_line_readline</code>(<var>RCons *cons</var>)</p>
<p>Reads a line with editing capabilities.</p>
<p><var>void</var> <code>r_line_set_prompt</code>(<var>RLine *line</var>, <var>const char *prompt</var>)</p>
<p>Sets the prompt for line input.</p>
<p><var>bool</var> <code>r_line_hist_add</code>(<var>RLine *line</var>, <var>const char *text</var>)</p>
<p>Adds a line to history.</p> <h2>PIXEL</h2>
<p>Pixel buffer APIs offer a small raster-like buffer for representing monochrome or low-resolution images that may be converted to character graphics and flushed to the console by the pixel renderer.</p>
<p><var>RConsPixel *</var> <code>r_cons_pixel_new</code>(<var>int w</var>, <var>int h</var>)</p>
<p>Creates a new pixel buffer.</p>
<p><var>void</var> <code>r_cons_pixel_free</code>(<var>RConsPixel *p</var>)</p>
<p>Frees a pixel buffer.</p>
<p><var>void</var> <code>r_cons_pixel_set</code>(<var>RConsPixel *p</var>, <var>int x</var>, <var>int y</var>, <var>ut8 v</var>)</p>
<p>Sets a pixel value.</p>
<p><var>void</var> <code>r_cons_pixel_flush</code>(<var>RCons *cons</var>, <var>RConsPixel *p</var>, <var>int sx</var>, <var>int sy</var>)</p>
<p>Flushes the pixel buffer to console.</p> <h2>EXAMPLES</h2>
<p>Examples below show common usage patterns observed across `libr/core/` and the `libr/cons` implementation, including context cloning for background tasks, switching to raw mode for visual rendering, and basic printing/reading flows. Basic output:</p> <pre>RCons *cons = r_cons_new();
r_cons_printf(cons, &quot;Hello, %s!\n&quot;, &quot;world&quot;);
r_cons_flush(cons);
r_cons_free(cons);</pre> <p>Reading input:</p> <pre>RCons *cons = r_cons_new();
char buf[256];
r_cons_fgets(cons, buf, sizeof(buf), 0, NULL);
r_cons_free(cons);</pre> <p>Using colors:</p> <pre>RCons *cons = r_cons_new();
RColor red = r_cons_pal_get(cons, &quot;red&quot;);
char *color_str = r_cons_rgb_str(cons, NULL, 0, &amp;red);
r_cons_printf(cons, &quot;%sError!%s\n&quot;, color_str, Color_RESET);
free(color_str);
r_cons_flush(cons);
r_cons_free(cons);</pre> <p>Canvas drawing:</p> <pre>RCons *cons = r_cons_new();
RConsCanvas *canvas = r_cons_canvas_new(cons, 80, 24, 0);
r_cons_canvas_box(canvas, 10, 5, 20, 10, Color_BLUE);
r_cons_canvas_write_at(canvas, &quot;Hello&quot;, 15, 10);
r_cons_canvas_print(canvas);
r_cons_canvas_free(canvas);
r_cons_free(cons);</pre> <p>Line editing:</p> <pre>RCons *cons = r_cons_new();
RLine *line = r_line_new(cons);
r_line_set_prompt(line, &quot;&gt; &quot;);
const char *input = r_line_readline(cons);
if (input) {
    r_cons_printf(cons, &quot;You entered: %s\n&quot;, input);
}
r_line_free(line);
r_cons_free(cons);</pre> <h2>SEE ALSO</h2>
<p>r_core(3), r_util(3)</p> <h2>AUTHORS</h2>
<p>The radare2 project team.</p>
