---
title: "foomatic-addpjloptions(8)"
name: "foomatic-addpjloptions"
section: "8"
letter: "f"
url: "/docs/linux/man/8-foomatic-addpjloptions/"
description: "foomatic-addpjloptions – Format PJL option information the for foomatic database"
---

<p>foomatic-addpjloptions – Format PJL option information the for foomatic database</p> <h2>SYNOPSIS</h2>
<p>foomatic-addpjloptions [-dafis][-o dir] -p printer_ID [pjl_info_file]</p><p>foomatic-addpjloptions [-dafq] [pjl_info_file]</p><p>foomatic-addpjloptions -h</p><h2>Description</h2>
<p><b>foomatic-addpjloptions</b> formats the PJL information file (or STDIN) into a format usable by the Foomatic database.</p>

 <h3>Options</h3>
<dl> 
<dt><b>-a</b></dt> 
<dd>Convert all PJL options in the information file.  </dd> 
<dt><b>-d</b></dt> 
<dd>Enable debugging information.  </dd> 
<dt><b>-f</b></dt> 
<dd>Do not ask for permission, force conversion.  </dd> 
<dt><b>-h</b></dt> 
<dd>Print a help message and exit.  </dd> 
<dt><b>-q</b></dt> 
<dd>Print a summary of the PJL information. This output is not compatible with the foomatic database, and is useful for debugging.  </dd> 
<dt><b>-s</b></dt> 
<dd>Produce a single option file containing all the option values.  </dd> 
<dt><b>-o</b><i> dir</i></dt> 
<dd>The directory the option information files are written to.  </dd> 
<dt><b>-p</b><i> printer_ID</i></dt> 
<dd>Name of the printer in the foomatic database. This is used to extract printer manufacturer and model information.  </dd> 
<dt><b>pjl_info_file</b></dt> 
<dd>File with PJL information returned by the printer. If this filename is not provided, the PJL options are taken from standard input.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/usr/share/foomatic/templates/pjl*.xml</b></dt> 
<dd>Template files for option information.  </dd> 
<dt><b>./foomatic-db/opts</b></dt> 
<dd>Option information stored in this directory.   </dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>foomatic-addpjloptions</b> returns 0 on success, and a nonzero value on failure.</p>
 <h2>AUTHOR</h2>
<p>Manfred Wassmann &lt;<i>manolo@NCC-1701.B.Shuttle.de</i>&gt; for the foomatic project using output from the associated binary.</p>
<p>Modified by Patrick Powell (&lt;papowell at astart.com&gt;).</p>
 <h2>BUGS</h2>
<p>Please post bug reports on</p>
<p>http://lists.freestandards.org/mailman/listinfo/printing-foomatic</p>
