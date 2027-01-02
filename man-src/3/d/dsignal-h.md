---
title: "dsignal.h(3)"
name: "dsignal-h"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dsignal-h/"
description: "dsignal.h – Contains the API for serializing signals to a pipe for usage with select() or poll()."
---

<p>dsignal.h – Contains the API for serializing signals to a pipe for usage with select() or poll().</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>int daemon_signal_init (int s,...) Installs signal handlers for the specified signals. int daemon_signal_install (int s) Install a signal handler for the specified signal. void daemon_signal_done (void) Free resources of signal handling, should be called before daemon exit. int daemon_signal_next (void) Return the next signal received. int daemon_signal_fd (void) Return the file descriptor the daemon should select() on for reading.</p><h2>Detailed Description</h2>
<p>Contains the API for serializing signals to a pipe for usage with select() or poll().</p>
<p>You should register all signals you wish to handle with select() in your main loop with <b>daemon_signal_init()</b> or <b>daemon_signal_install()</b>. After that you should sleep on the file descriptor returned by <b>daemon_signal_fd()</b> and get the next signal received with <b>daemon_signal_next()</b>. You should call <b>daemon_signal_done()</b> before exiting.</p>
<p>Definition in file <b>dsignal.h</b>.</p> <h2>Function Documentation</h2> <h3>void daemon_signal_done (void )</h3>
<p>Free resources of signal handling, should be called before daemon exit.</p>
<p><b>Examples</b> <br/> <b>testd.c</b>.</p> <h3>int daemon_signal_fd (void )</h3>
<p>Return the file descriptor the daemon should select() on for reading. Whenever the descriptor is ready you should call <b>daemon_signal_next()</b> to get the next signal queued.</p>
<p><b>Returns</b></p>
<p>The file descriptor or negative on failure</p>
<p><b>Examples</b> <br/> <b>testd.c</b>.</p> <h3>int daemon_signal_init (int s, ...)</h3>
<p>Installs signal handlers for the specified signals.</p>
<p><b>Parameters</b></p>
<p><i>s,...</i> The signals to install handlers for. The list should be terminated by 0</p>
<p><b>Returns</b></p>
<p>zero on success, nonzero on failure</p>
<p><b>Examples</b> <br/> <b>testd.c</b>.</p> <h3>int daemon_signal_install (int s)</h3>
<p>Install a signal handler for the specified signal.</p>
<p><b>Parameters</b></p>
<p><i>s</i> The signalto install handler for</p>
<p><b>Returns</b></p>
<p>zero onsuccess,nonzero on failure</p> <h3>int daemon_signal_next (void )</h3>
<p>Return the next signal received. This function will not block. Instead it returns 0 if no signal is queued.</p>
<p><b>Returns</b></p>
<p>The next queued signal if one is queued, zero if none is queued, negative on failure.</p>
<p><b>Examples</b> <br/> <b>testd.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libdaemon from the source code.</p>
