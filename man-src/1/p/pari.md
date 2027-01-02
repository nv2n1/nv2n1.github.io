---
title: "pari(1)"
name: "pari"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pari/"
description: "gp – The PARI calculator"
---

<p>gp – The PARI calculator</p> <h2>SYNOPSIS</h2>
<pre><code>gp [-s stacksize] [-p primelimit] [--emacs] [-f|--fast] [-q|--quiet] [-D|--default key=val] [--help] [--test] [--texmacs] [--version] [--version-short] [ file1 file2 ...]</code></pre><h2>DESCRIPTION</h2>
<p>Invokes the PARI-GP calculator <b>gp</b>; gp is an advanced programmable calculator, specializing in number theory, which computes symbolically as long as possible, numerically where needed, and contains a wealth of arithmetic functions: factorizations, elliptic curves, Galois theory, class field theory, modular forms, etc. Commands, written in the GP scripting language, are input interactively or loaded from files.</p>
<p>If present at the end of the command line, files 'file1', 'file2', ... are loaded on startup; they must be written in the GP language.</p>
 <h2>OPTIONS</h2>
<p>Command line options are available in both short form (-f) and POSIX-like (--fast). Numeric arguments can be followed by a modifier <b>k</b> , <b>M</b> or <b>G</b> at the user's convenience; in that case the argument is multiplied by 10^3, 10^6, or 10^9 respectively.</p>

<dl> 
<dt><b>-f, --fast</b></dt> 
<dd>Fast start (or factory settings). Do not read <b>.gprc</b> (see below) upon startup.</dd> 
<dt><b>-p limit</b></dt> 
<dd>[DEPRECATED] Upon startup, gp computes a table of small primes used in number-theoretic applications. If <i>primelimit</i> is set, the table include primes up to that bound instead of the default (= 1048576). It is now mostly useless to change this value.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Quiet mode. Do not print headers or history numbers and do not say goodbye.  </dd> 
<dt><b>-D, --default key=val</b></dt> 
<dd>performs <b>default(key,</b> <b>val)</b>; on startup, overriding values from the <b>gprc</b> preferences file. 'val' must be a constant value and is not allowed to involve any computation (e.g. 1+1 is forbidden). Any number of such default-setting statements may appear on the command line. A key may be set multiple times, the last setting taking precedence  </dd> 
<dt><b>-s limit</b></dt> 
<dd>Size of gp internal stack allocated on startup. When gp runs out of space, it interrupts the current computation and raises a <b>stack overflow</b> exception. If this occurs frequently, start with a bigger stack. The stack size can also be increased from within gp, using <b>default(parisize,</b>limit)<b>;</b> it is convenient to set <b>parisize</b> from your <b>.gprc</b> to that the setting is persistent across sessions; a value of 80MB is sensible. We strongly advise to also set <b>parisizemax</b> to a positive, much larger, value in your <b>.gprc</b> (about what you believe your machine can stand, usually half the available RAM or so): this strives to fit computation in the parisize range but allows it to temporarily go beyond it (up to parisizemax). Note that computations with a <b>smaller</b> stack may be more efficient due to better data locality. Finally, <b>threadsize</b> and <b>threadsizemax</b> play analogous roles in the parallel version of gp.  </dd> 
<dt><b>--emacs</b></dt> 
<dd>gp can be run in an <i>Emacs</i> shell (see GP User's manual for details). This flag is then required for smooth interaction with the <i>PariEmacs</i> package (pari.el). It is set automatically by the pari.el package, and will produce display oddities if you set it outside of an <i>Emacs</i> session.</dd> 
<dt><b>--help</b></dt> 
<dd>print a summary of available command-line options.</dd> 
<dt><b>--test</b></dt> 
<dd>run gp in test mode: suppress printing of history numbers and wrap long output lines (to get readable diff output). For benches only.</dd> 
<dt><b>--texmacs</b></dt> 
<dd>gp can be run from a <i>TeXmacs</i> frontend. This flag is set by TeXmacs, to enable special purpose communication channels. Do not set it yourself.  </dd> 
<dt><b>--version</b></dt> 
<dd>output version info (banner) then exit.  </dd> 
<dt><b>--version-short</b></dt> 
<dd>output version number then exit.  </dd>
</dl> <h2>USE</h2>
<dl> 
<dt><b>?</b></dt> 
<dd>to get online help.</dd> 
<dt><b>??</b></dt> 
<dd>to get extended online help (more precisely, to call the external help program, <b>gphelp</b> by default)</dd> 
<dt><b>quit</b></dt> 
<dd>(or \q), or <b>EOF</b> (Ctrl-D) to quit <b>gp</b>.</dd>
</dl>
<p>The following works only when gp was linked with GNU <i>readline</i> library:</p>
<dl> 
<dt>arrow keys</dt> 
<dd>for editing and viewing the input history.</dd> 
<dt><b>TAB</b></dt> 
<dd>for automatic completion  </dd>
</dl> <h2>MANUALS</h2>
<p>The following material is included in the standard distribution (originally in TeX format) and can also be downloaded at</p>
<p><i>https://pari.math.u-bordeaux.fr/doc.html</i></p><p>or viewed online at</p><p><i>https://pari.math.u-bordeaux.fr/dochtml/html/</i></p>

<dl> 
<dt><i>The User's Guide to PARI/GP</i></dt> 
<dd>(users.dvi)</dd> 
<dt><i>The User's Guide to the PARI library</i></dt> 
<dd>(library.dvi)</dd> 
<dt><i>The Developer's Guide to the PARI library</i></dt> 
<dd>(develop.dvi)</dd> 
<dt><i>PARI/GP, a tutorial</i></dt> 
<dd>(tutorial.dvi)</dd> 
<dt><i>PARI/GP reference cards</i></dt> 
<dd>(refcard*.dvi)  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>gp</i></dt> 
<dd>main executable</dd> 
<dt><i>$HOME/.gprc</i></dt> 
<dd>(or $GPRC if set) user preference file, read at beginning of execution by each <b>gp</b> shell. A default gprc <i>gprc.dft</i> is provided with the distribution. If this file cannot be found, <i>/etc/gprc</i> is checked instead.  </dd> 
<dt><i>&lt;logfile&gt;</i></dt> 
<dd>a file used to log in all commands and results; default: <b>pari.log</b> (you need to set the <b>log</b> default in your gprc or interactively)  </dd> 
<dt><i>&lt;psfile&gt;</i></dt> 
<dd>a file used to dump PostScript drawings; default: <b>pari.ps</b>  </dd> 
<dt><i>&lt;histfile&gt;</i></dt> 
<dd>a file where gp will keep a history of all input commands (you need to set the <b>histfile</b> default in the gprc file)  </dd> 
<dt><i>gphelp</i></dt> 
<dd>default external help program (as above)</dd> 
<dt><i>*.gp</i></dt> 
<dd>GP programs  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>$GPRC</i></dt> 
<dd>place to look for the user's preference file (gprc); if the file does not exist, we then check in $HOME/.gprc, /etc/gprc, and finally for a file named 'gprc' in PARI's <b>datadir.</b>  </dd> 
<dt><i>$GP_DATA_DIR</i></dt> 
<dd>directory containing data installed by optional PARI packages. For example, the Galois resolvents files in directory <i>galdata/</i> needed by the <b>polgalois</b> function, in degrees 8 to 11; or the modular polynomials in <i>seadata/</i> used by the <b>ellap</b> function for large base fields. This environment variable overrides PARI's 'datadir', defined at Configure time.  </dd> 
<dt><i>$GP_POSTSCRIPT_VIEWER</i></dt> 
<dd>an application able to display PostScript files, used by the <i>plotps</i> graphic engine. This engine is a fallback used to output hi-res plots even when no compatible graphical library was available on your platform at Configure time. (Dumps the graph to a temporary file, then open the file.)  </dd> 
<dt><i>$GP_SVG_VIEWER</i></dt> 
<dd>an application able to display SVG images files, used by the <i>plotsvg</i> graphic engine. This engine is a fallback used to output hi-res plots even when no compatible graphical library was available on your platform at Configure time. (Dumps the graph to a temporary file, then open the file.)  </dd> 
<dt><i>$GPHELP</i></dt> 
<dd>name of the external help program invoked by ?? and ??? shortcuts.  </dd> 
<dt><i>$GPTMPDIR</i></dt> 
<dd>name of the directory where temporary files will be generated.  </dd>
</dl> <h2>HOME PAGE</h2>
<p>PARI's home page resides at</p>
<p><i>https://pari.math.u-bordeaux.fr/</i></p>
 <h2>MAILING LISTS</h2>
<p>There are a number of mailing lists devoted to the PARI/GP package, and most feedback should be directed to those. See</p>
<p><i>https://pari.math.u-bordeaux.fr/lists.html</i></p><p>for details. The most important ones are:</p>
<p>- <b>pari-announce</b> (moderated): for us to announce major version changes.</p>
<p>- <b>pari-dev:</b> for everything related to the development of PARI, including suggestions, technical questions, bug reports or patch submissions.</p>

<p>- <b>pari-users:</b> for discuss about everything else, in particular ask for help.</p>
<p>To subscribe, send empty messages with a Subject: containing the word &quot;subscribe&quot; respectively to</p>

<p> <br/> pari-announce-request@pari.math.u-bordeaux.fr</p>
<p> <br/> pari-users-request@pari.math.u-bordeaux.fr</p>
<p> <br/> pari-dev-request@pari.math.u-bordeaux.fr</p>
 <h2>BUG REPORTS</h2>
<p>Bugs should be submitted online to our Bug Tracking System, available from PARI's home page, or directly from the URL</p>
<p><i>https://pari.math.u-bordeaux.fr/Bugs/</i></p><p>Further instructions can be found on that page.</p> <h2>TRIVIA</h2>
<p>Despite the leading G, GP has nothing to do with GNU. The first version was originally called GPC, for Great Programmable Calculator. When people started calling it &quot;the GPC Calculator&quot;, the trailing C was dropped.</p>
<p>PARI has nothing to do with the French capital. The name is a pun about the project's early stages when the authors started to implement a library for &quot;Pascal ARIthmetic&quot; in the PASCAL programming language. They quickly switched to C.</p>
<p>For the benefit of non-native French speakers, here's a slightly expanded explanation: <b>Blaise Pascal</b> (1623-1662) was a famous French mathematician and philosopher who was one of the founders of probability and devised one of the first &quot;arithmetic machines&quot;. He once proposed the following &quot;proof&quot; of the existence of God for the unbelievers: whether He exists or not I lose nothing by believing in Him, whereas if He does and I misbehave... This is the so-called &quot;pari de Pascal&quot; (Pascal's Wager).</p>
<p>Note that PARI also means &quot;fairy&quot; in Persian.</p>
 <h2>AUTHORS</h2>
<p>PARI was originally written by Christian Batut, Dominique Bernardi, Henri Cohen, and Michel Olivier in Laboratoire A2X (Universite Bordeaux I, France), and was maintained by Henri Cohen up to version 1.39.15 (1995), and by Karim Belabas since then.</p>
<p>A great number of people have contributed to the successive improvements which eventually resulted in the present version. See the AUTHORS file in the distribution.</p>
 <h2>SEE ALSO</h2>
<p><i>gap</i>(1), <i>gphelp</i>(1), <i><a href="/docs/linux/man/1-perl/">perl</a></i>(1), <i><a href="/docs/linux/man/3-readline/">readline</a></i>(3), <i>sage</i>(1), <i><a href="/docs/linux/man/1-tex/">tex</a></i>(1), <i><a href="/docs/linux/man/1-texmacs/">texmacs</a></i>(1),</p>
 <h2>COPYING</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
