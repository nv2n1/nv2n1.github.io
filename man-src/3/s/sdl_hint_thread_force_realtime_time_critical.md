---
title: "SDL_HINT_THREAD_FORCE_REALTIME_TIME_CRITICAL(3)"
name: "sdl_hint_thread_force_realtime_time_critical"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_thread_force_realtime_time_critical/"
description: "SDL_HINT_THREAD_FORCE_REALTIME_TIME_CRITICAL – Specifies whether SDL_THREAD_PRIORITY_TIME_CRITICAL should be treated as realtime."
---

<p>SDL_HINT_THREAD_FORCE_REALTIME_TIME_CRITICAL – Specifies whether <b>SDL_THREAD_PRIORITY_TIME_CRITICAL</b> should be treated as realtime.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_THREAD_FORCE_REALTIME_TIME_CRITICAL "SDL_THREAD_FORCE_REALTIME_TIME_CRITICAL"</code></pre><h2>DESCRIPTION</h2>
<p>On some platforms, like Linux, a realtime priority thread may be subject to restrictions that require special handling by the application. This hint exists to let SDL know that the app is prepared to handle said restrictions.</p>
<p>On Linux, SDL will apply the following configuration to any thread that becomes realtime:</p>
<p>• The SCHED_RESET_ON_FORK bit will be set on the scheduling policy,</p>
<p>• An RLIMIT_RTTIME budget will be configured to the rtkit specified limit.</p>
<p>• Exceeding this limit will result in the kernel sending SIGKILL to the app, refer to the man pages for more information.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: default platform specific behaviour</p>
<p>• &quot;1&quot;: Force <b>SDL_THREAD_PRIORITY_TIME_CRITICAL</b> to a realtime scheduling policy</p>
<p>This hint should be set before calling <b>SDL_SetCurrentThreadPriority</b>()</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
