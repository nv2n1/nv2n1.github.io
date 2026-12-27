---
title: "SDL_GetAndroidActivity(3)"
name: "sdl_getandroidactivity"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getandroidactivity/"
description: "SDL_GetAndroidActivity – Retrieve the Java instance of the Android activity class."
---

<p>SDL_GetAndroidActivity – Retrieve the Java instance of the Android activity class.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
void * SDL_GetAndroidActivity(void);</code></pre><h2>DESCRIPTION</h2>
<p>The prototype of the function in SDL's code actually declares a void* return type, even if the implementation returns a jobject. The rationale being that the SDL headers can avoid including jni.h.</p>
<p>The jobject returned by the function is a local reference and must be released by the caller. See the PushLocalFrame() and PopLocalFrame() or DeleteLocalRef() functions of the Java native interface:</p>
<p>https://docs.oracle.com/javase/1.5.0/docs/guide/jni/spec/functions.html</p>
 <h2>RETURN VALUE</h2>
<p>Returns the jobject representing the instance of the Activity class of the Android application, or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetAndroidJNIEnv</b>(3)</p>
