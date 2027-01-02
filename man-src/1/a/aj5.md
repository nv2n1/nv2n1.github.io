---
title: "aj5(1)"
name: "aj5"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aj5/"
description: "aj, aj5 – command-line launchers for load-time weaving"
---

<p>aj, aj5 – command-line launchers for load-time weaving</p> <h2>SYNOPSIS</h2>
<p>aj [Options] [arg... ]</p><p>aj5 [Options] [arg ... ]</p><h2>DESCRIPTION</h2>
<p>The <b>aj</b> command runs Java programs in Java 1.4 or later by setting up <b>WeavingURLClassLoader</b> as the system class loader, to do load-time bytecode weaving.</p>
<p>The <b>aj5</b> command runs Java programs using AspectJ Java5 JVMTI agent to do load-time bytecode weaving.</p>
<p>The arguments are the same as those used to launch the Java program. Users should define the environment variables <b>CLASSPATH</b> and <b>ASPECTPATH</b>.</p>
