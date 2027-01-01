---
title: "java-wrappers(7)"
name: "java-wrappers"
section: "7"
letter: "j"
url: "/docs/linux/man/7-java-wrappers/"
description: "java-wrappers – capacities shared by java wrapper scripts"
---

<p><b>java-wrappers</b> - capacities shared by java wrapper scripts</p>
 <h2>DESCRIPTION</h2>
<p>Most Java programs are not run directly, but through small shell scripts that take care of various things, such as finding a suitable Java environment and looking for libraries.</p>
<p>To ease the task of the maintainers, they rely on a library providing runtime detection, library detection and other features. This manual page describes the common features of all those scripts, and to which point you can configure them. This is mainly done via environment variables.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p><b>java-wrappers</b> understands some environment variables:</p>

<dl> 
<dt><b>JAVA_CMD</b></dt> 
<dd>The <i>java</i> command that will be run. If this variable is set, it disables all lookup for a java runtime.  </dd> 
<dt><b>JAVA_BINDIR</b></dt> 
<dd>Specifies a directory that will be looked for a <i>java</i> or a <i>jdb</i> executable (depending on the setting of <i>JAVA_DEBUGGER</i>). It has precedence over <i>JAVA_HOME</i> but not over <i>JAVA_CMD</i>.   </dd> 
<dt><b>JAVA_HOME</b></dt> 
<dd>A path to a Java runtime. If this variable is set, all lookup for a Java runtime is disabled, except that if no <i>java</i> executable is found in the path, the command <i>java</i> is used.  </dd> 
<dt><b>JAVA_FLAVOR</b></dt> 
<dd>A probably more easy-to-use version of the <i>JAVA_HOME</i> variable: instead of specifying the full path of the Java runtime, you name it. List of available flavors can be found in the file <i>/usr/lib/java-wrappers/jvm-list.sh</i>. See examples below.   </dd> 
<dt><b>JAVA_DEBUGGER</b></dt> 
<dd>If this is set, the wrapper will try to pick up a Java debugger rather than a Java interpreter. This will fail if the <i>jbd</i> of the runtime found is a stub.  </dd> 
<dt><b>JAVA_CLASSPATH</b></dt> 
<dd>Additional classpath, will have priority over the one found by the wrapper.  </dd> 
<dt><b>JAVA_ARGS</b></dt> 
<dd>Additional arguments to the <i>java</i> command. They will come before all other arguments.  </dd> 
<dt><b>FORCE_CLASSPATH</b></dt> 
<dd>If this variable is set, it will be <b>the only classpath.</b> You'd better know what you are doing.  </dd> 
<dt><b>DEBUG_WRAPPER</b></dt> 
<dd>This is probably the most important variable; if it set, the wrapper will print out useful information as it goes by its business, such as which runtime it did find, and which command is run eventually.  </dd> 
<dt><b>JAVA_JARPATH</b></dt> 
<dd>The path where the wrappers will go looking for <i>jar</i> archives. If not set, the wrapper will look into the default directory, <i>/usr/share/java</i>. <b>Warning :</b> the wrapper will not look anywhere else than in <i>JAVA_JARPATH</i>. Setting it incorrectly will most probably result in early crashes.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The examples all rely on <b>rasterizer</b>(1), from the package <b>libbatik-java,</b> but they really apply to all scripts that use java-wrappers.</p>
<p>Print out debugging information:</p>
<p><i>DEBUG_WRAPPER=1 rasterizer</i></p>
<p>Limit rasterizer's memory to 80 MB:</p>
<p><i>JAVA_ARGS=-Xmx80m rasterizer</i></p>
<p>Force rasterizer to run with <b>kaffe</b>(1):</p>
<p><i>JAVA_HOME=/usr/lib/kaffe rasterizer</i></p>
<p>The same, but using <i>JAVA_BINDIR</i>:</p>
<p><i>JAVA_BINDIR=/usr/lib/kaffe/bin rasterizer</i></p>
<p>Force rasterizer to run with <b>openjdk</b>:</p>
<p><i>JAVA_FLAVOR=openjdk rasterizer</i></p>

<p>Debug rasterizer with Sun's debugger, while printing debugging information from the wrapper:</p>
<p><i>DEBUG_WRAPPER=1 JAVA_CMD=/usr/lib/jvm/java-6-sun/bin/jdb rasterizer</i></p>
 <h2>BUGS</h2>
<p>Care has been taken to make the wrappers bug-free. If that was not the case, please file a bug report against the <b>java-wrappers</b> package.</p>
<p>If you wish to submit any problem with a Java executable relying on <b>java-wrappers</b>, please also submit the output of the command run with <i>DEBUG_WRAPPER=1</i>. It will save one mail exchange and therefore potentially reduce the time it takes to fix the bug.</p>
 <h2>DEVELOPERS</h2>
<p>There is currently no documentation about writing a wrapper script save the comments in <i>/usr/lib/java-wrappers/java-wrappers.sh</i>. If you have to write one, we suggest you base yourself upon, for instance, the <i>rasterizer</i> wrapper script, or any other one (just pick up any direct reverse dependency of <b>java-wrappers</b> and look for scripts).</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-java/">java</a></b>(1), <b><a href="/docs/linux/man/1-jdb/">jdb</a></b>(1)</p>
<p><i>/usr/lib/java-wrappers/java-wrappers.sh</i></p>
 <h2>AUTHOR</h2>
<p><b>java-wrappers</b> and its documentation were written by Vincent Fourmond &lt;fourmond@debian.org&gt;</p>
