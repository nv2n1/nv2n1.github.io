---

title: "jack-dssi-host(1)"
name: "jack-dssi-host"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jack-dssi-host/"
description: "jack-dssi-host – a simple JACK host for DSSI plugins"
---

<p>jack-dssi-host – a simple JACK host for DSSI plugins</p> <h2>SYNOPSIS</h2>
<pre><code>jack-dssi-host [-v] [-a] [-n] [-p &lt;projdir&gt;] [-c &lt;cname&gt;] [-&lt;i&gt;] &lt;libname&gt;[:&lt;label&gt;] [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>jack-dssi-host</b> is a simple DSSI host that listens for MIDI events on an ALSA sequencer port, delivers them to DSSI synth plugins, and outputs the resulting audio via JACK. <br/> <b>jack-dssi-host</b> can host up to 16 instances of DSSI synth plugins, each of which is sequentially assigned a MIDI channel from 1 to 16. Plugin outputs (if `-a' is not specified) are connected sequentially to the available JACK physical output ports, wrapping back to the first JACK port whenever the available ports are exhausted. Plugin user interfaces (UIs) are started for each instance (if '-n' is not specified.) <b>jack-dssi-host</b> will exit when the last plugin UI has exited. <br/> As a special case, if <b>jack-dssi-host</b> is started with a name other than `jack-dssi-host', and if that name (plus an `.so' suffix) can be found in the DSSI_PATH search path (see <b>ENVIRONMENT</b> below) as a valid plugin shared library, and if no further command line arguments are given, then the first plugin in that library will be loaded automatically. This provides a convenient way to run a plugin by simply symlinking the plugin's basename to jack-dssi-host.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Verbose mode.</dd> 
<dt><b>-a</b></dt> 
<dd>Disable automatic connection of outputs to JACK physical outputs.</dd> 
<dt><b>-n</b></dt> 
<dd>Disable automatic starting of plugin user interfaces (UIs).</dd> 
<dt><b>-p &lt;projdir&gt;</b></dt> 
<dd>The project directory to pass to both plugin and UI.</dd> 
<dt><b>-c &lt;cname&gt;</b></dt> 
<dd>The client name to use for ALSA and JACK.</dd> 
<dt><b>-&lt;i&gt;</b></dt> 
<dd>Number of instances of the following plugin to run (max 16 total, default 1).</dd> 
<dt><b>&lt;libname&gt;</b></dt> 
<dd>Name of the DSSI plugin shared library (.so) to load. This may be an absolute path to the library file, or just the filename itself, in which case the DSSI search path is searched (see ENVIRONMENT below).</dd> 
<dt><b>&lt;label&gt;</b></dt> 
<dd>the label of the plugin to load from the library. If this is omitted, the first plugin in the library is used.</dd> 
<dt><b>[...]</b></dt> 
<dd>Optionally more instance counts, plugins and labels.</dd>
</dl> <h2>EXAMPLE</h2>
<p><b>jack-dssi-host -2 lib1.so -1 lib2.so:fuzzy</b> <br/> Runs two instances of the first plugin found in lib1.so, assigned to MIDI channels 1 and 2 and connected to the first available JACK outputs, and one instance of the &quot;fuzzy&quot; plugin in lib2.so on MIDI channel 3 and connected to the next available JACK output.</p> <h2>ENVIRONMENT</h2>
<p><b>jack-dssi-host</b> will search for plugin shared libraries in the directories specified by the environment variable <b>DSSI_PATH,</b> which is a colon-separated list of directories. If <b>DSSI_PATH</b> is not set, a default search path of /usr/lib/dssi, /usr/local/lib/dssi, and (assuming the environment variable HOME is set,) $HOME/.dssi is used.</p> <h2>AUTHOR</h2>
<p>This manual page was originally created by Mark Hymers from the help text of the application, for the Debian project (but may be freely used by others).</p>
