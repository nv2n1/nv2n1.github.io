---
title: "SDL::Version(3)"
name: "sdl-version"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-version/"
description: "SDL::Version – SDL Bindings for structure SDL_Version"
---

<p>SDL::Version – SDL Bindings for structure SDL_Version</p> <h2>CATEGORY</h2>
<p>Core, Structure</p> <h2>SYNOPSIS</h2>
<pre><code> use SDL;
 use SDL::Version;
 # print compile-time version
 printf("SDL::version is %d.%d.%d\n", SDL::version-&gt;major,
                                      SDL::version-&gt;minor,
                                      SDL::version-&gt;patch);
 # print linked version
 printf("SDL::linked_version is %d.%d.%d\n", SDL::linked_version-&gt;major,
                                             SDL::linked_version-&gt;minor,
                                             SDL::linked_version-&gt;patch);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;SDL::Version&quot; structure is used by the &quot;SDL::linked_version&quot; function and the &quot;SDL::version&quot; macro. The &quot;SDL::linked_version&quot; function returns the link-time SDL version whereas &quot;SDL::version&quot; returns the compile-time SDL version. <b>Note:</b> This is the SDL version, not the SDL_Perl version. The SDL_Perl version is in $SDL::VERSION.</p> <h2>METHODS</h2> <h3>major</h3>
<p>Returns the major version number.</p> <h3>minor</h3>
<p>Returns the minor version number.</p> <h3>patch</h3>
<p>Returns the patch version number.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
