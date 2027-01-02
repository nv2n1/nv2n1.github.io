---
title: "vtkProbeOpenGLVersion-9(1)"
name: "vtkprobeopenglversion-9"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vtkprobeopenglversion-9/"
description: "vtkProbeOpenGLVersion – Test and report system OpenGL version"
---

<p>vtkProbeOpenGLVersion – Test and report system OpenGL version</p> <h2>SYNOPSIS</h2>
<pre><code>vtkProbeOpenGLVersion</code></pre><h2>DESCRIPTION</h2>
<p><b>vtkProbeOpenGLVersion</b> is a diagnostic utility included with the Visualization Toolkit (VTK) 9.6. It creates a simple VTK rendering window to test and report the system's OpenGL capabilities to standard output.</p>
<p>This tool is primarily used for debugging graphics-related issues, such as verifying hardware acceleration or diagnosing problems in virtualized or remote desktop environments. VTK 9.6 includes new OpenGL error reporting capabilities, which may provide more detailed output if the VTK build was configured with OpenGL debugging enabled.</p>
<p>The program does not accept any command-line options. It runs automatically, performs its tests, and exits after a brief pause.</p> <h2>SEE ALSO</h2>
<p><b>vtk</b>(1)</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>This manual page was written for VTK 9.6.</p>
