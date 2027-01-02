---
title: "sdcdb(1)"
name: "sdcdb"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdcdb/"
description: "sdcdb – Source debugger for SDCC"
---

<p>sdcdb – Source debugger for SDCC</p> <h2>SYNOPSIS</h2>
<pre><code>sdcdb [options] filename</code></pre><h2>WARNING</h2>
<p>The information in this man page is an extract from the full documentation of SDCC, and is limited to the meaning of the options.</p>
<p>For complete and current documentation, refer to the <b>SDCC Compiler User Guide.</b></p> <h2>DESCRIPTION</h2>
<p><b>sdcdb</b> is a source debugger for <b>SDCC</b>. It uses <b>ucSim</b> to execute the program, the program execution is controlled by the debugger.</p>
<p>The command interface for the debugger has been deliberately kept as close the GNU debugger gdb, as possible. This will help the integration with existing graphical user interfaces (like ddd, xxgdb or xemacs) existing for the GNU debugger.</p> <h2>STARTING THE DEBUGGER</h2>
<p>The debugger can be started using the following command line (Assume the file you are debugging has the file name foo):</p>
<p><b>sdcdb foo</b></p>
<p>The debugger will look for the following files:</p>

<pre>foo.c   - the source file.
foo.cdb - the debugger symbol information file.
foo.ihx - the intel hex format object file.</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-directory=</b><i>&lt;source file directory&gt;</i></dt> 
<dd>This option can used to specify the directory search list. The debugger will look into the directory list specified for source, cdb &amp; ihx files. The items in the directory list must be separated by ':', e.g. if the source files can be in the directories /home/src1 and /home/src2, the <b>-directory</b> option should be <b>-directory=/home/src1:/home/src2</b>. Note there can be no spaces in the option.</dd> 
<dt><b>-cd </b><i>&lt;directory&gt;</i></dt> 
<dd>Change to the &lt;directory&gt;.</dd> 
<dt><b>-fullname</b></dt> 
<dd>Used by GUI front ends.</dd> 
<dt><b>-cpu </b><i>&lt;cpu-type&gt;</i></dt> 
<dd>This argument is passed to the simulator. Please see the simulator docs for details.</dd> 
<dt><b>-X </b><i>&lt;Clock frequency&gt;</i></dt> 
<dd>This option is passed to the simulator. Please see the simulator docs for details.</dd> 
<dt><b>-s </b><i>&lt;serial port file&gt;</i></dt> 
<dd>This option is passed to simulator. Please see the simulator docs for details.</dd> 
<dt><b>-S </b><i>&lt;serial in,out&gt;</i></dt> 
<dd>This argument is passed to simulator. Please see the simulator docs for details.</dd>
</dl> <h2>COPYING</h2>
<p>The entire source code for the debugger is distributed under GNU General Public License.</p> <h2>SEE ALSO</h2>
<p>sdcc(1), ucsim(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Aurelien Jarno &lt;aurel32@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
