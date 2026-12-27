---
title: "SDL_GetAndroidJNIEnv(3)"
name: "sdl_getandroidjnienv"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getandroidjnienv/"
description: "SDL_GetAndroidJNIEnv – Get the Android Java Native Interface Environment of the current thread."
---

<p>SDL_GetAndroidJNIEnv – Get the Android Java Native Interface Environment of the current thread.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
void * SDL_GetAndroidJNIEnv(void);</code></pre><h2>DESCRIPTION</h2>
<p>This is the JNIEnv one needs to access the Java virtual machine from native code, and is needed for many Android APIs to be usable from C.</p>
<p>The prototype of the function in SDL's code actually declare a void* return type, even if the implementation returns a pointer to a JNIEnv. The rationale being that the SDL headers can avoid including jni.h.</p>
 <h2>RETURN VALUE</h2>
<p>Returns a pointer to Java native interface object (JNIEnv) to which the current thread is attached, or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetAndroidActivity</b>(3)</p>
