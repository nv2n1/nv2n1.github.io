---
title: "Event::MakeMaker(3)"
name: "event-makemaker"
section: "3"
letter: "e"
url: "/docs/linux/man/3-event-makemaker/"
description: "Event::MakeMaker – MakeMaker glue for the C-level Event API"
---

<p>Event::MakeMaker – MakeMaker glue for the C-level Event API</p> <h2>SYNOPSIS</h2>
<pre><code>This is an advanced feature of Event.</code></pre><h2>DESCRIPTION</h2>
<p>For optimal performance, hook into Event at the C-level. You'll need to make changes to your &quot;Makefile.PL&quot; and add code to your &quot;xs&quot; / &quot;c&quot; file(s).</p> <h2>WARNING</h2>
<p>When you hook in at the C-level you get a <i>huge</i> performance gain, but you also reduce the chances that your code will work unmodified with newer versions of &quot;perl&quot; or &quot;Event&quot;. This may or may not be a problem. Just be aware, and set your expectations accordingly.</p> <h2>HOW TO</h2> <h3>Makefile.PL</h3>
<pre>  use Event::MakeMaker qw(event_args);
  # ... set up %args ...
  WriteMakefile(event_args(%args));
</pre> <h3>XS</h3>
<pre>  #include &quot;EventAPI.h&quot;
  BOOT:
    I_EVENT_API(&quot;YourModule&quot;);
</pre> <h3>API (v21)</h3>
<pre> struct EventAPI {
    I32 Ver;
    /* EVENTS */
    void (*queue   )(pe_event *ev);
    void (*start   )(pe_watcher *ev, int repeat);
    void (*now     )(pe_watcher *ev);
    void (*stop    )(pe_watcher *ev, int cancel_events);
    void (*cancel  )(pe_watcher *ev);
    void (*suspend )(pe_watcher *ev);
    void (*resume  )(pe_watcher *ev);
    /* All constructors optionally take a stash and template.  Either
      or both can be NULL.  The template should not be a reference. */
    pe_idle     *(*new_idle  )(HV*, SV*);
    pe_timer    *(*new_timer )(HV*, SV*);
    pe_io       *(*new_io    )(HV*, SV*);
    pe_var      *(*new_var   )(HV*, SV*);
    pe_signal   *(*new_signal)(HV*, SV*);
    /* TIMEABLE */
    void (*tstart)(pe_timeable *);
    void (*tstop)(pe_timeable *);
    /* HOOKS */
    pe_qcallback *(*add_hook)(char *which, void *cb, void *ext_data);
    void (*cancel_hook)(pe_qcallback *qcb);
    /* STATS */
    void (*install_stats)(pe_event_stats_vtbl *esvtbl);
    void (*collect_stats)(int yes);
    pe_ring *AllWatchers;
    /* TYPEMAP */
    SV   *(*watcher_2sv)(pe_watcher *wa);
    void *(*sv_2watcher)(SV *sv);
    SV   *(*event_2sv)(pe_event *ev);
    void *(*sv_2event)(SV *sv);
 };
</pre> <h3>EXAMPLE</h3>
<pre>  static pe_io *X11_ev=0;
  static void x_server_dispatch(void *ext_data)
  { ... }
  if (!X11_ev) {
    X11_ev = GEventAPI-&gt;new_io(0,0);
    X11_ev-&gt;poll = PE_R;
    sv_setpv(X11_ev-&gt;base.desc, &quot;X::Server&quot;);
    X11_ev-&gt;base.callback = (void*) x_server_dispatch;
    X11_ev-&gt;base.ext_data = &lt;whatever&gt;;
    X11_ev-&gt;base.prio = PE_PRIO_NORMAL;
  }
  X11_ev-&gt;fd = x_fd;
  GEventAPI-&gt;resume((pe_event*) X11_ev);
  GEventAPI-&gt;start((pe_event*) X11_ev, 0);
</pre> <h3>BUT I NEED A NEW TYPE OF WATCHER FOR MY INTERGALACTIC INFEROMETER</h3>
<p>I'd prefer not to export the entire Event.h apparatus in favor of minimizing interdependencies. If you really, really need to create a new type of watcher send your problem analysis to the mailing list!</p>
