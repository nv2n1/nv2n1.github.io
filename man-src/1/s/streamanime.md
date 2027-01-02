---
title: "streamanime(1)"
name: "streamanime"
section: "1"
letter: "s"
url: "/docs/linux/man/1-streamanime/"
description: "gerris2D, gerris3D – the Gerris flow solver simulation engine."
---

<p>gerris2D, gerris3D – the Gerris flow solver simulation engine.</p>
 <h2>SYNOPSIS</h2>
<pre><code>gerris [OPTION]FILE</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>gerris</b> command.</p>
 <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-s N, --split=N</b></dt> 
<dd>Splits the domain N times and returns the corresponding simulation.</dd> 
<dt><b>-i, --pid</b></dt> 
<dd>Keep box pids when splitting. The default is to allocate one pid per box.</dd> 
<dt><b>-P N, --partition=N</b></dt> 
<dd>Partition the domain in 2^N subdomains and returns the corresponding simulation.</dd> 
<dt><b>-d, --data</b></dt> 
<dd>When splitting or partitioning, output all data.</dd> 
<dt><b>-P, --profile</b></dt> 
<dd>Profiles calls to boundary conditions.</dd> 
<dt><b>-m, --macros</b></dt> 
<dd>Turn macros support on.</dd> 
<dt><b>-DNAME, -DNAME=VALUE, --define=NAME, --define=NAME=VALUE</b></dt> 
<dd>Defines NAME as a macro expanding to VALUE (macro support is implicitly turned on).</dd> 
<dt><b>-eEV, --event=EV</b></dt> 
<dd>Evaluates the GfsEvent EV and returns the simulation.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Output version information and exit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display the help and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>gerris was written by Stephane Popinet &lt;s.popinet@niwa.co.nz&gt;.</p>
<p>This manual page was written by Ruben Molina &lt;rmolina@udea.edu.co&gt;, for the Debian project (but may be used by others).</p>
