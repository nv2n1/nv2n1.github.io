---
title: "SDL_HINT_THREAD_PRIORITY_POLICY(3)"
name: "sdl_hint_thread_priority_policy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_thread_priority_policy/"
description: "SDL_HINT_THREAD_PRIORITY_POLICY – A string specifying additional information to use with SDL_SetCurrentThreadPriority."
---

<p>SDL_HINT_THREAD_PRIORITY_POLICY – A string specifying additional information to use with <b>SDL_SetCurrentThreadPriority</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_THREAD_PRIORITY_POLICY "SDL_THREAD_PRIORITY_POLICY"</code></pre><h2>DESCRIPTION</h2>
<p>By default <b>SDL_SetCurrentThreadPriority</b> will make appropriate system changes in order to apply a thread priority. For example on systems using pthreads the scheduler policy is changed automatically to a policy that works well with a given priority. Code which has specific requirements can override SDL's default behavior with this hint.</p>
<p>pthread hint values are &quot;current&quot;, &quot;other&quot;, &quot;fifo&quot; and &quot;rr&quot;. Currently no other platform hint values are defined but may be in the future.</p>
<p>On Linux, the kernel may send SIGKILL to realtime tasks which exceed the distro configured execution budget for rtkit. This budget can be queried through RLIMIT_RTTIME after calling <b>SDL_SetCurrentThreadPriority</b>().</p>
<p>This hint should be set before calling <b>SDL_SetCurrentThreadPriority</b>()</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
