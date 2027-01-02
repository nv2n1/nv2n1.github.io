---
title: "jh_build(1)"
name: "jh_build"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jh_build/"
description: "jh_build – compile java sources in the absence of a (useful) upstream build system"
---

<p>jh_build – compile java sources in the absence of a (useful) upstream build system</p> <h2>SYNOPSIS</h2>
<p>jh_build [debhelper options]</p><p>jh_build [debhelper options] jarfile source [... source]</p> <h2>FILES</h2>
<dl> 
<dt>debian/javabuild</dt> 
<dd>A file consisting of each build to perform. One build per line where each line consists of: <p><i>jarfile</i> <i>source</i> [... <i>source</i>]</p> <p>Where <i>jarfile</i> is the name of the jar file to be built and <i>source</i> is a source file or directory containing source files.</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--main=</b><i>main-class</i></dt> 
<dd>Set the <b>Main-Class</b> attribute in the manifest of the generated jar file(s) to <i>main-class</i>. This makes <b>java -jar </b><b><i>generated-jar-file</i></b> run that class.</dd> 
<dt><b>--java-home=</b><i>home</i></dt> 
<dd>Use <i>home</i> as <b>JAVA_HOME</b> (overrides the <b>JAVA_HOME</b> environment variable).</dd> 
<dt><b>-J</b>, <b>--javadoc</b>, <b>--no-javadoc</b></dt> 
<dd>Whether or not to build javadoc for the jar files. The default is to generate javadoc along with the jar files.</dd> 
<dt><b>--javacopts=</b><i>options</i></dt> 
<dd>Pass <i>options</i> to javac (when invoking javac). The <i>options</i> value is a space-separate list of options (remember to quote the argument to avoid the shell interpreting the value).</dd> 
<dt><b>--javadoc-opts=</b><i>options</i></dt> 
<dd>Pass <i>options</i> to javadoc (when invoking javadoc). The <i>options</i> value is a space-separate list of options (remember to quote the argument to avoid the shell interpreting the value).</dd> 
<dt><b>--clean</b></dt> 
<dd>If passed, <b>jh_build</b> will clean up after itself. This is called by <b>jh_clean</b>(1) and using <b>jh_clean</b>(1) is recommended over calling <b>jh_build</b> with <b>--clean</b> directly.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>JAVA_HOME</b></dt> 
<dd>If set (and <b>--java-home</b> is omitted), it determines the location of the java home for finding the <b><a href="/docs/linux/man/1-javac/">javac</a></b>(1) compiler, <b><a href="/docs/linux/man/1-javadoc/">javadoc</a></b>(1) compiler and the <b><a href="/docs/linux/man/1-jar/">jar</a></b>(1) utility. <p>If the environment variable is unset and <b>--java-home</b> is omitted, then the default java home is <i>/usr/lib/jvm/default-java</i></p> </dd> 
<dt>CLASSPATH</dt> 
<dd>If set, this is the classpath used during compilation of the source code.</dd> 
<dt>JH_JAR_EXTRA</dt> 
<dd>A space separated list of extra files or directories to include in the generated jar file(s). <p>Can be omitted if no extra files need to be included.</p> </dd>
</dl> <h2>EXAMPLE</h2>
<pre>  jh_build foo.jar src/java/main
</pre>
<p>Will generate <b>foo.jar</b> from compiling all the java files in <i>src/java/main</i> and generate a javadoc from it.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of javahelper and uses debhelper as backend. There are also tutorials in /usr/share/doc/javahelper.</p>
