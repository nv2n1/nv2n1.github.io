---
title: "Tk::JPEG(3)"
name: "tk-jpeg"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-jpeg/"
description: "Tk::JPEG – JPEG loader for Tk::Photo"
---

<p>Tk::JPEG – JPEG loader for Tk::Photo</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tk;
  use Tk::JPEG;
  my $image = $widget-&gt;Photo('-format' =&gt; 'jpeg', -file =&gt; 'something.jpg');</code></pre><h2>DESCRIPTION</h2>
<p>This is an extension for Tk which supplies JPEG format loader for Photo image type.</p>
<p>JPEG access is via release 5 of the The Independent JPEG Group's (IJG) free JPEG software.</p> <h2>HISTORY</h2>
<p>This extension works for Tk800.015 and later and is by default bundled with Perl/Tk since Tk804.</p> <h2>AUTHOR</h2>
<p>Nick Ing-Simmons &lt;nick@ing-simmons.net&gt;</p> <h2>SEE ALSO</h2>
<p>Tk::Photo.</p>
