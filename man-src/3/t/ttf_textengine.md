---
title: "TTF_TextEngine(3)"
name: "ttf_textengine"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_textengine/"
description: "TTF_TextEngine – A text engine used to create text objects."
---

<p>TTF_TextEngine – A text engine used to create text objects.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
typedef struct TTF_TextEngine TTF_TextEngine;</code></pre><h2>DESCRIPTION</h2>
<p>This is a public interface that can be used by applications and libraries to perform customize rendering with text objects. See &lt;SDL3_ttf/SDL_textengine.h&gt; for details.</p>
<p>There are three text engines provided with the library:</p>

<p>• Drawing to an SDL_Surface, created with</p>
<p><b>TTF_CreateSurfaceTextEngine</b> ()</p>
<p>• Drawing with an SDL 2D renderer, created with</p>
<p><b>TTF_CreateRendererTextEngine</b> ()</p>
<p>• Drawing with the SDL GPU API, created with</p>
<p><b>TTF_CreateGPUTextEngine</b> ()</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL_ttf 3.0.0.</p>
