---
title: "SDL_GetAndroidSDKVersion(3)"
name: "sdl_getandroidsdkversion"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getandroidsdkversion/"
description: "SDL_GetAndroidSDKVersion – Query Android API level of the current device."
---

<p>SDL_GetAndroidSDKVersion – Query Android API level of the current device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
int SDL_GetAndroidSDKVersion(void);</code></pre><h2>DESCRIPTION</h2>
<p>• API level 35: Android 15 (VANILLA_ICE_CREAM)</p>
<p>• API level 34: Android 14 (UPSIDE_DOWN_CAKE)</p>
<p>• API level 33: Android 13 (TIRAMISU)</p>
<p>• API level 32: Android 12L (S_V2)</p>
<p>• API level 31: Android 12 (S)</p>
<p>• API level 30: Android 11 (R)</p>
<p>• API level 29: Android 10 (Q)</p>
<p>• API level 28: Android 9 (P)</p>
<p>• API level 27: Android 8.1 (O_MR1)</p>
<p>• API level 26: Android 8.0 (O)</p>
<p>• API level 25: Android 7.1 (N_MR1)</p>
<p>• API level 24: Android 7.0 (N)</p>
<p>• API level 23: Android 6.0 (M)</p>
<p>• API level 22: Android 5.1 (LOLLIPOP_MR1)</p>
<p>• API level 21: Android 5.0 (LOLLIPOP, L)</p>
<p>• API level 20: Android 4.4W (KITKAT_WATCH)</p>
<p>• API level 19: Android 4.4 (KITKAT)</p>
<p>• API level 18: Android 4.3 (JELLY_BEAN_MR2)</p>
<p>• API level 17: Android 4.2 (JELLY_BEAN_MR1)</p>
<p>• API level 16: Android 4.1 (JELLY_BEAN)</p>
<p>• API level 15: Android 4.0.3 (ICE_CREAM_SANDWICH_MR1)</p>
<p>• API level 14: Android 4.0 (ICE_CREAM_SANDWICH)</p>
<p>• API level 13: Android 3.2 (HONEYCOMB_MR2)</p>
<p>• API level 12: Android 3.1 (HONEYCOMB_MR1)</p>
<p>• API level 11: Android 3.0 (HONEYCOMB)</p>
<p>• API level 10: Android 2.3.3 (GINGERBREAD_MR1)</p>
 <h2>RETURN VALUE</h2>
<p>Returns the Android API level.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
