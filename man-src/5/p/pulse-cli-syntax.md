---
title: "pulse-cli-syntax(5)"
name: "pulse-cli-syntax"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pulse-cli-syntax/"
description: "pulse-cli-syntax – PulseAudio Command Line Interface Syntax"
---

<p>pulse-cli-syntax – PulseAudio Command Line Interface Syntax</p> <h2>SYNOPSIS</h2>
<p>~/.config/pulse/default.pa</p><p>/etc/pulse/default.pa</p><p>/etc/pulse/system.pa</p><h2>DESCRIPTION</h2>
<p>PulseAudio provides a simple command line language used by configuration scripts, the pacmd interactive shell, and the modules module-cli and module-cli-protocol-{unix,tcp}. Empty lines and lines beginning with a hashmark (#) are silently ignored. Several commands are supported.</p>
<p>Note that any boolean arguments can be given positively as '1', 't', 'y', 'true', 'yes' or 'on'. Likewise, negative values can be given as '0', 'f', 'n', 'false', 'no' or 'off'. Case is ignored.</p> <h2>GENERAL COMMANDS</h2>
<dl> 
<dt><b>help</b></dt> 
<dd>Show a quick help on the commands available.</dd>
</dl> <h2>STATUS COMMANDS</h2>
<dl> 
<dt><b>list-modules</b></dt> 
<dd>Show all currently loaded modules with their arguments.</dd> 
<dt><b>list-cards</b></dt> 
<dd>Show all currently registered cards</dd> 
<dt><b>list-sinks</b> or <b>list-sources</b></dt> 
<dd>Show all currently registered sinks (resp. sources).</dd> 
<dt><b>list-clients</b></dt> 
<dd>Show all currently active clients.</dd> 
<dt><b>list-sink-inputs</b> or <b>list-source-outputs</b></dt> 
<dd>Show all currently active inputs to sinks a.k.a. playback streams (resp. outputs of sources a.k.a. recording streams).</dd> 
<dt><b>stat</b></dt> 
<dd>Show some simple statistics about the allocated memory blocks and the space used by them.</dd> 
<dt><b>info</b> or <b>ls</b> or <b>list</b></dt> 
<dd>A combination of all status commands described above (all three commands are synonyms).</dd>
</dl> <h2>MODULE MANAGEMENT</h2>
<dl> 
<dt><b>load-module</b> <i>name</i> [<i>arguments...</i>]</dt> 
<dd>Load a module specified by its name and arguments. For most modules it is OK to be loaded more than once.</dd> 
<dt><b>unload-module</b> <i>index|name</i></dt> 
<dd>Unload a module, specified either by its index in the module list or its name.</dd> 
<dt><b>describe-module</b> <i>name</i></dt> 
<dd>Give information about a module specified by its name.</dd>
</dl> <h2>VOLUME COMMANDS</h2>
<dl> 
<dt><b>set-sink-volume|set-source-volume</b> <i>index|name</i> <i>volume</i></dt> 
<dd>Set the volume of the specified sink (resp. source). You may specify the sink (resp. source) either by its index in the sink/source list or by its name. The volume should be an integer value greater or equal than 0 (muted). Volume 65536 (0x10000) is 'normal' volume a.k.a. 100%. Values greater than this amplify the audio signal (with clipping).</dd> 
<dt><b>set-sink-mute|set-source-mute</b> <i>index|name</i> <i>boolean</i></dt> 
<dd>Mute or unmute the specified sink (resp. source). You may specify the sink (resp. source) either by its index or by its name. The mute value is either 0 (not muted) or 1 (muted).</dd> 
<dt><b>set-sink-input-volume|set-source-output-volume</b> <i>index</i> <i>volume</i></dt> 
<dd>Set the volume of a sink input (resp. source output) specified by its index. The same volume rules apply as with set-sink-volume.</dd> 
<dt><b>set-sink-input-mute|set-source-output-mute</b> <i>index</i> <i>boolean</i></dt> 
<dd>Mute or unmute a sink input (resp. source output) specified by its index. The same mute rules apply as with set-sink-mute.</dd>
</dl> <h2>CONFIGURATION COMMANDS</h2>
<dl> 
<dt><b>set-default-sink|set-default-source</b> <i>index|name</i></dt> 
<dd>Make a sink (resp. source) the default. You may specify the sink (resp. source) by its index in the sink (resp. source) list or by its name. Use the special name @NONE@ to unset the user defined default sink or source. In this case, pulseaudio will return to the default sink or source selection based on priority. <p>Note that defaults may be overridden by various policy modules or by specific stream configurations.</p> </dd> 
<dt><b>set-card-profile</b> <i>index|name</i> <i>profile-name</i></dt> 
<dd>Change the profile of a card.</dd> 
<dt><b>set-sink-port|set-source-port</b> <i>index|name</i> <i>port-name</i></dt> 
<dd>Change the profile of a sink (resp. source).</dd> 
<dt><b>set-port-latency-offset</b> <i>card-index|card-name</i> <i>port-name</i> <i>offset</i></dt> 
<dd>Change the latency offset of a port belonging to the specified card</dd> 
<dt><b>suspend-sink|suspend-source</b> <i>name|index</i> <i>true|false</i></dt> 
<dd>Suspend or resume the specified sink or source (which may be specified either by its name or index), depending whether true (suspend) or false (resume) is passed as last argument. Suspending a sink will pause all playback and suspending a source will pause all capturing. Depending on the module implementing the sink or source this might have the effect that the underlying device is closed, making it available for other applications to use. The exact behaviour depends on the module.</dd> 
<dt><b>suspend</b> <i>boolean</i></dt> 
<dd>Suspend all sinks and sources.</dd>
</dl> <h2>MOVING STREAMS</h2>
<dl> 
<dt><b>move-sink-input|move-source-output</b> <i>index</i> <i>sink-index|sink-name</i></dt> 
<dd>Move sink input (resp. source output) to another sink (resp. source).</dd>
</dl> <h2>PROPERTY LISTS</h2>
<dl> 
<dt><b>update-sink-proplist|update-source-proplist</b> <i>index|name</i> <i>properties</i></dt> 
<dd>Update the properties of a sink (resp. source) specified by name or index. The property is specified as e.g. device.description=&quot;My Preferred Name&quot;</dd> 
<dt><b>update-sink-input-proplist|update-source-output-proplist</b> <i>index</i> <i>properties</i></dt> 
<dd>Update the properties of a sink input (resp. source output) specified by index. The properties are specified as above.</dd>
</dl> <h2>SAMPLE CACHE</h2>
<dl> 
<dt><b>list-samples</b></dt> 
<dd>Lists the contents of the sample cache.</dd> 
<dt><b>play-sample</b> <i>name</i> <i>sink-index|sink-name</i></dt> 
<dd>Play a sample cache entry to a sink.</dd> 
<dt><b>remove-sample</b> <i>name</i></dt> 
<dd>Remove an entry from the sample cache.</dd> 
<dt><b>load-sample</b> <i>name</i> <i>filename</i></dt> 
<dd>Load an audio file to the sample cache.</dd> 
<dt><b>load-sample-lazy</b> <i>name</i> <i>filename</i></dt> 
<dd>Create a new entry in the sample cache, but don't load the sample immediately. The sample is loaded only when it is first used. After a certain idle time it is freed again.</dd> 
<dt><b>load-sample-dir-lazy</b> <i>path</i></dt> 
<dd>Load all entries in the specified directory into the sample cache as lazy entries. A shell globbing expression (e.g. *.wav) may be appended to the path of the directory to add.</dd>
</dl> <h2>KILLING CLIENTS/STREAMS</h2>
<dl> 
<dt><b>kill-client</b> <i>index</i></dt> 
<dd>Remove a client forcibly from the server. There is no protection against the client reconnecting immediately.</dd> 
<dt><b>kill-sink-input|kill-source-output</b> <i>index</i></dt> 
<dd>Remove a sink input (resp. source output) forcibly from the server. This will not remove the owning client or any other streams opened by the same client from the server.</dd>
</dl> <h2>LOG COMMANDS</h2>
<dl> 
<dt><b>set-log-level</b> <i>numeric-level</i></dt> 
<dd>Change the log level.</dd> 
<dt><b>set-log-meta</b> <i>boolean</i></dt> 
<dd>Show source code location in log messages.</dd> 
<dt><b>set-log-target</b> <i>target</i></dt> 
<dd>Change the log target (null, auto, journal, syslog, stderr, file:PATH, newfile:PATH).</dd> 
<dt><b>set-log-time</b> <i>boolean</i></dt> 
<dd>Show timestamps in log messages.</dd> 
<dt><b>set-log-backtrace</b> <i>num-frames</i></dt> 
<dd>Show backtrace in log messages.</dd>
</dl> <h2>MISCELLANEOUS COMMANDS</h2>
<dl> 
<dt><b>play-file</b> <i>filename</i> <i>sink-index|sink-name</i></dt> 
<dd>Play an audio file to a sink.</dd> 
<dt><b>dump</b></dt> 
<dd>Dump the daemon's current configuration in CLI commands.</dd> 
<dt><b>dump-volumes</b></dt> 
<dd>Debug: Shows the current state of all volumes.</dd> 
<dt><b>shared</b></dt> 
<dd>Debug: Show shared properties.</dd> 
<dt><b>send-message</b> <i>recipient</i> <i>message</i> <i>message_parameters</i></dt> 
<dd>Send a message to the specified recipient object. If applicable an additional string containing message parameters can be specified. A string is returned as a response to the message. For available messages see https://cgit.freedesktop.org/pulseaudio/pulseaudio/tree/doc/messaging_api.txt.</dd> 
<dt><b>exit</b></dt> 
<dd>Terminate the daemon. If you want to terminate a CLI connection (&quot;log out&quot;) you might want to use ctrl+d</dd>
</dl> <h2>META COMMANDS</h2>
<p>In addition to the commands described above there are a few meta directives supported by the command line interpreter.</p>
<dl> 
<dt><b>.include</b> <i>filename|folder</i></dt> 
<dd>Executes the commands from the specified script file or in all of the *.pa files within the folder.</dd> 
<dt><b>.fail</b> and <b>.nofail</b></dt> 
<dd>Enable (resp. disable) that following failing commands will cancel the execution of the current script file. This is ignored when used on the interactive command line.</dd> 
<dt><b>.ifexists</b> <i>filename</i></dt> 
<dd>Execute the subsequent block of commands only if the specified file exists. Typically <i>filename</i> indicates a module. Relative paths are resolved using the module directory as the base. By using an absolute path, the existence of other files can be checked as well.</dd> 
<dt><b>.else</b> and <b>.endif</b></dt> 
<dd>A block of commands is delimited by an <b>.else</b> or <b>.endif</b> meta command. Nesting conditional commands is not supported.</dd>
</dl> <h2>AUTHORS</h2>
<p>The PulseAudio Developers &lt;pulseaudio-discuss (at) lists (dot) freedesktop (dot) org&gt;; PulseAudio is available from <b>http://pulseaudio.org/</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-default-pa/">default.pa</a>(5)</b>, <b><a href="/docs/linux/man/1-pacmd/">pacmd</a>(1)</b>, <b><a href="/docs/linux/man/1-pulseaudio/">pulseaudio</a>(1)</b></p>
