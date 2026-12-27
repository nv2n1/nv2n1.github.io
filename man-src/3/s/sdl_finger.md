---
title: "SDL_Finger(3)"
name: "sdl_finger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_finger/"
description: "SDL_Finger – Data about a single finger in a multitouch event."
---

<p>SDL_Finger – Data about a single finger in a multitouch event.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_touch.h&gt;
typedef struct SDL_Finger
{
    SDL_FingerID id;  /**&lt; the finger ID */
    float x;  /**&lt; the x-axis location of the touch event, normalized (0...1) */
    float y;  /**&lt; the y-axis location of the touch event, normalized (0...1) */
    float pressure; /**&lt; the quantity of pressure applied, normalized (0...1) */
} SDL_Finger;</code></pre><h2>DESCRIPTION</h2>
<p>Each touch event is a collection of fingers that are simultaneously in contact with the touch device (so a &quot;touch&quot; can be a &quot;multitouch,&quot; in reality), and this struct reports details of the specific fingers.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetTouchFingers</b>(3)</p>
