---
title: "pipewire-aes67(1)"
name: "pipewire-aes67"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pipewire-aes67/"
description: "pipewire – The PipeWire media server"
---

<p>pipewire – The PipeWire media server</p>
 <h2>SYNOPSIS</h2>
<pre><code>pipewire [options]</code></pre><h2>DESCRIPTION</h2>
<p>PipeWire is a service that facilitates sharing of multimedia content between devices and applications.</p>

<p>The <b>pipewire</b> daemon reads a config file that is further documented in <b><a href="/docs/linux/man/5-pipewire-conf/">pipewire.conf</a>(5)</b> manual page.</p>
 <h2>OPTIONS</h2>
<p><b>-h | --help</b></p>
<p>Show help.</p>
<p><b>-v | --verbose</b></p>
<p>Increase the verbosity by one level. This option may be specified multiple times.</p>
<p><b>--version</b></p>
<p>Show version information.</p>
<p><b>-c | --config=FILE</b></p>
<p>Load the given config file (Default: pipewire.conf).</p>
<p><b>-P | --properties=PROPS</b></p>
<p>Add the given properties as a SPA JSON object to the context.</p> <h2>RUNTIME SETTINGS</h2>
<p>A PipeWire daemon will also expose a settings metadata object that can be used to change some settings at runtime.</p>

<p>Normally these settings can bypass any of the restrictions listed in the config options above, such as quantum and samplerate values.</p>

<p>The settings can be modified using <b><a href="/docs/linux/man/1-pw-metadata/">pw-metadata</a>(1)</b>:</p>

<pre>pw-metadata -n settings                  # list settings
pw-metadata -n settings 0                # list server settings
pw-metadata -n settings 0 log.level 2    # modify a server setting
</pre>
<p><b>log.level = INTEGER</b></p>
<p>Change the log level of the PipeWire daemon.</p>
<p><b>clock.rate = INTEGER</b></p>
<p>The default samplerate.</p>
<p><b>clock.allowed-rates = [ RATE1 RATE2... ]</b></p>
<p>The allowed samplerates.</p>
<p><b>clock.force-rate = INTEGER</b></p>
<p>Temporarily forces the graph to operate in a fixed sample rate. Both DSP processing and devices will switch to the new rate immediately. Running streams (PulseAudio, native and ALSA applications) will automatically resample to match the new rate.</p>
<p>Set the value to 0 to allow the sample rate to vary again.</p> <p><b>clock.quantum = INTEGER</b></p>
<p>The default quantum (buffer size).</p>
<p><b>clock.min-quantum = INTEGER</b></p>
<p>Smallest quantum to be used.</p>
<p><b>clock.max-quantum = INTEGER</b></p>
<p>Largest quantum to be used.</p>
<p><b>clock.force-quantum = INTEGER</b></p>
<p>Temporarily force the graph to operate in a fixed quantum.</p>
<p>Set the value to 0 to allow the quantum to vary again.</p> <h2>ENVIRONMENT VARIABLES</h2> <h3>Socket directories</h3>
<p><b>PIPEWIRE_RUNTIME_DIR </b></p>  <p><b>XDG_RUNTIME_DIR </b></p>  <p><b>USERPROFILE </b></p>
<p>Used to find the PipeWire socket on the server (and native clients).</p>
<p><b>PIPEWIRE_CORE </b></p>
<p>Name of the socket to make.</p>
<p><b>PIPEWIRE_REMOTE </b></p>
<p>Name of the socket to connect to.</p>
<p><b>PIPEWIRE_DAEMON </b></p>
<p>If set to true then the process becomes a new PipeWire server.</p> <h3>Config directories, config file name and prefix</h3>
<p><b>PIPEWIRE_CONFIG_DIR </b></p>  <p><b>XDG_CONFIG_HOME </b></p>  <p><b>HOME </b></p>
<p>Used to find the config file directories.</p>
<p><b>PIPEWIRE_CONFIG_PREFIX </b></p>  <p><b>PIPEWIRE_CONFIG_NAME </b></p>
<p>Used to override the application provided config prefix and config name.</p>
<p><b>PIPEWIRE_NO_CONFIG </b></p>
<p>Enables (false) or disables (true) overriding on the default configuration.</p> <h3>Context information</h3>
<p>As part of a client context, the following information is collected from environment variables and placed in the context properties:</p>

<p><b>LANG </b></p>
<p>The current language in application.language.</p>
<p><b>XDG_SESSION_ID </b></p>
<p>Set as the application.process.session-<b>id</b><b> property.</b></p>
<p><b>DISPLAY </b></p>
<p>Is set as the window.x11.display property.</p> <h3>Modules</h3>
<p><b>PIPEWIRE_MODULE_DIR </b></p>
<p>Sets the directory where to find PipeWire modules.</p>
<p><b>SPA_SUPPORT_LIB </b></p>
<p>The name of the SPA support lib to load. This can be used to switch to an alternative support library, for example, to run on the EVL realtime kernel.</p> <h3>Logging options</h3>
<p><b>JOURNAL_STREAM </b></p>
<p>Is used to parse the stream used for the journal. This is usually configured by systemd.</p>
<p><b>PIPEWIRE_LOG_LINE </b></p>
<p>Enables the logging of line numbers. Default true.</p>
<p><b>PIPEWIRE_LOG_TIMESTAMP </b></p>
<p>Logging timestamp type: &quot;local&quot;, &quot;monotonic&quot;, &quot;realtime&quot;, &quot;none&quot;. Default &quot;local&quot;.</p>
<p><b>PIPEWIRE_LOG </b></p>
<p>Specifies a log file to use instead of the default logger.</p>
<p><b>PIPEWIRE_LOG_SYSTEMD </b></p>
<p>Enables the use of systemd for the logger, default true.</p> <h3>Other settings</h3>
<p><b>PIPEWIRE_CPU </b></p>
<p>Selects the CPU and flags. This is a bitmask of any of the <b>CPU</b> flags</p>
<p><b>PIPEWIRE_VM </b></p>
<p>Selects the Virtual Machine PipeWire is running on. This can be any of the <b>VM</b> types.</p>
<p><b>DISABLE_RTKIT </b></p>
<p>Disables the use of RTKit or the Realtime Portal for realtime scheduling.</p>
<p><b>NO_COLOR </b></p>
<p>Disables the use of colors in the console output.</p> <h3>Debugging options</h3>
<p><b>PIPEWIRE_DLCLOSE </b></p>
<p>Enables (true) or disables (false) the use of dlclose when a shared library is no longer in use. When debugging, it might make sense to disable dlclose to be able to get debugging symbols from the object.</p> <h3>Stream options</h3>
<p><b>PIPEWIRE_NODE </b></p>
<p>Makes a stream connect to a specific object.serial or node.name.</p>
<p><b>PIPEWIRE_PROPS </b></p>
<p>Adds extra properties to a stream or filter.</p>
<p><b>PIPEWIRE_QUANTUM </b></p>
<p>Forces a specific rate and buffer-size for the stream or filter.</p>
<p><b>PIPEWIRE_LATENCY </b></p>
<p>Sets a specific latency for a stream or filter. This is only a suggestion but the configured latency will not be larger.</p>
<p><b>PIPEWIRE_RATE </b></p>
<p>Sets a rate for a stream or filter. This is only a suggestion. The rate will be switched when the graph is idle.</p>
<p><b>PIPEWIRE_AUTOCONNECT </b></p>
<p>Overrides the default stream autoconnect settings.</p> <h3>Plugin options</h3>
<p><b>SPA_PLUGIN_DIR </b></p>
<p>Is used to locate SPA plugins.</p>
<p><b>SPA_DATA_DIR </b></p>
<p>Is used to locate plugin specific config files. This is used by the bluetooth plugin currently to locate the quirks database.</p>
<p><b>SPA_DEBUG </b></p>
<p>Set the log level for SPA plugins. This is usually controlled by the PIPEWIRE_DEBUG variable when the plugins are managed by PipeWire but some standalone tools (like spa-inspect) uses this variable.</p>
<p><b>ACP_BUILDDIR </b></p>
<p>If set, the ACP profiles are loaded from the builddir.</p>
<p><b>ACP_PATHS_DIR </b></p>  <p><b>ACP_PROFILES_DIR </b></p>
<p>Used to locate the ACP paths and profile directories respectively.</p>
<p><b>LADSPA_PATH </b></p>
<p>Comma separated list of directories where the ladspa plugins can be found.</p>
<p><b>LIBJACK_PATH </b></p>
<p>Directory where the jack1 or jack2 libjack.so can be found.</p> <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b>pw-top(1)</b>, <b>pw-dump(1)</b>, <b><a href="/docs/linux/man/1-pw-mon/">pw-mon</a>(1)</b>, <b><a href="/docs/linux/man/1-pw-cat/">pw-cat</a>(1)</b>, <b><a href="/docs/linux/man/1-pw-cli/">pw-cli</a>(1)</b>, <b>libpipewire-modules(7)</b></p>
