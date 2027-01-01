---

title: "jsvc(1)"
name: "jsvc"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jsvc/"
description: "jsvc – application to launch java daemon"
---

<p>jsvc – application to launch java daemon</p> <h2>SYNOPSIS</h2>
<pre><code>jsvc [-jvm JVM name] [-client client JVM] [-server server JVM] [-classpath path] [-cp path] [-java-home directory] [-version] [-help] [-?] [-nodetach] [-debug] [-check] [-user user] [-wait waittime] [-umask mask] [-stop] [-verbose:class|gc|jni] [-outfile /full/path/to/file] [-errfile /full/path/to/file] [-pidfile /full/path/to/file] [-Dproperty=value] [-Xoption]</code></pre><h2>DESCRIPTION</h2>
<p><b>jsvc</b> executes <i>classfile</i> that implements a Daemon interface.</p> <h2>OPTIONS</h2>
<p><b>-jvm</b> JVM name</p>
<p>use a specific Java Virtual Machine.</p>
<p><b>-client</b> client JVM</p>
<p>use a client Java Virtual Machine.</p>
<p><b>-server</b> server JVM</p>
<p>use a server Java Virtual Machine.</p>
<p><b>-cp/ -classpath</b> directory and zip/jar files</p>
<p>set search path for service classes and resouces</p>
<p><b>-java-home</b> directory</p>
<p>set the path of your JDK or JRE installation (or set the JAVA_HOME environment variable)</p>
<p><b>-version</b></p>
<p>show the current Java environment version (to check correctness of -home and -jvm. Implies -nodetach)</p>
<p><b>-help</b></p>
<p>show this help page (implies -nodetach)</p>
<p><b>-nodetach</b></p>
<p>don't detach from parent process and become a daemon</p>
<p><b>-debug</b></p>
<p>verbosely print debugging information</p>
<p><b>-check</b></p>
<p>only check service (implies -nodetach)</p>
<p><b>-stop</b></p>
<p>stop the service using the file given in the -pidfile option</p>
<p><b>-wait</b> waittime</p>
<p>wait up to waittime seconds for the service to start waittime should multiple of 10 (min=10)</p>
<p><b>-umask</b> mask</p>
<p>sets the file mode creation mask</p>
<p><b>-user</b> user</p>
<p>user used to run the daemon (defaults to current user)</p>
<p><b>-verbose[:class|gc|jni]</b></p>
<p>enable verbose output</p>
<p><b>-outfile</b> /full/path/to/file</p>
<p>Location for output from stdout (defaults to /dev/null). Use the value '&amp;2' to simulate '1&gt;&amp;2', or 'SYSLOG' to send output to the system log.</p>
<p><b>-errfile</b> /full/path/to/file</p>
<p>Location for output from stderr (defaults to /dev/null). Use the value '&amp;1' to simulate '2&gt;&amp;1', or 'SYSLOG' to send output to the system log.</p>
<p><b>-pidfile</b> /full/path/to/file</p>
<p>Location for output from the file containing the pid of jsvc (defaults to /var/run/jsvc.pid)</p>
<p><b>-D</b>&lt;name&gt;=&lt;value&gt;</p>
<p>set a Java system property</p>
<p><b>-X</b>&lt;option&gt;</p>
<p>set Virtual Machine specific option</p> <h2>AUTHOR</h2>
<p>JSVC is part of the Apache Commons Daemon project. Authors are Jean-Frederic Clere, Remy Maucherat, Yoav Shapira, Bill Barker, Mladen Turk. JSVC is released under the Apache License Version 2.0.</p>
