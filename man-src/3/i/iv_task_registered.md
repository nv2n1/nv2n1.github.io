---

title: "iv_task_registered(3)"
name: "iv_task_registered"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iv_task_registered/"
description: "iv_task_register, iv_task_unregister, iv_task_registered – deal with ivykis tasks"
---

<p>iv_task_register, iv_task_unregister, iv_task_registered – deal with ivykis tasks</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iv.h&gt;
struct iv_task {
        void            *cookie;
        void            (*handler)(void *);
};
void IV_TASK_INIT(struct iv_task *task);
void iv_task_register(struct iv_task *task);
void iv_task_unregister(struct iv_task *task);
int iv_task_registered(const struct iv_task *task);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>iv_task_register</b> and <b>iv_task_unregister</b> register, respectively unregister, a task with the current thread's ivykis event loop. <b>iv_task_registered</b> on a task returns true if that task is currently registered with ivykis.</p>
<p>A task is like a timer, but with an immediate timeout. When a task is registered, unless it is unregistered again first, the callback function specified by <b>-&gt;handler</b> is guaranteed to be called once, in the thread that the task was registered in, some time after control returns to the ivykis main loop but before ivykis will sleep for more events, with <b>-&gt;cookie</b> as its first and sole argument. When this happens, the task is transparently unregistered.</p>
<p>Tasks are mainly used for scheduling code for execution where it is not appropriate to directly run that code in the calling context (for example, because the current context might be run as a callback function where the caller expects certain conditions to remain invariant after the callback completes).</p>
<p>The application is allowed to change the <b>-&gt;cookie</b> and <b>-&gt;handler</b> members at any time.</p>
<p>A given <b>struct iv_task</b> can only be registered in one thread at a time, and a task can only be unregistered in the thread that it was registered from.</p>
<p>There is no limit on the number of tasks registered at once.</p>
<p>See <b><a href="/docs/linux/man/3-iv_examples/">iv_examples</a></b>(3) for programming examples.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3), <b><a href="/docs/linux/man/3-iv_examples/">iv_examples</a></b>(3)</p>
