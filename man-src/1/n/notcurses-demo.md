---
title: "notcurses-demo(1)"
name: "notcurses-demo"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notcurses-demo/"
description: "notcurses-demo – Show off some Notcurses features"
---

<p>notcurses-demo – Show off some Notcurses features</p> <h2>SYNOPSIS</h2>
<pre><code>notcurses-demo [-h|--help] [-p path] [-d delaymult] [-l loglevel] [-J jsonfile] [-m margins] [-V|--version] [-kc] demospec</code></pre><h2>DESCRIPTION</h2>
<p><b>notcurses-demo</b> demonstrates the capabilities of the Notcurses library. It can be run in any terminal emulator or console with a correct <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5) database, but is at is best in a 24bpp TrueColor RGB environment. If <b>notcurses-demo</b> seems to generate garbage, something is likely configured in a way that is going to prevent Notcurses from working in other applications.</p>
<p>The demonstrations include (see NOTES below):</p>
<dl> 
<dt>•</dt> 
<dd>(<b></b><b><i>a</i></b><b></b>)nimate—explore cycles within Unicode</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>b</i></b><b></b>)oxes—pulsating boxes with a transparent center</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>c</i></b><b></b>)hunli—the strongest woman in the world</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>d</i></b><b></b>)ragon—the Harter-Heighway dragon curve</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>e</i></b><b></b>)agle—they took some time off my life, back in the day</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>f</i></b><b></b>)ission—the screen falls apart under heavy blows</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>g</i></b><b></b>)rid—a gradient of color lain atop a great grid</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>h</i></b><b></b>)ighcon—high contrast text atop various colors</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>i</i></b><b></b>)ntro—a setting of tone</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>j</i></b><b></b>)ungle—low-bandwidth color cycling reveals ancient ruins</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>k</i></b><b></b>)eller—the miracle of sight, and painting with Braille</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>l</i></b><b></b>)uigi—a dashing Apennine plumber in a world of fire</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>m</i></b><b></b>)ojibake—today's fresh catch of emoji (market price)</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>n</i></b><b></b>)ormal—a normal map of a friend, with effects</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>o</i></b><b></b>)utro—a message of hope from the library's author</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>q</i></b><b></b>)rcode—quick response codes (from ISO/IEC 18004:2015)</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>r</i></b><b></b>)eel—demonstration of the ncreel high-level widget</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>s</i></b><b></b>)liders—a missing-piece puzzle made up of colorful blocks</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>t</i></b><b></b>)rans—an exploration of various transparencies</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>u</i></b><b></b>)niblocks—a series of blocks detailing Unicode pages</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>v</i></b><b></b>)iew—images and a video are rendered as text</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>w</i></b><b></b>)hiteout—a great Nothing slowly robs the world of color</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>x</i></b><b></b>)ray—stimulate a logo with energy</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>y</i></b><b></b>)ield—the best laid schemes o' mice an'men gang aft agley</dd> 
<dt>•</dt> 
<dd>(<b></b><b><i>z</i></b><b></b>)oo—see the marvelous widgets of the Notcurses world</dd>
</dl>
<p>At any time, press 'q' to quit. The demo is best run in at least an 80x45 terminal, and will refuse to run in anything smaller than 80x24.</p> <h2>OPTIONS</h2>
<p><b>-p</b> <b></b><b><i>path</i></b><b></b>: Look in the specified <b></b><b><i>path</i></b><b></b> for data files.</p>
<p><b>-d</b> <b></b><b><i>delaymult</i></b><b></b>: Apply a non-negative rational multiplier to the standard delay of 1s.</p>
<p><b>-l</b> <b></b><b><i>loglevel</i></b><b></b>: Log between everything (loglevel 7) and nothing (loglevel 0) to stderr.</p>
<p><b>-f</b> <b></b><b><i>renderfile</i></b><b></b>: Render each frame to <b></b><b><i>renderfile</i></b><b></b> in addition to the screen.</p>
<p><b>-J</b> <b></b><b><i>jsonfile</i></b><b></b>: Emit JSON summary of run to <b></b><b><i>jsonfile</i></b><b></b>.</p>
<p><b>-m</b> <b></b><b><i>margins</i></b><b></b>: Define rendering margins (see below).</p>
<p><b>-k</b>: Inhibit use of the alternate screen. Necessary if you want the output left on your terminal after the program exits.</p>
<p><b>-c</b>: Do not attempt to seed the PRNG. This is useful when benchmarking.</p>
<p><b>-h</b>|<b>--help</b>: Print a usage message, and exit with success.</p>
<p><b>-V</b>|<b>--version</b>: Print the program name and version, and exit with success.</p>
<p><b></b><b><i>demospec</i></b><b></b>: Select which demos to run, and what order to run them in. The default is <b>ixetunchdmbkywjgarvlsfqzo</b>. See above for a list of demos.</p>
<p>Default margins are all 0, and thus the full screen will be rendered. Using <b>-m</b>, margins can be supplied. Provide a single number to set all four margins to the same value, or four comma-delimited values for the top, right, bottom, and left margins respectively. Negative margins are illegal.</p> <h2>NOTES</h2>
<p>Proper display requires:</p>
<dl> 
<dt>•</dt> 
<dd>A terminal advertising the <b>rgb</b> <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5) capability, or that the environment variable <b>COLORTERM</b> is defined to <b>24bit</b> (and that the terminal honors RGB escapes),</dd> 
<dt>•</dt> 
<dd>A monospaced font, and</dd> 
<dt>•</dt> 
<dd>Good Unicode support in your libc, font, and terminal emulator.</dd>
</dl>
<p>The Debian version of <b>notcurses-demo</b> leaves out certain multimedia considered non-free under the Debian Free Software Guidelines. As a result, the <b>chunli</b>, <b>eagle</b>, <b>jungle</b>, <b>keller</b>, <b>luigi</b>, and <b>view</b> demos are unavailable through the Debian package. This applies to any distro which uses the DFSG source tarball, including Ubuntu and Fedora.</p>
<p>If Notcurses is built without multimedia support, the <b>chunli</b>, <b>eagle</b>, <b>keller</b>, <b>outro</b>, <b>view</b>, <b>xray</b>, and <b>yield</b> demos will be partially or wholly unavailable. If Notcurses is built without libqrcodegen, the <b>qrcode</b> demo will be unavailable.</p>
<p>If <b>notcurses-demo</b> is run in a terminal lacking the <b>can_change</b> terminfo capability, the <b>jungle</b> demo will be skipped.</p>
<p>The following keypresses are recognized (and are also available from the menu):</p>
<dl> 
<dt>•</dt> 
<dd><b>Ctrl-U</b>: Toggle the help screen.</dd> 
<dt>•</dt> 
<dd><b>H</b>: Toggle the HUD. The HUD shows the most recent and current demos' runtime and number of rendered frames. It can be grabbed and moved with the mouse.</dd> 
<dt>•</dt> 
<dd><b>P</b>: Toggle the FPS graph.</dd> 
<dt>•</dt> 
<dd><b>Ctrl-R</b>: Restart the demo.</dd> 
<dt>•</dt> 
<dd><b>Ctrl-L</b>: Redraw the screen.</dd> 
<dt>•</dt> 
<dd><b>Alt-d</b>: Toggle a window with debugging information.</dd> 
<dt>•</dt> 
<dd><b>q</b>: Quit.</dd>
</dl>
<p>Benchmarking should be performed using <b>-c</b> to get a well-defined PRNG seed. JSON output via <b>-J</b> will probably be useful.</p> <h2>BUGS</h2>
<p>Certain demos (especially <b>mojibake</b> and <b>uniblocks</b>) heavily exercise the font rendering stack. If your font or rendering engine draws glyphs with width different from that reported by the standard library's <b><a href="/docs/linux/man/3-wcwidth/">wcwidth</a>(3)</b>, Notcurses will have an incorrect notion of cursor placement, leading to undesirable behavior.</p> <h2>COPYRIGHT</h2>
<dl> 
<dt>•</dt> 
<dd>All code and design copyright Nick Black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</dd> 
<dt>•</dt> 
<dd>Images from Street Fighter II and Mega Man 2 copyright Capcom of America.</dd> 
<dt>•</dt> 
<dd>Images from Super Mario Bros. copyright Nintendo of America.</dd> 
<dt>•</dt> 
<dd>Images from Ninja Gaiden copyright Koei Tecmo America.</dd> 
<dt>•</dt> 
<dd>Images from Final Fantasy copyright Square Enix Co Ltd.</dd> 
<dt>•</dt> 
<dd>Images from Back to the Future copyright Universal Studios and U-Drive Joint Venture.</dd> 
<dt>•</dt> 
<dd>&quot;Jungle with Rain&quot; copyright Mark Ferrari/Living Worlds.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>ncurses(3NCURSES)</b>, <b><a href="/docs/linux/man/3-wcwidth/">wcwidth</a>(3)</b>, <b><a href="/docs/linux/man/5-terminfo/">terminfo</a>(5)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
