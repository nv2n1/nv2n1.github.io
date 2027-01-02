---
title: "mapscroller(6)"
name: "mapscroller"
section: "6"
letter: "m"
url: "/docs/linux/man/6-mapscroller/"
description: "mapscroller – a slowly-scrolling map of a random place on Earth."
---

<p>mapscroller – a slowly-scrolling map of a random place on Earth.</p> <h2>SYNOPSIS</h2>
<pre><code>mapscroller [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--speed number] [--duration seconds] [--map-level number] [--url-template URL] [--origin LAT/LON] [--no-titles] [--no-arrow] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>A slowly-scrolling map of a random place on Earth. The map images are loaded from openstreetmap.org, or any compatible service.</p>
<p>The Earth is very big, and full of Things.</p>
<p>As you ponder these maps, remember that traffic always expands to fill all available lanes, every car is a policy failure, and the concept of &quot;jaywalking&quot; was invented for profit by auto industry lobbyists in the 1920s.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 30000 (0.03 seconds).</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Scrolling speed. 2.0 means twice as fast, 0.5 means half as fast.</dd> 
<dt><b>--duration <i>seconds</i></b></dt> 
<dd>When in one of the random modes, re-select the map position every N seconds. Default 20 minutes.</dd> 
<dt><b>--map-level <i>number</i></b></dt> 
<dd>Larger numbers are zoomed in more. 5 - 18, default 15.</dd> 
<dt><b>--url-template <i>URL</i></b></dt> 
<dd>The map tile server to use. Default: Open Street Map. You can find others here: <p><i>https://wiki.openstreetmap.org/wiki/Tiles#Servers</i></p> </dd> 
<dt><b>--origin <i>location</i></b></dt> 
<dd>&quot;Random&quot; means a fully random location somewhere on Earth, excluding the oceans. <p>&quot;Random-city&quot; means to select from a built-in list of several hundred major cities. This is the default.</p> <p>Otherwise, this must be a latitude/longitude pair, as floats.</p> </dd> 
<dt><b>--titles | --no-titles</b></dt> 
<dd>Whether to show the current coordinates in the upper left. Default true.</dd> 
<dt><b>--arrow | --no-arrow</b></dt> 
<dd>Whether to show a directional arrow in the middle of the screen. Default true.</dd> 
<dt><b>--fps | --no-fps</b></dt> 
<dd>Whether to show a frames-per-second display at the bottom of the screen.</dd>
</dl> <h2>FILES</h2>
<p>The map tile images are loaded from the network and cached on disk. Up to 20MB of them are retained. Depending on your operating system, the cache directory will be one of:</p>
<pre>        $HOME/.cache/xscreensaver/mapscroller/
        $HOME/tmp/.xscreensaver-mapscroller/
        $HOME/.xscreensaver-mapscroller.cache/
        $HOME/Library/Caches/org.jwz.xscreensaver.mapscroller/</pre> <h2>BUGS</h2>
<p>Some parts of the world are boring.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd> 
<dt><b>HTTP_PROXY, HTTPS_PROXY, http_proxy, or https_proxy</b></dt> 
<dd>to get the default proxy host and port.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b>https://www.openstreetmap.org/</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2022 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p>
<p>OpenStreetMap map data is © OpenStreetMap contributors under the Open Database License.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski.</p>
