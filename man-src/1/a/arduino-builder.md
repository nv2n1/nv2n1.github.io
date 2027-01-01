---
title: "arduino-builder(1)"
name: "arduino-builder"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arduino-builder/"
description: "arduino-builder – compiles Arduino sketches"
---

<p><b>arduino-builder</b> - compiles Arduino sketches</p> <h2>SYNOPSIS</h2>
<pre><code>arduino-builder mandatory-arguments [options] sketch</code></pre><h2>DESCRIPTION</h2>
<p>A command line tool for compiling Arduino sketches</p>
<p>This tool is able to parse Arduino Hardware specifications, properly run gcc and produce compiled sketches.</p>
<p>An Arduino sketch differs from a standard C program in that it misses a main (provided by the Arduino core), function prototypes are not mandatory, and libraries inclusion is automagic (you just have to #include them). This tool generates function prototypes and gathers library paths, providing gcc with all the needed -I params.</p> <h2>OPTIONS</h2>
<p>Every time you run this tool, it will create a 'build.options.json' file in build path. It's used to understand if build options (such as hardware folders, fqbn and so on) were changed when compiling the same sketch. If they changed, the whole build path is wiped out. If they didn't change, previous compiled files will be reused if the corresponding source files didn't change as well. You can save this file locally and use it instead of specifying <b>-hardware</b>, <b>-tools</b>, <b>-libraries</b>, <b>-fqbn</b>, <b>-pref</b> and <b>-ide-version</b>.</p> <h3>Mandatory</h3>
<dl> 
<dt><b>-hardware</b> <i>folder</i></dt> 
<dd><i>folder</i> containing Arduino platforms. An example is the 'hardware' folder shipped with the Arduino IDE, or the packages folder created by Arduino Boards Manager. Can be specified multiple times. If conflicting hardware definitions are specified, the last one wins.</dd> 
<dt><b>-tools</b> <i>folder</i></dt> 
<dd><i>folder</i> containing Arduino tools (gcc, avrdude...). An example is the 'hardware/tools' folder shipped with the Arduino IDE, or the packages folder created by Arduino Boards Manager. Can be specified multiple times.</dd> 
<dt><b>-fqbn</b> <i>name</i></dt> 
<dd>Fully Qualified Board Name, e.g.: arduino:avr:uno.</dd>
</dl> <h3>Optional</h3>
<dl> 
<dt><b>-compile</b> | <b>-dump-prefs</b> | <b>-preprocess</b></dt> 
<dd>If omitted, defaults to <b>-compile</b>. <b>dump-prefs</b> will just print all build preferences used, <b>-compile</b> will use those preferences to run the actual compiler, <b>-preprocess</b> will only print preprocessed code to stdout.</dd> 
<dt><b>-libraries</b> <i>folder</i></dt> 
<dd><i>folder</i> containing Arduino libraries. An example is the 'libraries' folder shipped with the Arduino IDE. Can be specified multiple times.</dd> 
<dt><b>-build-path</b> <i>folder</i></dt> 
<dd><i>folder</i> where to save compiled files. If omitted, a folder will be created in the temporary folder specified by your OS.</dd> 
<dt><b>-prefs</b>=<i>key</i>=<i>value</i></dt> 
<dd>It allows you to override some build properties.</dd> 
<dt><b>-warnings</b></dt> 
<dd>Can be &quot;none&quot;, &quot;default&quot;, &quot;more&quot; and &quot;all&quot;. Defaults to &quot;none&quot;. Used to tell gcc which warning level to use (-W flag).</dd> 
<dt><b>-verbose</b></dt> 
<dd>Turns on verbose mode.</dd> 
<dt><b>-quiet</b></dt> 
<dd>Suppresses almost every output.</dd> 
<dt><b>-debug-level</b></dt> 
<dd>Ddefaults to &quot;5&quot;. Used for debugging. Set it to 10 when submitting an issue.</dd> 
<dt><b>-core-api-version</b></dt> 
<dd>Defaults to &quot;10600&quot;. The version of the Arduino IDE which is using this tool.</dd> 
<dt><b>-logger</b></dt> 
<dd>Can be &quot;human&quot;, &quot;humantags&quot; or &quot;machine&quot;. Defaults to &quot;human&quot;. If &quot;humantags&quot; the messages are qualified with a prefix that indicates their level (info, debug, error). If &quot;machine&quot;, messages emitted will be in a format which the Arduino IDE understands and that it uses for I18N.</dd> 
<dt><b>-version</b></dt> 
<dd>If specified, prints version and exits.</dd> 
<dt><b>-build-options-file</b> <i>path</i></dt> 
<dd><i>path</i> to a local build.options.json file, which allows you to omit specifying params such as <b>-hardware</b>, <b>-tools</b>, <b>-libraries</b>, <b>-fqbn</b>, <b>-pref</b> and <b>-ide-version</b>.</dd> 
<dt><b>-vid-pid</b></dt> 
<dd>When specified, VID/PID specific build properties are used, if boards supports them.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-arduino/">arduino</a></b>(1)</p>
