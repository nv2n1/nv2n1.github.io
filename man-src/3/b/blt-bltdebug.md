---
title: "blt::bltdebug(3)"
name: "blt-bltdebug"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt-bltdebug/"
description: "bltdebug – print Tcl commands before execution"
---

<p>bltdebug – print Tcl commands before execution</p> <h2>SYNOPSIS</h2>
<p>bltdebug ?level?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>bltdebug</b> command is a simple tracing facility for Tcl commands. Each command line is printed before it is executed on standard error. The output consists of the command line both before and after substitutions have occurred. <i>Level</i> indicates at what level to stop tracing commands. If <i>level</i> is <b>0</b>, no tracing is performed. This is the default. If no <i>level</i> argument is given, the current level is printed.</p> <h2>KEYWORDS</h2>
<p>debug</p>
