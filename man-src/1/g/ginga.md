---
title: "ginga(1)"
name: "ginga"
section: "1"
letter: "g"
url: "/docs/linux/man/1-ginga/"
description: "ginga – Astronomical FITS Image Viewer"
---

<p>ginga – Astronomical FITS Image Viewer</p> <h2>DESCRIPTION</h2>
<p>usage: ginga [-h] [--basedir NAME] [--bufsize NUM] [-c CHANNELS]</p>
<dl> 
 
<dd>[--disable-plugins NAMES] [--display HOST:N] [--fitspkg NAME] [-g GEOM] [--minthreads NUM] [--modules NAMES] [--norestore] [--nosplash] [--numthreads NUM] [--task-pool KIND] [--opengl] [--plugins NAMES] [--rcport NUM] [--sep] [--suppress-fits-warnings] [-t NAME] [--wcspkg NAME] [--log FILE] [--loglevel LEVEL] [--lognull] [--logsize NUMBYTES] [--logbackups NUM] [--pidfile FILE] [--rmlog] [--stderr] [-V]</dd>
</dl>
<p>Run the Ginga reference viewer.</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--basedir</b> NAME</dt> 
<dd>Specify Ginga configuration area</dd> 
<dt><b>--bufsize</b> NUM</dt> 
<dd>Buffer length to NUM</dd> 
<dt><b>-c</b>, <b>--channels</b> CHANNELS</dt> 
<dd>Specify list of channels to create</dd> 
<dt><b>--disable-plugins</b> NAMES</dt> 
<dd>Specify plugins that should be disabled</dd> 
<dt><b>--display</b> HOST:N</dt> 
<dd>Use X display on HOST:N</dd> 
<dt><b>--fitspkg</b> NAME</dt> 
<dd>Prefer FITS I/O module NAME</dd> 
<dt><b>-g</b>, <b>--geometry</b> GEOM</dt> 
<dd>X geometry for initial size and placement</dd> 
<dt><b>--minthreads</b> NUM</dt> 
<dd>Start minimum of NUM threads in thread pool</dd> 
<dt><b>--modules</b> NAMES</dt> 
<dd>Specify additional modules to load</dd> 
<dt><b>--norestore</b></dt> 
<dd>Don't restore the GUI from a saved layout</dd> 
<dt><b>--nosplash</b></dt> 
<dd>Don't display the splash screen</dd> 
<dt><b>--numthreads</b> NUM</dt> 
<dd>Maximum NUM threads in thread pool</dd> 
<dt><b>--task-pool</b> KIND</dt> 
<dd>Task pool implementation: 'thread' (default) or 'async' (single event loop, e.g. for Pyodide)</dd> 
<dt><b>--opengl</b></dt> 
<dd>Use OpenGL acceleration</dd> 
<dt><b>--plugins</b> NAMES</dt> 
<dd>Specify additional plugins to load</dd> 
<dt><b>--rcport</b> NUM</dt> 
<dd>Use PORT for Ginga Remote Control plugin</dd> 
<dt><b>--sep</b></dt> 
<dd>Load files in separate channels</dd> 
<dt><b>--suppress-fits-warnings</b></dt> 
<dd>Suppress FITS verify warnings</dd> 
<dt><b>-t</b>, <b>--toolkit</b> NAME</dt> 
<dd>Prefer GUI toolkit (gtk|qt)</dd> 
<dt><b>--wcspkg</b> NAME</dt> 
<dd>Prefer WCS module NAME</dd> 
<dt><b>--log</b> FILE</dt> 
<dd>Write logging output to FILE</dd> 
<dt><b>--loglevel</b> LEVEL</dt> 
<dd>Set logging level to LEVEL</dd> 
<dt><b>--lognull</b></dt> 
<dd>Use a null logger</dd> 
<dt><b>--logsize</b> NUMBYTES</dt> 
<dd>Set maximum logging level to NUMBYTES</dd> 
<dt><b>--logbackups</b> NUM</dt> 
<dd>Set maximum number of backups to NUM</dd> 
<dt><b>--pidfile</b> FILE</dt> 
<dd>Write pid of process to FILE</dd> 
<dt><b>--rmlog</b></dt> 
<dd>Remove log if present (don't append)</dd> 
<dt><b>--stderr</b></dt> 
<dd>Copy logging also to stderr</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>show program's version number and exit</dd>
</dl>
