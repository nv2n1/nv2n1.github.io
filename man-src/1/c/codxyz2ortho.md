---
title: "codxyz2ortho(1)"
name: "codxyz2ortho"
section: "1"
letter: "c"
url: "/docs/linux/man/1-codxyz2ortho/"
description: "codxyz2ortho – take an XYZ format [1] molecular file and convert coordinates to orthogonal ones (assuming that they were fractional in the original file). Unit cell constants can be given as command line option..."
---

<p>codxyz2ortho – take an XYZ format [1] molecular file and convert coordinates to orthogonal ones (assuming that they were fractional in the original file). Unit cell constants can be given as command line option parameters. [1] https://en.wikipedia.org/wiki/XYZ_file_format</p>
 <h2>SYNOPSIS</h2>
<p>codxyz2ortho --options inputs*.xyz</p><p>codxyz2ortho --options &lt; inp.xyz</p><h2>DESCRIPTION</h2>
<p>Take an XYZ format [1] molecular file and convert coordinates to orthogonal ones (assuming that they were fractional in the original file). Unit cell constants can be given as command line option parameters.</p>
<p>[1] https://en.wikipedia.org/wiki/XYZ_file_format</p>
 <h2>OPTIONS</h2>
<p>-c, --cell &quot;10 10 10 90 90 90&quot; <br/> Specify unit cell for conversion.</p>

<p>-l, --lattice &quot;0.1 0 0 0 0.2 0 0 0 0.15&quot; <br/> Specify unit cell vectors in ortho frame for conversion.</p>

<p>-f, --float-format &quot;%21.14e&quot; <br/> Specify format for floating point output. <br/> For Perl, a usual &quot;printf&quot; format can be given.</p>
<p>-H, --human-readable <br/> Use format &quot;%15.6f&quot; for better human readability.</p>
<p>-M, --machine-readable <br/> Use format &quot;%21.14e&quot; to maintain precision. Default.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report codxyz2ortho bugs using e-mail: cod-bugs@ibt.lt</p>
