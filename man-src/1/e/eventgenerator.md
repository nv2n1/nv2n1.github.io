---
title: "eventgenerator(1)"
name: "eventgenerator"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eventgenerator/"
description: "eventgenerator – utility applications which can be used together with other MUSIC-aware applications in multi-simulations"
---

<p>contsink, eventcounter, eventgenerator, eventlogger, eventselect, eventsink, eventsource, messagesource, viewevents – utility applications which can be used together with other MUSIC-aware applications in multi-simulations</p> <h2>SYNOPSIS</h2>
<pre><code>contsink [-tdih ]
eventcounter [-tbmh ] n_units prefix [ suffix ]
eventgenerator [-tbfmih ] n_units
eventlogger [-tlbmih ]
eventselect [-th ] n_units units
eventsink [-tmih ] n_units prefix [ suffix ]
eventsource [-tbmih ] n_units prefix [ suffix ]
messagesource [-tbh ] prefix [ suffix ]
viewevents [-tshT ] configfile</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly a set of MUSIC-aware utility applications provided together with MUSIC library.</p>
<p><b>eventcounter</b> receives spikes through a MUSIC input port, counts all spikes for each index and writes the frequencies to a set of files with names <i>prefix rank suffix</i></p>
<p><b>eventgenerator</b> generates spikes from a Poisson distribution.</p>
<p><b>eventlogger</b> logs spikes from a MUSIC port.</p>
<p><b>eventselect</b> receives events from an input port of width <i>n_units </i> and sends events for the subset of id:s specified in the file <i>units</i></p>
<p><b>eventsink</b> receives spikes through a MUSIC input port and writes these to a set of files with names <i>prefix rank suffix</i></p>
<p><b>eventsource</b> reads spikes from a set of files with names <i>prefix rank suffix</i> and propagates these spikes through a MUSIC output port.</p>
<p><b>viewevents</b> reads spikes from a MUSIC input port and displays them as a 3D graphical representation.</p> <h2>OPTIONS</h2>
<p>The utilities follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-b ticks, --maxbuffered ticks</b></dt> 
<dd>Specify maximal amount of data buffered.</dd> 
<dt><b>-f freq, --frequency</b></dt> 
<dd>Specify average frequency (default 10 Hz).</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show usage information.</dd> 
<dt><b>-i, --indextype</b></dt> 
<dd>Select global (default) or local indices. (Used for testing and benchmarking purposes.)</dd> 
<dt><b>-l latency, --acclatency latency</b></dt> 
<dd>Specify acceptable data latency (s).</dd> 
<dt><b>-m type, --imaptype type</b></dt> 
<dd>Select linear (default) or roundrobin index map.</dd> 
<dt><b>-s scaling, --scaletime scaling</b></dt> 
<dd>Specify real time to simulated time scale factor (s). If omitted, the visualization runs at full speed.</dd> 
<dt><b>-t timestep, --timestep timestep</b></dt> 
<dd>Specify time between tick() calls (default 0.01 s).</dd> 
<dt><b>-T title, --title title</b></dt> 
<dd>Specify window title.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>music</b>(1)</p> <h2>AUTHOR</h2>
<p>MUSIC was written by Mikael Djurfeldt and Örjan Ekeberg for INCF. viewevents was written by Johannes Hjorth for INCF.</p>
<p>This manual page was written by Mikael Djurfeldt &lt;mdj@debian.org&gt;, for the Debian project (but may be used by others).</p>
