---
title: "lein(1)"
name: "lein"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lein/"
description: "lein – Automate Clojure projects"
---

<p>lein – Automate Clojure projects</p>
 <h2>SYNOPSIS</h2>
<pre><code>lein [-o] [-U] [TASK [ARGS]]
lein [-h|--help]
lein [-v|--version]</code></pre><h2>DESCRIPTION</h2>
<p>Leiningen is for automating Clojure projects without setting your hair on fire.</p>
<p>Working on Clojure projects with tools designed for Java can be an exercise in frustration. With Leiningen, you just write Clojure.</p>
 <h2>TASKS</h2>
<p><b>lein help</b> will show the complete list of tasks, while <b>lein help TASK</b> shows usage for a specific one.</p>
<p><b>lein help tutorial</b> has a detailed walk-through of the various tasks, but the most commonly-used are:</p>
 <dl> 
<dt><b>lein new NAME</b></dt> 
<dd>generate a new project skeleton</dd> 
<dt><b>lein test [TESTS]</b></dt> 
<dd>run the tests in the TESTS namespaces, or all tests</dd> 
<dt><b>lein repl</b></dt> 
<dd>launch an interactive REPL session in a networked REPL server</dd> 
<dt><b>lein uberjar</b></dt> 
<dd>package up the project and its dependencies as a standalone .jar file</dd> 
<dt><b>lein install</b></dt> 
<dd>install a project into your local repository</dd> 
<dt><b>lein deploy [REPOSITORY]</b></dt> 
<dd>deploy a library to a remote repository</dd>
</dl> 
<dl> 
<dt>Other tasks available include:</dt> 

</dl> <dl> 
<dt><b>lein change</b></dt> 
<dd>Rewrite project.clj by applying a function.  </dd> 
<dt><b>lein check</b></dt> 
<dd>Check syntax and warn on reflection.  </dd> 
<dt><b>lein classpath</b></dt> 
<dd>Print the classpath of the current project.  </dd> 
<dt><b>lein clean</b></dt> 
<dd>Remove all files from project's target-path.  </dd> 
<dt><b>lein compile</b></dt> 
<dd>Compile Clojure source into .class files.  </dd> 
<dt><b>lein deps</b></dt> 
<dd>Download all dependencies.  </dd> 
<dt><b>lein do [TASK], ...</b></dt> 
<dd>Higher-order task to perform other tasks in succession.  </dd> 
<dt><b>lein jar</b></dt> 
<dd>Package up all the project's files into a jar file.  </dd> 
<dt><b>lein javac</b></dt> 
<dd>Compile Java source files.  </dd> 
<dt><b>lein pom</b></dt> 
<dd>Write a pom.xml file to disk for Maven interoperability.  </dd> 
<dt><b>lein release</b></dt> 
<dd>Perform :release-tasks.  </dd> 
<dt><b>lein retest</b></dt> 
<dd>Run only the test namespaces which failed last time around.  </dd> 
<dt><b>lein run</b></dt> 
<dd>Run a -main function with optional command-line arguments.  </dd> 
<dt><b>lein search</b></dt> 
<dd>Search remote maven repositories for matching jars.  </dd> 
<dt><b>lein show-profiles</b></dt> 
<dd>List all available profiles or display one if given an argument.  </dd> 
<dt><b>lein trampoline [TASK]</b></dt> 
<dd>Run a task without nesting the project's JVM inside Leiningen's.  </dd> 
<dt><b>lein update-in</b></dt> 
<dd>Perform arbitrary transformations on your project map.  </dd> 
<dt><b>lein vcs</b></dt> 
<dd>Interact with the version control system.  </dd> 
<dt><b>lein version</b></dt> 
<dd>Print version for Leiningen and the current JVM.  </dd> 
<dt><b>lein with-profile [PROFILE] [TASK]</b></dt> 
<dd>Apply the given task with the profile(s) specified.</dd>
</dl>  <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b></dt> 
<dd>Run a task offline.  </dd> 
<dt><b>-U</b></dt> 
<dd>Run a task after forcing update of snapshots.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print this help or help for a specific task.  </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print Leiningen's version.  </dd>
</dl> <h2>CONFIGURATION</h2>
<p>Leiningen reads its configuration from the <b>project.clj</b> file in your project root. Either use <b>lein new</b> to create a fresh project from which to work, or see the exhaustive list of configuration options with <b>lein help sample</b>.</p>
<p>You can customize your project map further with profiles; see <b>lein help profiles</b>.</p>
 <h2>BUGS</h2>
<p>Check https://codeberg.org/leiningen/leiningen/issues to see if your problem is a known issue. If not, please open a new issue on that site. Please include the output of <b>lein version</b> as well as your <b>project.clj</b> file and as much of the relevant code from your project as possible.</p>
 <h2>COPYING</h2>
<p>Copyright (C) 2009-2017 Phil Hagelberg and contributors.</p>
<p>Distributed under the Eclipse Public License, the same as Clojure uses. See the file /usr/share/doc/leiningen/copyright.</p>
 <h2>AUTHOR</h2>
<p>This manpage is written by Phil Hagelberg &lt;technomancy@gmail.com&gt;</p>
