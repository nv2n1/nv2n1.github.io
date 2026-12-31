---

title: "nemo(1)"
name: "nemo"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nemo/"
description: "nemo – the Cinnamon File Manager"
---

<p>nemo – the Cinnamon File Manager</p> <h2>SYNOPSIS</h2>
<pre><code>nemo [options] URIs...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>nemo</b> command.</p>
<p>Nemo is the file manager for the Cinnamon desktop. <br/>
</p> <h2>OPTIONS</h2>
<p>Nemo follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-g</b></dt> 
 
<dt><b>--geometry=<i>GEOMETRY</i></b></dt> 
<dd>Create the initial window with the given geometry.</dd> 
<dt><b>-t</b></dt> 
 
<dt><b>--tabs</b></dt> 
<dd>Open URIs in tabs.</dd> 
<dt><b>--existing-window</b></dt> 
<dd>Open URIs in an existing window.</dd> 
<dt><b>-n</b></dt> 
 
<dt><b>--no-default-window</b></dt> 
<dd>Only create windows for explicitly specified URIs.</dd> 
<dt><b>--fix-cache</b></dt> 
<dd>Repair the user thumbnail cache - this can be useful if you're having trouble with file thumbnails. Must be run as root.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable debugging code. Example usage: 'NEMO_DEBUG=Actions nemo --debug'. Use NEMO_DEBUG=all for more topics.</dd> 
<dt><b>-q</b></dt> 
 
<dt><b>--quit</b></dt> 
<dd>Quit Nemo.</dd> 
<dt><b>--help</b></dt> 
<dd>Show a summary of options.</dd> 
<dt><b>--version</b></dt> 
<dd>Show Nemo's version.</dd> 
<dt>Other standard GNOME options not listed here are also supported.</dt> 

</dl> <h2>NOTE ON THE ROOT USER</h2>
<p>Ordinarily, nemo and nemo-desktop treat being run as the root user as special, with certain restrictions and UI changes. This behavior can be bypassed via a gsettings key. You can use the following command to enable/disable this override:</p>
<p>gsettings set org.nemo.preferences treat-root-as-normal true|false</p>
 <h2>BUG REPORTS</h2>
<p>Please report bugs and feature requests here: https://github.com/linuxmint/nemo</p>
 <h2>AUTHOR</h2>
<p>This manual page was originally written for Nautilus by Takuo KITAME &lt;kitame@debian.org&gt; and Dafydd Harries &lt;daf@muse.19inch.net&gt; for the Debian GNU/Linux system (but may be used by others).</p>
