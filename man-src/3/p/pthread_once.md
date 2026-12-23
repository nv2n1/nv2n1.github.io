---
title: "pthread_once(3)"
name: "pthread_once"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_once/"
description: "pthread_once – once-only initialization"
---

<p>pthread_once – once-only initialization</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
pthread_once_t once_control =
    PTHREAD_ONCE_INIT;
int pthread_once(pthread_once_t *once_control,
    typeof(void (void)) *init_routine;</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of <b>pthread_once</b>() is to ensure that a piece of initialization code is executed at most once. The <i>once_control</i> argument points to a static or extern variable statically initialized to <b>PTHREAD_ONCE_INIT</b>.</p>
<p>The first time <b>pthread_once</b>() is called with a given <i>once_control</i> argument, it calls <i>init_routine</i> with no argument and changes the value of the <i>once_control</i> variable to record that initialization has been performed. Subsequent calls to <b>pthread_once</b>() with the same <i>once_control</i> argument do nothing.</p> <h2>RETURN VALUE</h2>
<p><b>pthread_once</b>() always returns 0.</p> <h2>ERRORS</h2>
<p>None.</p>
