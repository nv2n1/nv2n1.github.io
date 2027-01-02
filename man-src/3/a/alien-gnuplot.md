---
title: "Alien::Gnuplot(3)"
name: "alien-gnuplot"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-gnuplot/"
description: "Alien::Gnuplot – Find and verify functionality of the gnuplot executable."
---

<p>Alien::Gnuplot – Find and verify functionality of the gnuplot executable.</p> <h2>SYNOPSIS</h2>
<pre><code> package MyGnuplotter;
 use strict;
 use Alien::Gnuplot;
 $gnuplot = $Alien::Gnuplot::executable;
 `$gnuplot &lt; /tmp/plotfile`;
 1;</code></pre><h2>DESCRIPTION</h2>
<p>Alien::Gnuplot verifies existence and sanity of the gnuplot external application. It only declares one access method, &quot;Alien::Gnuplot::load_gnuplot&quot;, which does the actual work and is called automatically at load time. Alien::Gnuplot doesn't have any actual plotting methods - making use of gnuplot, once it is found and verified, is up to you or your client module.</p>
<p>Using Alien::Gnuplot checks for existence of the executable, verifies that it runs properly, and sets several global variables to describe the properties of the gnuplot it found:</p>
<ul> <li>$Alien::Gnuplot::executable <p>gets the path to the gnuplot executable.</p> </li> <li>$Alien::Gnuplot::version <p>gets the self-reported version number of the executable.</p> </li> <li>$Alien::Gnuplot::pl <p>gets the self-reported patch level.</p> </li> <li>@Alien::Gnuplot::terms <p>gets a list of the names of all supported terminal devices.</p> </li> <li>%Alien::Gnuplot::terms <p>gets a key for each supported terminal device; values are the 1-line description from gnuplot. This is useful for testing whether a particular terminal is supported.</p> </li> <li>@Alien::Gnuplot::colors <p>gets a list of the names of all named colors recognized by this gnuplot.</p> </li> <li>%Alien::Gnuplot::colors <p>gets a key for each named color; values are the &quot;#RRGGBB&quot; form of the color. This is useful for decoding colors, or for checking whether a particular color name is recognized. All the color names are lowercase alphanumeric.</p> </li>
</ul>
<p>You can point Alien::Gnuplot to a particular path for gnuplot, by setting the environment variable GNUPLOT_BINARY to the path. Otherwise your path will be searched (using File::Spec) for the executable file.</p>
<p>If there is no executable application in your path or in the location pointed to by GNUPLOT_BINARY, then the module throws an exception. You can also verify that it has not completed successfully, by examining $Alien::Gnuplot::version, which is undefined in case of failure and contains the gnuplot version string on success.</p>
<p>If you think the global state of the gnuplot executable may have changed, you can either reload the module or explicitly call Alien::Gnuplot::load_gnuplot() to force a fresh inspection of the executable.</p> <h2>INSTALLATION STRATEGY</h2>
<p>When you install Alien::Gnuplot, it checks that gnuplot itself is installed as well. If it is not, then Alien::Gnuplot attempts to use one of several common package managers to install gnuplot for you. If it can't find one of those, if dies (and refuses to install), printing a friendly message about how to get gnuplot before throwing an error.</p>
<p>In principle, gnuplot could be automagically downloaded and built, but it is distributed via Sourceforge -- which obfuscates interior links, making such tools surprisingly difficult to write.</p> <h2>CROSS-PLATFORM BEHAVIOR</h2>
<p>On POSIX systems, including Linux and MacOS, Alien::Gnuplot uses fork/exec to invoke the gnuplot executable and asynchronously monitor it for hangs. Microsoft Windows process control is more difficult, so if $^O contains &quot;MSWin32&quot;, a simpler system call is used, that is riskier -- it involves waiting for the unknown executable to complete.</p> <h2>REPOSITORIES</h2>
<p>Gnuplot's main home page is at &lt;https://gnuplot.sourceforge.net/&gt;.</p>
<p>Alien::Gnuplot development is at &lt;https://github.com/drzowie/Alien-Gnuplot&gt;.</p>
<p>A major client module for Alien::Gnuplot is PDL::Graphics::Gnuplot, which can be found at &lt;https://github.com/PDLPorters/PDL-Graphics-Gnuplot&gt;. PDL is at &lt;https://pdl.perl.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Craig DeForest &lt;craig@deforest.org&gt;</p>
<p>(with special thanks to Chris Marshall, Juergen Mueck, and Sisyphus for testing and debugging on the Microsoft platform)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2013 Craig DeForest</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
