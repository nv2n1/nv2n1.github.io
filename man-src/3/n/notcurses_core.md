---
title: "notcurses_core(3)"
name: "notcurses_core"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_core/"
description: "notcurses_core – minimal Notcurses linkage"
---

<p>notcurses_core – minimal Notcurses linkage</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;</code></pre><p>-lnotcurses-core</p><pre><code>struct notcurses* notcurses_core_init(const notcurses_options* opts, FILE* fp);
struct ncdirect* ncdirect_core_init(const char* termtype, FILE* fp, uint64_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>If your binary has no use for the multimedia capabilities of Notcurses, consider linking directly to <b>libnotcurses-core</b> rather than <b>libnotcurses</b>. This ought greatly reduce the dependency burden of Notcurses.</p>
<p>If using <b>libnotcurses-core</b>, <b>notcurses_core_init</b> must be used in the place of <b>notcurses_init</b>, and <b>ncdirect_core_init</b> must be used in the place of <b>ncdirect_init</b>. Failure to do will usually result in an error during linking. At worst, you'll end up with the unnecessary dependencies in your binary after all.</p> <h2>BUGS</h2>
<p>This all ought be handled by the toolchain. It's stupid for users to have to think about this.</p> <h2>NOTES</h2>
<p>If Notcurses was built with <b>USE_MULTIMEDIA=none</b>, <b>libnotcurses</b> will have no multimedia dependencies, and thus this won't save anything. It's still best to explicitly use <b>libnotcurses-core</b> when appropriate, to avoid picking up the dependency chain on systems where it <i>is</i> being used.</p> <h2>RETURN VALUES</h2>
<p>The same as <b>notcurses_init</b> and <b>ncdirect_init</b>.</p> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>notcurses_direct(3)</b>, <b>notcurses_init(3)</b>, <b><a href="/docs/linux/man/7-utf8/">utf8</a>(7)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
