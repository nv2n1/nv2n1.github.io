---
title: "notcurses_reader(3)"
name: "notcurses_reader"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_reader/"
description: "notcurses_reader – high level widget for collecting input"
---

<p>notcurses_reader – high level widget for collecting input</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;</code></pre><dl> 
 
<dd> <pre>struct ncplane;
struct ncreader;
struct notcurses;
#define NCREADER_OPTION_HORSCROLL 0x0001
#define NCREADER_OPTION_VERSCROLL 0x0002
#define NCREADER_OPTION_NOCMDKEYS 0x0004
#define NCREADER_OPTION_CURSOR    0x0008
typedef struct ncreader_options {
  uint64_t tchannels; // channels used for input
  uint32_t tattrword; // attributes used for input
  uint64_t flags;     // bitfield over NCREADER_OPTION_*
} ncreader_options;
    </pre> </dd>
</dl><pre><code>struct ncreader* ncreader_create(struct notcurses* nc, const ncreader_options* opts);
int ncreader_clear(struct ncreader* n);
struct ncplane* ncreader_plane(struct ncreader* n);
int ncreader_move_left(struct ncreader* n);
int ncreader_move_right(struct ncreader* n);
int ncreader_move_up(struct ncreader* n);
int ncreader_move_down(struct ncreader* n);
int ncreader_write_egc(struct ncreader* n, const char* egc);
bool ncreader_offer_input(struct ncreader* n, const ncinput* ni);
char* ncreader_contents(const struct ncreader* n);</code></pre><p>void ncreader_destroy(struct ncreader* n, char contents);**</p><h2>DESCRIPTION</h2>
<p>The <b>ncreader</b> widget supports free-form, multi-line input. It supports navigation with the arrow keys and scrolling. While the visible portion of the <b>ncreader</b> is always the same size (defined by the provided <b>ncplane</b>), the actual text backing this visible region can grow arbitrarily large if scrolling is enabled.</p>
<p>The following option flags are supported:</p>
<dl> 
<dt>•</dt> 
<dd><b>NCREADER_OPTION_HORSCROLL</b>: The visual area will be backed by a plane that can grow arbitrarily wide.</dd> 
<dt>•</dt> 
<dd><b>NCREADER_OPTION_VERSCROLL</b>: The visual area will be backed by a plane that can grow arbitrarily high.</dd> 
<dt>•</dt> 
<dd><b>NCREADER_OPTION_NOCMDKEYS</b>: The typical keyboard shortcuts (see below) will not be honored.</dd> 
<dt>•</dt> 
<dd><b>NCREADER_OPTION_CURSOR</b>: The terminal's cursor will be made visible across the life of the <b>ncreader</b>, and its location will be managed.</dd>
</dl>
<p>The contents of the <b>ncreader</b> can be retrieved with <b>ncreader_contents</b>.</p>
<p>The <b>ncreader</b> consists of at least one <b>ncplane</b> (the visible editing area). If the <b>ncreader</b> supports scrolling, it will consist of two <b>ncplanes</b>, one of which will be kept outside the rendering area (and will thus be invisible). <b>ncreader_plane</b> always returns the visible plane.</p>
<p><b>ncreader_clear</b> drops all input from the <b>ncreader</b>, restoring it to the same pristine condition in which it was returned by <b>ncreader_create</b>.</p>
<p>Unlike most widgets' input handlers, <b>ncreader_offer_input</b> will consume most inputs. The arrow keys navigate. Backspace consumes the EGC to the left of the cursor, if one exists. Enter moves to the first column of the next line (if the cursor is already on the bottom line, the plane must have scrolling enabled, or the cursor will not advance, though the Enter will still be consumed). Otherwise, most inputs will be reproduced onto the <b>ncreader</b> (though see NOTES below).</p>
<p>All the <b>ncreader</b>'s content is returned from <b>ncreader_contents</b>, preserving whitespace.</p>
<p>&quot;Emacs-style&quot; keyboard shortcuts similar to those supported by <b><a href="/docs/linux/man/3-readline/">readline</a>(3)</b> and most shells are supported unless <b>NCREADER_OPTION_NOCMDKEYS</b> is provided to <b>ncreader_create</b>.</p> <h2>NOTES</h2>
<p>Support for <b>NCREADER_OPTION_VERSCROLL</b> is not yet implemented.</p>
<p><b>ncreader</b> does not buffer inputs in order to assemble EGCs from them. If inputs are to be processed as EGCs (as they should), the caller would need assemble the grapheme clusters. Of course, there is not yet any API through which multi-codepoint EGCs could be supplied to <b>ncreader</b>.</p>
<p>There is not yet any support for word-wrapping. This will likely come in the future.</p>  <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>notcurses_input(3)</b>, <b>notcurses_plane(3)</b>, <b><a href="/docs/linux/man/3-readline/">readline</a>(3)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
