---
title: "aghermann(1)"
name: "aghermann"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aghermann/"
description: "Aghermann – a sleep research experiment manager and Achermann et al (1993) model simulator"
---

<p>Aghermann -- a sleep research experiment manager and Achermann et al (1993) model simulator</p> <h2>SYNOPSIS</h2>
<pre><code>aghermann [-l LOG_FILE] [-n] [EXP_ROOT_DIR]</code></pre><h2>DESCRIPTION</h2>
<p><b>Aghermann</b> is a GTK+ program designed to run Process S simulations on Slow-Wave Activity profiles from EEG recordings as outlined in Achermann et al (1993). In this capacity, <b>Aghermann</b> produces a set of sleep homeostat parameters which can be used to describe and differentiate individual sleepers, such as short vs long sleepers, early vs late, etc.</p>
<p>Also provided are general-purpose facilities for displaying EEG and accompanying recordings, such as EOG and EMG, saved in EDF (European Data Format) files (plain EDF as well as EDF+C are supported). These recordings can then be conveniently scored; scores can be imported/exported in plain ASCII. Scoring can be outsourced to external scripts written in lua.</p>
 <h2>COMMAND-LINE OPTIONS</h2>
<p>If run without arguments, your last session will be restored; an experiment located in <i>EXP_ROOT_DIR</i> will be selected otherwise.</p>
<p>With option <b>-n</b> (and an <i>EXP_ROOT_DIR</i>, which is non-optional in this case), the experiment session in that directory will be initialised and immediately closed, upon which <b>Aghermann</b> will exit. No windows will be open and no GTK+ code run; this option was implemented with the idea of running the core structural part of <b>Aghermann</b> under valgrind.</p>
<p>With option <b>-l</b> <i>LOG_FILE</i>, aghermann will write a log of its inner workings to <i>LOG_FILE</i>; if the latter is &quot;-&quot;, stdout is used. By default, (almost all) logging is suppressed.</p>
 <h2>NOTE ON EDF FILE METADATA</h2>
<p>For Aghermann to be able to manage an EDF file, all relevant fields in its header must be filled out correctly, as follows:</p>
<ul> <li><b>patient_id</b> uniquely identifies the subject;</li> <li><b>recording_id</b> identifies the recording session (out of several other such sessions, each containing the same series of episodes) and the individual episode. These two items must appear in one of the following combinations:</li>
</ul> <ul> <li>&quot;Session/Episode&quot;</li> <li>&quot;Session : Episode&quot;</li> <li>&quot;Episode (Session)&quot;</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>recording_date</b> and <b>recording_time</b> must not overlap with other episodes in the same session and not be too far removed from each other (more than 7 days).  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>~/.config/aghermann/sessionrc</i>, contains a list of paths to recent experiment trees.</dt> 
 
<dt><i>./.agherman.conf</i> and <i>./.expdesign.conf</i>, saved settings of the experiment located in</dt> 
<dd>this tree.</dd>
</dl> <h2>SEE ALSO</h2>
<p>edfhed-gtk(1), edfhed(1), edfcat(1).</p>
<p>The project’s git repository is kept on sf.net and also on github.com; more details on the Achermann model as well as on usage and project background can be found at <i>http://johnhommer.com/academic/code/aghermann</i>.</p> <h2>AUTHOR</h2>
<p>Aghermann is written by Andrei Zavada &lt;johnhommer@gmail.com&gt;. Parts of the code have been borrowed from http://exstrom.com (in src/libexstrom); some bare algorithms in libsigfile/mc.* are those found in C# files zipped and posted at code.google.com/p/neuroloopgain.</p>
