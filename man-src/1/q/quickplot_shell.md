---
title: "quickplot_shell(1)"
name: "quickplot_shell"
section: "1"
letter: "q"
url: "/docs/linux/man/1-quickplot_shell/"
description: "quickplot_shell – a remote command line shell for quickplot"
---

<p>quickplot_shell – a remote command line shell for quickplot</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: quickplot_shell [PID]|[-h|--help]|[QUICKPLOT_OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>Quickplot</b> is an interactive 2D plotter. It's primary focus is to interactively display 2D plots. <b>quickplot_shell</b> connects to a running Quickplot program. <b>quickplot_shell</b> provides a command line interface for most of the graphical user interfaces that are in the Quickplot program. <b>quickplot_shell</b> reads and writes to standard input and standard output respectively. When standard input is a tty device <b>quickplot_shell</b> enables readline tab completion and history. If you would like to save your Quickplot shell history between sessions just create a .quickplot_history in your home directory with a command like `touch ~/.quickplot_history'.</p>
<p>If the argument option <b>PID</b> is not given, <b>quickplot_shell</b> will launch Quickplot as a new process and connect to that new process. In this case Quickplot will be started with <b>QUICKPLOT_OPTIONS</b> if any are given.</p>
<p>If <b>PID</b> is given, <b>quickplot_shell</b> will connect to a running Quickplot program with process ID <b>PID</b>.</p>
<p><b>quickplot_shell</b> sets up two named pipes, signals the running Quickplot program and writes commands and reads responses to and from the pipe. The named pipes will be unlinked as soon as they are connected, and hence will be removed automatically when the two programs are no longer running.</p>
<p><b>quickplot_shell</b>, the remote Quickplot shell, acts just like running <b>quickplot</b> <b>--shell</b>, a local Quickplot shell, but <b>quickplot_shell</b> runs as a separate process and talks to the Quickplot program using pipes, where as <b>quickplot</b> <b>--shell</b> runs one process with both the GUI and the shell with no pipes. You may connect any number of remote Quickplot shells to a Quickplot program. <br/>
</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display help and exit</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>quickplot</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1998-2011 Lance Arsenault</p>
<p>Quickplot is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>Quickplot is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Quickplot. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
 <h2>AUTHOR</h2>
<p>Lance Arsenault &lt;lanceman@users.sourceforge.net&gt; <br/> Send bug reports or comments to the above address. <br/> For more information, see the Quickplot homepage at <br/> &lt;http://quickplot.sourceforge.net/&gt;.</p>
