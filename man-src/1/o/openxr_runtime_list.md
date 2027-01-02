---
title: "openxr_runtime_list(1)"
name: "openxr_runtime_list"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openxr_runtime_list/"
description: "openxr_runtime_list – A minimal OpenXR application that reports information about your OpenXR runtime"
---

<p><code>openxr_runtime_list</code> – A minimal OpenXR application that reports information about your OpenXR runtime</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>openxr_runtime_list</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>openxr_runtime_list</code> is a minimal, command-line application written using the OpenXR API.</p>
<p>It accepts no arguments. At startup, it connects to your OpenXR runtime (if available) and reports the following data:</p>
<ul> <li>System name</li> <li>System vendor ID</li> <li>System ID</li> <li>Available instance extensions and their versions.</li>
</ul> <h2>EXIT STATUS</h2>
<p>The <code>openxr_runtime_list</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>hello_xr(1), https://registry.khronos.org/OpenXR/ , https://github.com/KhronosGroup/OpenXR-SDK-Source/tree/main/src/tests/list</p>
