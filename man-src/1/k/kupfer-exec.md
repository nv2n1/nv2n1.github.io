---
title: "kupfer-exec(1)"
name: "kupfer-exec"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kupfer-exec/"
description: "kupfer – Convenient command and access tool for applications and documents"
---

<p>kupfer - Convenient command and access tool for applications and documents</p> <h2>SYNOPSIS</h2>
<pre><code>kupfer [ OPTIONS | FILE ... ]
kupfer-exec FILE ...</code></pre><h2>DESCRIPTION</h2>
<p>Kupfer is an interface for quick and convenient access to applications and their documents.</p>
<p>The most typical use is to find a specific application and launch it. We have tried to make Kupfer easy to extend with plugins so that this quick-access paradigm can be extended to many more objects than just applications.</p>
<p><b>kupfer-exec</b> is a helper script that can execute commands saved to file, but only by connecting to an already running instance of Kupfer.</p> <h2>SPAWNING</h2>
<p>Running kupfer on the command line (without options) will try to show the program it if already running.</p>
<p>Kupfer can be invoked with a list of files</p> <p><b>kupfer</b> <i>FILE</i> ...</p><p>The file paths will be sent to and selected in an already running instance of the program.</p>
<p>You may also pipe text to <b>kupfer</b> to pass it to a currently running instance.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--no-splash</b></dt> 
<dd>Launch without presenting main interface</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable more verbose output that can help understanding the program's operation.</dd> 
<dt><b>--list-plugins</b></dt> 
<dd>List all installed plugins by their identifier, version and description.</dd>
</dl><p>The following are options for internal use</p> <dl> 
<dt><b>--exec-helper<b>=</b></b><i><b>HELPER</b></i></dt> 
<dd>Run plugin helper program, which should be the name of a module inside kupfer.</dd>
</dl><p>The following are generic options</p> <dl> 
<dt><b>--help</b></dt> 
<dd>Display usage information</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information</dd>
</dl><h2>CONFIGURATION</h2>
<p>Custom plugins are added to kupfer by installing them to the directory <i>~/.local/share/kupfer/plugins</i>, or any kupfer/plugins directory in any of <b>$XDG_DATA_DIRS</b>.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>If <i>KUPFER_NO_CUSTOM_PLUGINS</i> is set, only allow loading built-in plugins (installed in the program's python package).</p>
<p>If <i>KUPFER_NO_CACHE</i> is set, do not load from or write to any source cache files.</p>
<p>If <i>KUPFER_NO_KEYBINDER</i> is set do not use <b>Keybinder</b> even if it is installed.</p> <h2>TROUBLESHOTING / KNOWN BUGS</h2> <h3>Wayland</h3>
<p>Set <i>GDK_BACKEND</i> environment variable to <b>x11</b> solve problem with wrong window position.</p>
<p>Some plugins (for example <i>Windows</i>) not work due to lack support by <i>Wnck</i> library.</p> <h2>Author</h2>
<p>Ulrik Sverdrup</p>
