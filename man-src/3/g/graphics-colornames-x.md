---
title: "Graphics::ColorNames::X(3)"
name: "graphics-colornames-x"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-colornames-x/"
description: "Graphics::ColorNames::X – X-Windows color names and equivalent RGB values"
---

<p>Graphics::ColorNames::X – X-Windows color names and equivalent RGB values</p> <h2>VERSION</h2>
<p>version v3.5.0</p> <h2>SYNOPSIS</h2>
<pre><code>  require Graphics::ColorNames::X;
  $NameTable = Graphics::ColorNames::X-&gt;NamesRgbTable();
  $RgbBlack  = $NameTable-&gt;{black};</code></pre><h2>DESCRIPTION</h2>
<p>This module defines color names and their associated RGB values used in X-Windows.</p>
<p>It is based on the 2014 version of the <i>rgb.txt</i> file, which includes colors from CSS4.</p> <h2>SEE ALSO</h2>
<p>Graphics::ColorNames</p>
<p>Graphics::ColorNames::CSS</p>
<p>rgb.txt &lt;https://cgit.freedesktop.org/xorg/app/rgb/plain/rgb.txt&gt;</p> <h2>SOURCE</h2>
<p>The development version is on github at &lt;https://github.com/robrwo/Graphics-ColorNames&gt; and may be cloned from &lt;git://github.com/robrwo/Graphics-ColorNames.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Graphics-ColorNames&gt; or by email to bug-Graphics-ColorNames@rt.cpan.org &lt;mailto:bug-Graphics-ColorNames@rt.cpan.org&gt;.</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Robert Rothenberg &lt;rrwo@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2001-2019 by Robert Rothenberg.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
