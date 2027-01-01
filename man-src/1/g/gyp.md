---

title: "gyp(1)"
name: "gyp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gyp/"
description: "gyp – cross-platform makefile generator for Chromium"
---

<p>gyp – cross-platform makefile generator for Chromium</p> <h2>SYNOPSIS</h2>
<pre><code>gyp [options] [build_file...]</code></pre><h2>DESCRIPTION</h2>
<p>Uses the specified build files to generate build scripts or project files in the current platform’s native format. If no build file is specified, all files in the current directory with a .gyp suffix are used.</p> <h2>OPTIONS</h2>
<p>-D&lt;variable&gt;=&lt;value&gt;</p>
<p>Provide a default value for the given variable. This supplements settings from the <i>GYP_DEFINES</i> environment variable, which should be a space-separated list of &lt;variable&gt;=&lt;value&gt; pairs.</p>
<p>-f&lt;format&gt;[(,&lt;format&gt;)...], --format=&lt;format&gt;[(,&lt;format&gt;)...]</p>
<p>Generate output in the formats listed. Valid formats include make (GNU makefile), xcode (Xcode project file), msvs (Visual Studio project file), scons (SCons rule set), and gypd (<i>gyp</i> input, for debugging).</p><p>Defaults to the value of the <i>GYP_GENERATORS</i> environment variable, which should be a comma-separated list of formats, or the platform’s native format if unset (<i>xcode</i> for Mac OS X, <i>msvs</i> for Windows, including Cygwin, <i>make</i> for other Unix).</p> <p>-I&lt;path&gt;, --include=&lt;path&gt;</p>
<p>Implicitly include the contents of the <i>&lt;path&gt;</i> file in all loaded .gyp files.</p>
<p>--depth=&lt;path&gt;</p>
<p>For Chromium, the gyp &quot;depth&quot; variable should always be a relative path to Chromium’s top-level src directory. This option allows one to specify a path the DEPTH variable should be set relative to.</p><p>Defaults to the first directory named src found as an ancestor of one of the build files passed on the command line.</p> <p>-d&lt;debug mode&gt;, --debug=&lt;debug mode&gt;</p>
<p>Turn on debugging output. Valid debugging modes include &quot;general&quot; to list options used, &quot;variables&quot; to trace variable expansion, and &quot;includes&quot; to trace build file include directives.</p>
<p>-S&lt;suffix&gt;, --suffix=&lt;suffix&gt;</p>
<p>Insert the specified string in the names of generated files before the standard extension. For example, with the <i>make</i> backend and a suffix of &quot;.foo&quot;, <i>gyp</i> will write the main makefile to Makefile.foo and target-specific snippets to target.foo.mk.</p>
<p>-G&lt;flag&gt;=&lt;value&gt;</p>
<p>Set a &quot;generator flag&quot;, which is an option specific to the particular output format. All generator flags have names beginning with the name of the output format. This supplements the <i>GYP_GENERATOR_FLAGS</i> environment variable, which should be a space-separated list of &lt;flag&gt;=&lt;value&gt; pairs.</p>
<p>--generator-output=&lt;dir&gt;</p>
<p>Write the generated build files under the &lt;dir&gt; directory and adjust paths accordingly. This allows building in a separate directory from the source files.</p><p>This overrides the <i>GYP_GENERATOR_OUTPUT</i> environment variable.</p> <p>--ignore-environment</p>
<p>Do not read options from environment variables.</p>
<p>--check</p>
<p>Take extra time to verify the syntax of each <i>build_file</i>.</p>
<p>--parallel</p>
<p>Use multiprocessing for speed (experimental).</p>
<p>--toplevel-dir=&lt;dir&gt;</p>
<p>Directory to use as the root of the source tree.</p>
<p>--build=&lt;configs&gt;</p>
<p>Configuration for build after project generation.</p>
<p>--no-circular-check</p>
<p>Disable the check for circular relationships between .gyp files. These relationships should not exist, but they’ve only been observed to be harmful with the Xcode output format. Chromium’s .gyp files currently have some circular relationships on non-Mac platforms, so this option allows the strict behavior to be used on Macs and the lenient behavior to be used elsewhere.</p><p>This option is likely to be removed once all circular relationships in Chromium are eliminated.</p> <h2>ENVIRONMENT</h2>
<p>GYP_DEFINES, GYP_GENERATORS, GYP_GENERATOR_FLAGS, GYP_GENERATOR_OUTPUT</p>
<p>See the -D, --format, -G, and --generator-output options.</p> <h2>FILES</h2>
<p>~/.gyp/include.gypi</p>
<p>Implicitly included before anything else in every .gyp file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-qmake/">qmake</a></b>(1), <b><a href="/docs/linux/man/1-cmake/">cmake</a></b>(1)</p>
