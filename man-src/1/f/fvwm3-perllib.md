---
title: "fvwm3-perllib(1)"
name: "fvwm3-perllib"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwm3-perllib/"
description: "fvwm-perllib – shows the documentation of the Fvwm Perl library"
---

<p>fvwm-perllib – shows the documentation of the Fvwm Perl library</p> <h2>SYNOPSIS</h2>
<pre><code>fvwm-perllib [ --help|-h|-? ] [ --version|-v|-V ] [ man [ Perl::Class ] ] [ cat [ Perl::Class ] ] [ raw [ Perl::Class ] ] [ dir ]</code></pre><h2>DESCRIPTION</h2>
<p>Starting from fvwm-2.5.x versions there is a built-in support for creating fvwm modules in Perl. This <b>fvwm-perllib</b> utility provides help services for the Fvwm Perl library.</p> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<p>Show the help and exit.</p>
<p><b>--version</b></p>
<p>Show the version and exit.</p>
<p><b>--man</b> or <b>man</b> [ <i>Perl::Class</i> ]</p>
<p>Show manual page just like <b><a href="/docs/linux/man/1-man/">man</a></b>(1).</p>
<p><b>--cat</b> or <b>cat</b> [ <i>Perl::Class</i> ]</p>
<p>Show manual page in plain text.</p>
<p><b>--raw</b> or <b>raw</b> [ <i>Perl::Class</i> ]</p>
<p>Generate output in man format (not human readable).</p>
<p><b>--dir</b> or <b>dir</b></p>
<p>Print perllib directory without a trailing end of line.</p> <h2>USAGE</h2>
<p>Use this in the fvwm modules written in Perl:</p>
 <pre>use lib `fvwm-perllib dir`;</pre> <p>Introduction to the Fvwm Perl library:</p>
 <pre>% fvwm-perllib man</pre> <p>Manual page for the FVWM::Module class:</p>
 <pre>% fvwm-perllib man FVWM::Module</pre> <p>Standard options:</p>
 <pre>% fvwm-perllib --help % fvwm-perllib --version</pre> <h2>AUTHORS</h2>
<p>Mikhael Goikhman <i></i> &lt;migo@homemail.com&gt;.</p> <h2>COPYING</h2>
<p>The script is distributed by the same terms as fvwm itself. See GNU General Public License for details.</p> <h2>BUGS</h2>
<p>No known bugs.</p>
<p>Report bugs to <i></i> &lt;fvwm-workers@fvwm.org&gt; or <i></i> &lt;https://github.com/fvwmorg/fvwm3&gt;.</p>
