---

title: "bximage(1)"
name: "bximage"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bximage/"
description: "bximage – Interactive Disk Image Creation, Conversion, Resize and Redolog Commit Tool for Bochs"
---

<p>bximage – Interactive Disk Image Creation, Conversion, Resize and Redolog Commit Tool for Bochs</p> <h2>SYNOPSIS</h2>
<pre><code>bximage [options] [filename1] [filename2]</code></pre><h2>DESCRIPTION</h2>
<p>Bximage is an easy to use console based tool for creating, converting and resizing disk images, particularly for use with Bochs. It also supports committing redolog files to their base images. It is completely interactive if no command line arguments are used. It can be switched to a non-interactive mode if all required parameters are given in the command line.</p> <h2>OPTIONS</h2>
<p>When you run bximage without one of the following options, it will appear in interactive mode and ask for all required parameters to manipulate an image.</p>
<dl> 
<dt><b>-func=...</b></dt> 
<dd>Operation to perform (create, convert, resize, commit, info)</dd> 
<dt><b>-fd=...</b></dt> 
<dd>Create: floppy image with size code (e.g. 360k, 720k, 1.44M)</dd> 
<dt><b>-hd=...</b></dt> 
<dd>Create/resize: hard disk image with size in megabytes (M) or gigabytes (G)</dd> 
<dt><b>-imgmode=...</b></dt> 
<dd>Create/convert: hard disk image mode - see the <i>bochsrc</i> sample for supported options.</dd> 
<dt><b>-b</b></dt> 
<dd>Convert/resize: create a backup of the source image. Commit: create backups of base image and redolog file.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode (don't prompt for user input). Without this option bximage uses the command line parameters as defaults for the interactive mode. If this option is given and one of the required parameters is missing, bximage will fall back to interactive mode. <p>This example creates a harddisk image in flat mode and sector size 512:</p> <p>bximage -q -func=create -hd=100M hd100meg.img</p> </dd> 
<dt><b>--help</b></dt> 
<dd>Print a summary of the command line options for bximage and exit.</dd>
</dl>
<p>The <i>filename1</i> parameter specifies the name of the new image (create), the source image (convert/resize) or the base image (commit).</p>
<p>The <i>filename2</i> parameter specifies the name of the destination image (convert/resize) or the redolog (journal) file (commit).</p> <h2>LICENSE</h2>
<p>This program is distributed under the terms of the GNU Lesser General Public License as published by the Free Software Foundation. See the LICENSE and COPYING files located in /usr/share/doc/bochs/ for details on the license and the lack of warranty.</p> <h2>AVAILABILITY</h2>
<p>The latest version of this program can be found at: <br/> http://bochs.sourceforge.net/getcurrent.html</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-bochs/">bochs</a>(1), <a href="/docs/linux/man/5-bochsrc/">bochsrc</a>(5), bochs-dlx(1)</p>

<pre>The Bochs IA-32 Emulator site on the World Wide Web:
  http://bochs.sourceforge.net
Online Bochs Documentation
	http://bochs.sourceforge.net/doc/docbook</pre> <h2>AUTHORS</h2>
<p>The original version of bximage was written by Bryce Denney, based on several similar tools from the bochs-developers list. The support for converting and resizing images has been added by Volker Ruppert.</p> <h2>BUGS</h2>
<p>Please report all bugs to the bug tracker on our web site. Just go to http://bochs.sourceforge.net, and click &quot;Bug Reports&quot; on the sidebar under &quot;Feedback.&quot;</p>
<p>Provide a detailed description of the bug, the version of the program you are running, the operating system you are running the program on and the operating system you are running in the emulator.</p>
