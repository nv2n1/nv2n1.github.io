---
title: "Imager::Threads(3)"
name: "imager-threads"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-threads/"
description: "Imager::Threads – Imager and threads"
---

<p>Imager::Threads – Imager and threads</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager;
  use threads;
  Imager-&gt;preload;
  threads-&gt;create(...);</code></pre><h2>DESCRIPTION</h2>
<p>Starting from version 0.94 Imager attempts to work safely with perl's &quot;ithreads&quot;.</p>
<p>Previous versions stored some state in global variables, in particular the internal error stack.</p>
<p>However there are some limitations:</p>
<ul> <li>Imager's debug malloc isn't thread safe and will never be. Imager's debug malloc is disabled by default.</li> <li>&quot;libtiff&quot;, which Imager uses for TIFF file support is not thread safe, &quot;Imager::File::TIFF&quot; works around this by single-threading its access to &quot;libtiff&quot;.</li> <li>&quot;giflib&quot;, which Imager uses for GIF support is not thread safe before version 5. &quot;Imager::File::GIF&quot; works around this by single threading its access to &quot;giflib&quot;.</li> <li>&quot;T1Lib&quot;, used by one of Imager's font drivers, is not thread safe. &quot;Imager::Font::T1&quot; works around this by single threading access.</li> <li>killing a thread reading or writing TIFF or GIF files, or using T1 fonts through &quot;Imager::Font::T1&quot; may deadlock other threads when they attempt to read or write TIFF or GIF files, or work with Type 1 fonts.</li> <li>Fill, font, color or I/O layer objects created in one thread are not valid for use in child threads. If you manage to duplicate such an object in another thread, you get to keep both pieces when it breaks.</li>
</ul>
<p>Note that if you have another module using &quot;libtiff&quot;, &quot;giflib&quot; or &quot;t1lib&quot; it may interact with Imager's use of those libraries in a threaded environment, since there's no way to co-ordinate access to the global information &quot;libtiff&quot;, &quot;giflib&quot; and &quot;t1lib&quot; maintain.</p>
<p>Imager currently doesn't use threads itself, except for testing its threads support.</p> <h2>SEE ALSO</h2>
<p>Imager, &quot;threads&quot;</p> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tony@cpan.org&gt;</p>
