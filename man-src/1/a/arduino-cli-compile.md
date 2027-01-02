---
title: "arduino-cli-compile(1)"
name: "arduino-cli-compile"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arduino-cli-compile/"
description: "arduino-cli-compile – Compiles Arduino sketches."
---

<p>arduino-cli-compile – Compiles Arduino sketches.</p>

 <h2>SYNOPSIS</h2>
<pre><code>arduino-cli compile [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Compiles Arduino sketches.</p>

 <h2>OPTIONS</h2>
<p><b>--board-options</b>=[] 	List of board options separated by commas. Or can be used multiple times for multiple options.</p>

<p><b>--build-path</b>=&quot;&quot; 	Path where to save compiled files. If omitted, a directory will be created in the default temporary path of your OS.</p>

<p><b>--build-property</b>=[] 	Override a build property with a custom value. Can be used multiple times for multiple properties.</p>

<p><b>--clean</b>[=false] 	Optional, cleanup the build folder and do not use any cached build.</p>

<p><b>--discovery-timeout</b>=1s 	Max time to wait for port discovery, e.g.: 30s, 1m</p>

<p><b>--dump-profile</b>[=false] 	Create and print a profile configuration from the build.</p>

<p><b>--encrypt-key</b>=&quot;&quot; 	The name of the custom encryption key to use to encrypt a binary during the compile process. Used only by the platforms that support it.</p>

<p><b>-e</b>, <b>--export-binaries</b>[=false] 	If set built binaries will be exported to the sketch folder.</p>

<p><b>-b</b>, <b>--fqbn</b>=&quot;&quot; 	Fully Qualified Board Name, e.g.: arduino:avr:uno</p>

<p><b>-h</b>, <b>--help</b>[=false] 	help for compile</p>

<p><b>-j</b>, <b>--jobs</b>=0 	Max number of parallel compiles. If set to 0 the number of available CPUs cores will be used.</p>

<p><b>--keys-keychain</b>=&quot;&quot; 	The path of the dir to search for the custom keys to sign and encrypt a binary. Used only by the platforms that support it.</p>

<p><b>--libraries</b>=[] 	Path to a collection of libraries. Can be used multiple times or entries can be comma separated.</p>

<p><b>--library</b>=[] 	Path to a single library’s root folder. Can be used multiple times or entries can be comma separated.</p>

<p><b>--only-compilation-database</b>[=false] 	Just produce the compilation database, without actually compiling. All build commands are skipped except pre* hooks.</p>

<p><b>--optimize-for-debug</b>[=false] 	Optional, optimize compile output for debugging, rather than for release.</p>

<p><b>--output-dir</b>=&quot;&quot; 	Save build artifacts in this directory.</p>

<p><b>-p</b>, <b>--port</b>=&quot;&quot; 	Upload port address, e.g.: COM3 or /dev/ttyACM2</p>

<p><b>--preprocess</b>[=false] 	Print preprocessed code to stdout instead of compiling.</p>

<p><b>-m</b>, <b>--profile</b>=&quot;&quot; 	Sketch profile to use</p>

<p><b>-P</b>, <b>--programmer</b>=&quot;&quot; 	Programmer to use, e.g: atmel_ice</p>

<p><b>-l</b>, <b>--protocol</b>=&quot;&quot; 	Upload port protocol, e.g: serial</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	Optional, suppresses almost every output.</p>

<p><b>--show-properties</b>[=&quot;disabled&quot;] 	Show build properties. The properties are expanded, use &quot;--show-properties=unexpanded&quot; if you want them exactly as they are defined.</p>

<p><b>--sign-key</b>=&quot;&quot; 	The name of the custom signing key to use to sign a binary during the compile process. Used only by the platforms that support it.</p>

<p><b>-u</b>, <b>--upload</b>[=false] 	Upload the binary after the compilation.</p>

<p><b>-v</b>, <b>--verbose</b>[=false] 	Optional, turns on verbose mode.</p>

<p><b>-t</b>, <b>--verify</b>[=false] 	Verify uploaded binary after the upload.</p>

<p><b>--warnings</b>=&quot;none&quot; 	Optional, can be: none, default, more, all. Used to tell gcc which warning level to use (-W flag).</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--additional-urls</b>=[] 	Comma-separated list of additional URLs for the Boards Manager.</p>

<p><b>--config-dir</b>=&quot;&quot; 	Sets the default data directory (Arduino CLI will look for configuration file in this directory).</p>

<p><b>--config-file</b>=&quot;&quot; 	The custom config file (if not specified the default will be used).</p>

<p><b>--json</b>[=false] 	Print the output in JSON format.</p>

<p><b>--log</b>[=false] 	Print the logs on the standard output.</p>

<p><b>--log-file</b>=&quot;&quot; 	Path to the file where logs will be written.</p>

<p><b>--log-format</b>=&quot;text&quot; 	The output format for the logs, can be: text, json</p>

<p><b>--log-level</b>=&quot;info&quot; 	Messages with this level and above will be logged. Valid levels are: trace, debug, info, warn, error, fatal, panic</p>

<p><b>--no-color</b>[=false] 	Disable colored output.</p>

 <h2>EXAMPLE</h2>
<pre>  debian/build/bin/arduino-cli compile -b arduino:avr:uno /home/user/Arduino/MySketch
  debian/build/bin/arduino-cli compile -b arduino:avr:uno --build-property &quot;build.extra_flags=\&quot;-DMY_DEFINE=\&quot;hello world\&quot;\&quot;&quot; /home/user/Arduino/MySketch
  debian/build/bin/arduino-cli compile -b arduino:avr:uno --build-property &quot;build.extra_flags=-DPIN=2 \&quot;-DMY_DEFINE=\&quot;hello world\&quot;\&quot;&quot; /home/user/Arduino/MySketch
  debian/build/bin/arduino-cli compile -b arduino:avr:uno --build-property build.extra_flags=-DPIN=2 --build-property &quot;compiler.cpp.extra_flags=\&quot;-DSSID=\&quot;hello world\&quot;\&quot;&quot; /home/user/Arduino/MySketch
</pre>

 <h2>SEE ALSO</h2>
<p><b>arduino-cli(1)</b></p>

 <h2>HISTORY</h2>
<p>15-Aug-2026 Auto generated by spf13/cobra</p>
