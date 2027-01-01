---
title: "sg_drop_privileges(3)"
name: "sg_drop_privileges"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sg_drop_privileges/"
description: "sg_init, sg_snapshot, sg_shutdown, sg_drop_privileges – initialise libstatgrab"
---

<p>sg_init, sg_snapshot, sg_shutdown, sg_drop_privileges – initialise libstatgrab</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;statgrab.h&gt;
void sg_log_init
(const char *properties_pfx, const char *env_name, const char *argv0);
sg_error sg_init
(int ignore_init_errors);
sg_error sg_snapshot
(void);
sg_error sg_shutdown
(void);
sg_error sg_drop_privileges
(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>sg_init</b>() either initialises the statgrab library and sets the initialisation counter to 1, if not already done, or increases the initialisation counter. If called for the first time (in fact: if called when the initialisation counter is 0), the constructor (initialisation routine) of each registered component is invoked, some global variables are initialised, requested mutual exclusion semaphores are initialised and so on. <b>sg_init</b>() is protected by the mutex named &quot;statgrab&quot;.</p>
<p><b>sg_log_init</b>() allows some application-individual logging configuration. It's intended for projects with several applications or commands which might have different appenders. Mind that <b>sg_log_init</b> must be called before <b>sg_init</b>, but after your application initialized logging framework.</p>
<p><b>sg_snapshot</b>() is Win32 only and will probably disappear.</p>
<p><b>sg_shutdown</b>() decrements the initialisation counter. If the counter reaches zero, components' destructors are called, mutual exclusion semaphores (except &quot;statgrab&quot;) are destroyed etc. <b>sg_shutdown</b>() is protected by the mutex named &quot;statgrab&quot;.</p>
<p><b>sg_drop_privileges</b>() drops elevated privileges.</p> <h2>RETURN VALUES</h2>
<p>All functions return a statgrab error code. Either SG_ERROR_NONE when everything was ok or the appropriate error code from an constructor/destructor.</p> <h2>EXAMPLE</h2>
<p>Typical initialization/deinitialization sequence when using with log4cplus:</p>

<pre>static void *l4cplus_initializer;
static void
cleanup_logging(void)
{
       log4cplus_deinitialize(l4cplus_initializer);
}
int
main(int argc, char const *argv[])
{
    l4cplus_initializer = log4cplus_initialize();
    atexit((void (*)(void))cleanup_logging);
    sg_log_init(&quot;saidar&quot;, &quot;SAIDAR_LOG_PROPERTIES&quot;, argv[0]);
    sg_init(1);
    if(sg_drop_privileges() != 0) {
	die(&quot;Failed to drop setuid/setgid privileges&quot;);
    }
    do_something();
    sg_shutdown();
    return 0;
}
      </pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-statgrab/">statgrab</a></b>(3)</p> <h2>WEBSITE</h2>
<p>⟨https://libstatgrab.org/⟩</p>
