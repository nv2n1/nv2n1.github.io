---

title: "shmidcat(1)"
name: "shmidcat"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shmidcat/"
description: "shmidcat – Copies stdin/file to a shared memory block for gtkwave(1)"
---

<p>shmidcat – Copies stdin/file to a shared memory block for <i><a href="/docs/linux/man/1-gtkwave/">gtkwave</a></i>(1)</p> <h2>SYNTAX</h2>
<p>shmidcat [<i>VCDFILE</i>]</p> <h2>DESCRIPTION</h2>
<p>Copies either the file specified at the command line or stdin (if no file specified) line by line to a shared memory block. stdout will contain a shared memory ID which should be passed on to <i><a href="/docs/linux/man/1-gtkwave/">gtkwave</a></i>(1).</p> <h2>EXAMPLES</h2>
<p>To run this program the standard way type:</p>
<dl> 
<dt>cat whatever.vcd | shmidcat</dt> 
<dd>The shared memory ID is emitted to stdout.</dd> 
<dt>shmidcat whatever.vcd | gtkwave -v -I whatever.sav</dt> 
<dd>GTKWave directly grabs the ID from stdin.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>This program is mainly for illustrative and testing purposes only. Its primary use is for people who wish to write interactive VCD dumpers for <i><a href="/docs/linux/man/1-gtkwave/">gtkwave</a></i>(1) as its source code may be examined, particularly the emit_string() function. It can also be used to test if an existing VCD file will load properly in interactive mode. Note that it can also be used to redirect VCD files which are written into a pipe to <i><a href="/docs/linux/man/1-gtkwave/">gtkwave</a></i>(1) in a non-blocking fashion.</p> <h2>AUTHORS</h2>
<p>Anthony Bybell &lt;bybell@rocketmail.com&gt;</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-gtkwave/">gtkwave</a></i>(1)</p>
