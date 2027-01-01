---
title: "build.xml(5)"
name: "build-xml"
section: "5"
letter: "b"
url: "/docs/linux/man/5-build-xml/"
description: "build.xml – configuration file used by Apache Ant to build projects"
---

<p>build.xml – configuration file used by Apache Ant to build projects</p>
 <h2>DESCRIPTION</h2>
<p>The file <b>build.xml</b> is the default configuration file used by <b>ant</b> to determine target to build for a specific project. It can be considered the ant equivalent of Makefile.</p>
<p>The format of <b>ant</b> is XML and for each project a separate file is constructed. The buildfile consists of one or more tasks. An example is given below.</p>
<p>&lt;project default=&quot;compile&quot;&gt;</p>
<p> <br/> &lt;target name=&quot;compile&quot;&gt; <br/> &lt;javac srcdir=&quot;src&quot;/&gt; <br/> &lt;/target&gt;</p>
<p>&lt;/project&gt;</p>
<p>This example has one target and it is defaulted. The target itself consists of one task <b>javac</b> which compiles the files in the <i>src</i> directory.</p>
 <h2>TARGETS</h2>
<p>Targets can depend on other targets. These dependencies are given by the <i>depends</i> attribute of the &lt;<i>target</i>&gt; element.</p>
 <h2>TASKS</h2>
<p>A task is a piece of code that is executed. <b>Ant</b> recognizes built-in task, optional tasks, but one can also write new tasks.</p>
<p><b>Built-in tasks</b></p>
<p>The built-in tasks are: <i>Ant</i>, <i>AntCall</i>, <i>AntStructure</i>, <i>AntVersion</i>, <i>Apply</i>, <i>Apt</i>, <i>Available</i>, <i>Basename</i>, <i>BuildNumber</i>, <i>BUnzip2</i>, <i>BZip2</i>, <i>Checksum</i>, <i>Chmod</i>, <i>Concat</i>, <i>Condition</i>, <i>Copy</i>, <i>Componentdef</i>, <i>Cvs</i>, <i>CvsChangeLog</i>, <i>CvsVersion</i>, <i>CVSPass</i>, <i>CvsTagDiff</i>, <i>Defaultexcludes</i>, <i>Delete</i>, <i>Deltree</i>, <i>Dependset</i>, <i>Diagnostics</i>, <i>Dirname</i>, <i>Ear</i>, <i>Echo</i>, <i>EchoXML</i>, <i>Exec</i>, <i>Fail</i>, <i>Filter</i>, <i>FixCRLF</i>, <i>GenKey</i>, <i>Get</i>, <i>HostInfo</i>, <i>GUnzip</i>, <i>GZip</i>, <i>Import</i>, <i>Include</i>, <i>Input</i>, <i>Jar</i>, <i>Java</i>, <i>Javac</i>, <i>Javadoc</i>, <i>Length</i>, <i>LoadFile</i>, <i>LoadProperties</i>, <i>LoadResource</i>, <i>Local</i>, <i>MakeURL</i>, <i>Mail</i>, <i>MacroDef</i>, <i>Manifest</i>, <i>ManifestClassPath</i>, <i>Mkdir</i>, <i>Move</i>, <i>Nice</i>, <i>Parallel</i>, <i>Patch</i>, <i>PathConvert</i>, <i>PreSetDef</i>, <i>Property</i>, <i>PropertyHelper</i>, <i>Record</i>, <i>Replace</i>, <i>ResourceCount</i>, <i>Retry</i>, <i>Rmic</i>, <i>Sequential</i>, <i>SignJar</i>, <i>Sleep</i>, <i>Sql</i>, <i>SubAnt</i>, <i>Sync</i>, <i>Tar</i>, <i>Taskdef</i>, <i>Tempfile</i>, <i>Touch</i>, <i>Truncate</i>, <i>TStamp</i>, <i>Typedef</i>, <i>Unjar</i>, <i>Untar</i>, <i>Unwar</i>, <i>Unzip</i>, <i>Uptodate</i>, <i>Waitfor</i>, <i>WhichResource</i>, <i>War</i>, <i>XmlProperty</i>, <i>XSLT</i>, <i>Zip</i></p>

<dl> 
<dt><b>Java</b></dt> 
<dd>Executes a Java class within the running (Ant) VM or forks another VM if specified. Below are some of the attributes to the &lt;<i>java</i>&gt; element: <p><b>classname</b> (required) the Java class to execute</p> <p><b>fork</b> if enabled triggers the class execution in another VM (disabled by default)</p> <p><b>jvm</b> the command used to invoke the Java Virtual Machine, default is <i>java</i>. The command is resolved by java.lang.Runtime.exec(). Ignored if fork is disabled.</p> <p>Other arguments are <i>classpath</i>, <i>classpathref</i>, <i>maxmemory</i>, <i>failonerror</i>, <i>dir</i> and <i>output</i>.</p>  </dd> 
<dt><b>Javac</b></dt> 
<dd>Compiles a source tree within the running (Ant) VM. <p><b>srcdir</b> (required) location of the java files</p> <p><b>destdir</b> location to store the class files</p> <p><b>debug</b> indicates whether source should be compiled with debug information; defaults to off</p> <p><b>target</b> generate class files for specific VM version (e.g., 1.4, 1.5, etc).</p> <p><b>includes</b> comma-separated list of patterns of files that must be included; all files are included when omitted</p> <p><b>excludes</b> comma-separated list of patterns of files that must be excluded; no files (except default excludes) are excluded when omitted.</p> <p><b>defaultexcludes</b> indicates whether default excludes should be used (yes | no); default excludes are used when omitted.</p> <p>Other arguments are <i>includesfile</i>, <i>excludesfile</i>, <i>classpath</i>, <i>bootclasspath</i>, <i>classpathref</i>, <i>bootclasspathref</i>, <i>extdirs</i>, <i>encoding</i>, <i>deprecation</i>, <i>verbose</i>, <i>includeAntRuntime</i>, <i>includeJavaRuntime</i> and <i>failonerror</i>.</p>  </dd>
</dl> <h2>Properties</h2>
<p>A project can have a set of properties, which consist of a name value combination. Within tasks they can be used by placing them between &quot;${&quot; and &quot;}&quot;, as in &quot;${builddir}/classes&quot;.</p>
<p><b>Built-in Properties</b></p>
<p>Ant provides access to all system properties as if they had been defined using a &lt;<i>property</i>&gt; task. For example, ${os.name} expands to the name of the operating system.</p>

<dl> 
<dt><b>basedir</b></dt> 
<dd>the absolute path of the project's basedir (as set with the basedir attribute of &lt;project&gt;).</dd> 
<dt><b>ant.file</b></dt> 
<dd>the absolute path of the buildfile.</dd> 
<dt><b>ant.version</b></dt> 
<dd>the version of Ant.</dd> 
<dt><b>ant.project.name</b></dt> 
<dd>the name of the project that is currently executing; it is set in the name attribute of &lt;project&gt;.</dd> 
<dt><b>ant.java.version</b></dt> 
<dd>the JVM version Ant detected.  </dd>
</dl> <h2>Classpath</h2>
<p>The classpath can be set by using the &lt;<i>classpath</i>&gt; element:</p>
<p>&lt;classpath&gt; <br/> &lt;pathelement path=&quot;${classpath}&quot;/&gt; <br/> &lt;pathelement location=&quot;lib/helper.jar&quot;/&gt; <br/> &lt;fileset dir=&quot;lib&quot;&gt; <br/> &lt;include name=&quot;**/*.jar&quot;/&gt; <br/> &lt;/fileset&gt; &lt;/classpath&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ant/">ant</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>This manpage is made by Egon Willighagen &lt;egonw@sci.kun.nl&gt; and based on the Ant Manual &lt;<i>http://ant.apache.org/manual/</i>&gt;.</p>
