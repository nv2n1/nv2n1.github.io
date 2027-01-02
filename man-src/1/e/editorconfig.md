---
title: "editorconfig(1)"
name: "editorconfig"
section: "1"
letter: "e"
url: "/docs/linux/man/1-editorconfig/"
description: "editorconfig – EditorConfig Command"
---

<p>editorconfig – EditorConfig Command</p> <h2>Usage of the editorconfig command line tool</h2>
<p>Usage: editorconfig <i>[OPTIONS]</i> FILEPATH1 [FILEPATH2 FILEPATH3 ...]</p>

<p>FILEPATH can be a hyphen (-) if you want to path(s) to be read from stdin. Hyphen can also be specified with other file names. In this way, both file paths from stdin and the paths specified on the command line will be used. If more than one path specified on the command line, or the paths are reading from stdin (even only one path is read from stdin), the output format would be INI format, instead of the simple &quot;key=value&quot; lines.</p>

<p>-f Specify conf filename other than &quot;.editorconfig&quot;.</p>
<p>-b Specify version (used by devs to test compatibility).</p>
<p>-h OR --help Print this help message.</p>
<p>--version Display version information.</p>

 <h2>Related Pages</h2>
<p><b>EditorConfig File Format</b> editorconfig-format(5)</p>
