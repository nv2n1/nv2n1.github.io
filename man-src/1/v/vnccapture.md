---
title: "vnccapture(1)"
name: "vnccapture"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vnccapture/"
description: "vnccapture – Capture a screenshot via VNC"
---

<p>vnccapture – Capture a screenshot via VNC</p> <h2>SYNOPSIS</h2>
<pre><code> vnccapture [options] [numcaptures]
 Options:
   -P --password=str   password for the VNC server, if applicable
   -H --host=str       address of VNC server (default: 'localhost')
   -p --port=num       TCP port for VNC server (default: 5900)
   -d --depth=8|16|24  screen depth for capture (default: 24)
   -t --type=ext       image type for output (default: 'png')
   -C --cursor         include the mouse cursor in the image
   -o --outfile        capture to the specified path
                       otherwise capture to "snapshot&lt;num&gt;.&lt;type&gt;"
   -v --verbose        print status and diagnostics to STDOUT
   -h --help           verbose help message
   -V --version        print the Net::VNC version</code></pre><h2>DESCRIPTION</h2>
<p>Connect to a VNC server and capture the screen one or more times. The output is written to, for example, &quot;snapshot0001.png&quot;. The number is the sequence of captures and the extension is specified by the &quot;--type&quot; argument.</p>
<p>The &quot;--type&quot; argument can be any format that Image::Imlib2 can support.</p> <h2>SEE ALSO</h2>
<p>Net::VNC</p>
<p>Image::Imlib2</p> <h2>AUTHOR</h2>
<p>Chris Dolan, <i>cdolan@cpan.org</i></p>
