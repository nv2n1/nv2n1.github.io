---

title: "globus_thread_once(3)"
name: "globus_thread_once"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_thread_once/"
description: "globus_thread_once – One-time execution"
---

<p>globus_thread_once – One-time execution</p>
<p> <br/> - One-time execution.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>union globus_thread_once_t Thread once structure.</p><h3>Macros</h3><pre><code>#define GLOBUS_THREAD_ONCE_INIT
Thread once initializer value.</code></pre><h3>Functions</h3><p>int globus_thread_once (globus_thread_once_t *once, void(*init_routine)(void)) Execute a function one time.</p><h2>Detailed Description</h2>
<p>One-time execution.</p>
<p>The <b>globus_thread_once_t</b> provides a way for applications and libraries to execute some code exactly one time, independent of the number of threads which attempt to execute it. To use this, statically initialize a <b>globus_thread_once_t</b> control with the value GLOBUS_THREAD_ONCE_INIT, and pass a pointer to a function to execute once, along with the control, to <b>globus_thread_once()</b>.</p> <h2>Function Documentation</h2> <h3>int globus_thread_once (<b>globus_thread_once_t</b> * once, void(* init_routine )(void))</h3>
<p>Execute a function one time. The <b>globus_thread_once()</b> function will execute the function pointed to by its <i>init_routine</i> parameter one time for each unique <b>globus_thread_once_t</b> object passed to it, independent of the number of threads calling it. The <i>once</i> value must be a static value initialized to GLOBUS_THREAD_ONCE_INIT.</p>

<p><b>Parameters</b></p>
<p><i>once</i> A pointer to the value used to govern whether the function passed via the <i>init_routine</i> parameter has executed.
<br/>
<i>init_routine</i> Function to execute one time. It is called with no parameters.</p>
<p><b>Returns</b></p>
<p>On success, <b>globus_thread_once()</b> guarantees that the function pointed to by <i>init_routine</i> has run, and that subsequent calls to <b>globus_thread_once()</b> with the same value of <i>once</i> will not execute that function, and returns GLOBUS_SUCCESS. If an error occurs, <b>globus_thread_once()</b> returns an implementation-specific non-zero error value.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
