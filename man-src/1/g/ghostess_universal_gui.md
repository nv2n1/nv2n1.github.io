---
title: "ghostess_universal_gui(1)"
name: "ghostess_universal_gui"
section: "1"
letter: "g"
url: "/docs/linux/man/1-ghostess_universal_gui/"
description: "ghostess – graphical DSSI plugin host"
---

<p>ghostess – graphical DSSI plugin host</p> <h2>SYNOPSIS</h2>
<pre><code>ghostess [-debug level] [-hostname hostname] [-projdir projdir] [-uuid uuid] [-noauto] [-f cfgfile] [-n] [-chan c] [-conf k v] [-prog b p] [-port p f] soname[:label] [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>ghostess</b> is a DSSI host that listens for MIDI events, delivers them to DSSI synth plugins, and outputs the resulting audio via JACK. <b>ghostess</b> also supports DSSI plugins having audio inputs (effects), LADSPA plugins, and the use of DSSI-style user interfaces with LADSPA plugins. <b>ghostess</b> can host up to 32 plugin instances at one time.</p>
<p>Depending on the compile-time configuration, <b>ghostess</b> will receive MIDI events from ALSA, JACK MIDI, or CoreMIDI. Unless otherwise specified by the <b>-chan</b> option, each plugin instance is sequentially assigned a MIDI channel, wrapping from 15 (zero-based) back to 0 when necessary. Unless <b>-noauto</b> is specified, plugin inputs and outputs are connected sequentially to the available JACK physical input and output ports, respectively, wrapping back to the first port whenever the available ports are exhausted.</p>
<p>At startup, <b>ghostess</b> presents a simple GTK+ user interface. Each plugin instance is represented in a frame, labeled with the plugin name, and containing a MIDI activity indicator and a ´UI´ button. Left-clicking the ´UI´ button will start or hide the plugin's user interface (UI). Right-clicking the ´UI´ button will allowing starting, hiding, showing, or terminating the plugin's UI.</p>
<p>The ´Save Configuration...´ option of <b>ghostess</b>'s ´File´ menu allows saving the current configuration of all plugins to a file. Basically, the file is just a Bourne shell script that can be used to recreate the configuration.</p>
<p><b>ghostess</b> comes with a minimal universal DSSI GUI, <b>ghostess_universal_gui</b>, that can be used with any DSSI or LADSPA plugin. It does not read RDF files or instantiate the plugin, so it's not as full-featured as a universal GUI could be, but it does allow for adjusting DSSI/LADSPA ports, selecting bank and program (for plugins with select_program()), and sending test notes (for plugins with any of the run_synth() functions). If ghostess cannot find a UI for a plugin, and the universal GUI is in the <b>PATH</b>, <b>ghostess</b> will launch it.</p> <h2>OPTIONS</h2>
<p>The following global options are available:</p>
<dl> 
<dt><b>-debug</b><i> level</i></dt> 
<dd>Sets bitfield flags which determine which debugging information is printed. The default <i>level</i> of 1 shows errors only, 0 shows nothing, and -1 shows everything. See ghostess.h for details.</dd> 
<dt><b>-hostname</b><i> hostname</i></dt> 
<dd>Sets <i>hostname</i> as the name <b>ghostess</b> uses for itself, for JACK and ALSA clients and GUI window titles. If a JACK port cannot be created with that name, the PID is appended.</dd> 
<dt><b>-projdir</b><i> projdir</i></dt> 
<dd>Sets the project directory passed to both plugins and UIs to <i>projdir</i>. The default is none.</dd> 
<dt><b>-uuid</b><i> uuid</i></dt> 
<dd>Sets <i>uuid</i> as the UUID used for JACK session management. There is probably no reason to use this outside of a managed session.</dd> 
<dt><b>-noauto</b></dt> 
<dd>Disables automatic connection of plugin outputs to JACK physical outputs.</dd> 
<dt><b>-f</b><i> cfgfile</i></dt> 
<dd>Additional configuration will be read from <i>cfgfile</i>, in the same format as command line options.</dd>
</dl>
<p>For specifying plugin instances, <b>ghostess</b> uses a '[-<i>repetition-count</i>] [<i>options</i>] <i>soname</i>[:<i>label</i>]' format, which may be repeated for multiple instances. The plugin-specific options are:</p>
<dl> 
<dt><b>-</b><i>n</i></dt> 
<dd>Specifies the repitition count, or number of instances, of the following plugin to create, where <i>n</i> is an integer between 1 (the default) and 32.</dd> 
<dt><b>-chan</b><i> c</i></dt> 
<dd>Sets the initial MIDI channel for the following plugin instance to <i>c</i>. Channels are numbered 0 to 15. If the repetition count is more than one, instances are given sequential channels beginning with <i>c</i> and wrapping from 15 to 0. The default is for all instances' MIDI channels to be sequentially numbered, starting from 0.</dd> 
<dt><b>-conf</b><i> k</i><b> </b><i> v</i></dt> 
<dd>Sets configure item key <i>k</i> and value <i>v</i> for the following instance. May be repeated for multiple keys.</dd> 
<dt><b>-prog</b><i> b</i><b> </b><i> p</i></dt> 
<dd>Sets the program change bank <i>b</i> and program <i>p</i> for the following plugin (numbered from 0).</dd> 
<dt><b>-port</b><i> p</i><b> </b><i> f</i></dt> 
<dd>Sets the value of port <i>p</i> to floating point number <i>f</i> for the following plugin. May be repeated for different ports.</dd> 
<dt><i>soname</i></dt> 
<dd>The name of the DSSI or LADSPA plugin library to load, including the ´.so´ suffix. <i>soname</i> may be an absolute path to the library file, or just the filename itself, in which case the DSSI search path is searched (see <b>ENVIRONMENT</b> below).</dd> 
<dt><i>label</i></dt> 
<dd>The label of the DSSI or LADSPA plugin to load from the library <i>soname</i>. If this is omitted, the first plugin in the library is used.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>ghostess</b> will search for plugin shared libraries in the directories specified by the environment variable <b>DSSI_PATH,</b> which is a colon-separated list of directories. If <b>DSSI_PATH</b> is not set, a default search path of <b>/usr/lib/dssi</b>, <b>/usr/local/lib/dssi</b>, and (assuming the environment variable <b>HOME</b> is set,) <b>$HOME/.dssi</b> is used. Note that while <b>ghostess</b> may be used to host LADSPA plugins, the environment variable <b>LADSPA_PATH</b> is not used to search for them.</p> <h2>EXAMPLES</h2>
<p>Assuming <b>DSSI_PATH</b> is correctly set, the command:</p>

<pre>$ ghostess hexter.so
</pre>
<p>will start a single instance of the plugin hexter, listening on MIDI channel 0, with its output connected to the first JACK physical output port.</p>
<p>The command:</p>

<pre>$ ghostess -noauto -chan 2 xsynth-dssi.so -chan 2 xsynth-dssi.so
</pre>
<p>will start two instances of Xsynth-DSSI, both listening on MIDI channel 2, but will not automatically connect the plugin outputs to JACK output ports.</p>
<p>The command:</p>

<pre>$ ghostess -debug -1 -hostname fuzzy -projdir /tmp/proj -2 -conf load
mypatches -prog 0 4 -port 7 0.45 effects.so:fuzz
</pre>
<p>will start two instances of the ´fuzz´ plugin within the <b>effects.so</b> library, using <b>/tmp/proj</b> as the project directory, pass configure key ´load´ with value ´mypatches´ to both instances, set bank 0 and program 4, and set port 7 to 0.45. Assuming it is some sort of effect, the plugins´ inputs and outputs will be automatically connected to the first JACK physical inputs and outputs. Full debugging information will be printed, and <b>fuzzy</b> will be used as the JACK client name.</p> <h2>AUTHOR</h2>
<p><b>ghostess</b> was written by Sean Bolton, who mercilessly mangled code originally written by Chris Cannam and Steve Harris. This manual page was adapted by Sean Bolton from the jack-dssi-host manual page originally by Mark Hymers.</p>
