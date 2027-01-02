---
title: "EV::MakeMaker(3)"
name: "ev-makemaker"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ev-makemaker/"
description: "EV::MakeMaker – MakeMaker glue for the C-level EV API"
---

<p>EV::MakeMaker – MakeMaker glue for the C-level EV API</p> <h2>SYNOPSIS</h2>
<pre><code>This allows you to access some libevent functionality from other perl modules.</code></pre><h2>DESCRIPTION</h2>
<p>For optimal performance, hook into EV at the C-level. You'll need to make changes to your &quot;Makefile.PL&quot;, load &quot;EV&quot; in your &quot;pm&quot; file and add code to your &quot;xs&quot; / &quot;c&quot; file(s).</p> <h2>HOW TO</h2> <h3>Makefile.PL</h3>
<pre>  use EV::MakeMaker qw(ev_args);
  # ... set up %args ...
  WriteMakefile (ev_args (%args));
</pre> <h3>extension.pm</h3>
<pre>  use EV (); # imports optional
</pre> <h3>extension.xs</h3>
<pre>  #include &quot;EVAPI.h&quot;
  [...]
  BOOT:
    I_EV_API (HvNAME (GvSTASH (CvGV (cv))));
</pre> <h2>API</h2>
<p>See the EVAPI.h &lt;http://cvs.schmorp.de/EV/EV/EVAPI.h&gt; header, which you should include instead of <i>ev.h</i>.</p>
<p>In short, all the functions and macros from <i>ev.h</i> should work, except that the trailing underscore macros (&quot;EV_A_&quot;, &quot;EV_DEFAULT_&quot;) are not available (except &quot;EV_P_&quot; :).</p>
<p>Multiplicity is enabled.</p>
<p>The &quot;data&quot; member in each watcher is of type &quot;SV *&quot; and not &quot;void *&quot; (this might change at some point).</p> <h2>EXAMPLE</h2>
<p>The EV::Glib, EV::ADNS and Glib::EV modules all give nice examples on how to use this module.</p>
<p>Here are some <i>.xs</i> fragments taken from EV::ADNS that should get you going:</p>

<pre>  #include &quot;EVAPI.h&quot;
  static ev_prepare pw;
  static ev_idle iw;
  static void
  idle_cb (EV_P_ ev_idle *w, int revents)
  {
    ev_idle_stop (EV_A, w);
  }
  MODULE = ...
  BOOT:
  {
    I_EV_API (&quot;EV::ADNS&quot;);
    ev_prepare_init (&amp;pw, prepare_cb);
    ev_init (&amp;iw, idle_cb); ev_set_priority (&amp;iw, EV_MINPRI);
    ev_idle_start (EV_DEFAULT, &amp;iw);
  }
</pre>
