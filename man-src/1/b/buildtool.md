---
title: "buildtool(1)"
name: "buildtool"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildtool/"
description: "buildtool – build macOS projects that use xcode"
---

<p>buildtool – build macOS projects that use xcode</p> <h2>SYNOPSIS</h2>
<pre><code>buildtool [clean|generate [makefile|cmake|projectbuilder|projectcenter] |build] [filename]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>buildtool</b> command allows you to build a project that was originally created with Xcode on macOS.</p>
<p>You can specify the project name if you need to (for example, if there are several .xcodeproj files in one directory) if you don't it will use the first one it finds and build with that. <i>filenames</i> The filename for the .xcodeproj is assumed to be in the current working directory.</p>
<p>By default, <b>buildtool</b> will open <i>filename</i> in the current working directory or, if no filename is specified, will build using the first one it finds.</p> <h2>OPTIONS</h2>
<dl> 
<dt>build</dt> 
<dd>build the .xcodeproj file in the current directory <i>filename</i> if optionally specified</dd> 
<dt>clean</dt> 
<dd>clean the current project directory</dd> 
<dt>generate</dt> 
<dd>generate one of the following... cmake, makefile, projectbuilder, projectcenter types of files. if none is specified it will assume you are trying to generate a makefile.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Build the project in the current working directory</p>
<p><i>buildtool</i></p>
<p><i>buildtool build</i></p>
<p><i>buildtool build</i> <b>filename.xcodeproj</b></p>
<p>To clean the project directory</p>
<p><i>buildtool clean</i></p>
<p>To generate a gnumakefile, cmake, etc...</p>
<p><i>buildtool generate</i></p>
<p>You can optionally use any of the types mentioned above after the generate option.</p> <h2>BUGS</h2>
<p><b>buildtool</b> can currently open most project types. If you find any that it can't handle or get any build errors that are specific to buildtool, then please submit bugs to the tracker on github for libs-xcode.</p> <h2>HISTORY</h2>
<p><b>buildtool</b> was written in September of 2012 and is regularly updated.</p>
<p>This manual page was first written in June 2023</p> <h2>AUTHORS</h2>
<p><b>buildtool</b> was written by Gregory Casamento &lt;greg.casamento@gmail.com&gt;.</p>
<p>This man page was written by Gregory Casamento &lt;greg.casamento@gmail.com&gt;</p>
