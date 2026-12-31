---

title: "foomatic-datafile(1)"
name: "foomatic-datafile"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foomatic-datafile/"
description: "foomatic-ppdfile – Generate a PPD file for a given printer/driver combo"
---

<p>foomatic-ppdfile – Generate a PPD file for a given printer/driver combo</p> <h2>SYNOPSIS</h2>
<pre><code>foomatic-ppdfile [-w] [-d &lt;driver&gt;] -p &lt;printerid&gt;
foomatic-ppdfile [-A] [-P pattern]
foomatic-ppdfile -h</code></pre><h2>DESCRIPTION</h2>
<p>The first form of the <b>foomatic-ppdfile</b> to compute the spooler-independent Foomatic PPD file for any valid printer/driver combo available in the Foomatic database, both for printing with <b><a href="/docs/linux/man/1-foomatic-rip/">foomatic-rip</a>(1)</b> and for applications/clients being able to access the printer's options. The PPD file is returned on standard output. If the driver is not specified, the default driver is used.</p>

<p>The second form of the <b>foomatic-ppdfile</b> program will search the printer database and return either all printer entries or those whose name and/or model information match a regular expression.</p>

<p>The last form prints a help message and exits.</p>
 <h3>Options</h3>
<dl> 
<dt><b>-d</b><i> drivername</i></dt> 
<dd>The (optional) driver name to use. If the driver name is not supplied, the default or first driver in the printers compatible driver list is used.  </dd> 
<dt><b>-p</b></dt> 
<dd>printer id The printer id.  </dd> 
<dt><b>-w</b></dt> 
<dd>Return a PPD file that conforms to the Microsoft Windows format limitations.  </dd> 
<dt><b>-A</b></dt> 
<dd>Return all printer entries in the database.  </dd> 
<dt><b>-P</b><i>pattern</i></dt> 
<dd>Return all printer entries in the database which match the regular expression.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-foomatic-rip/">foomatic-rip</a></i>(1)</p>
 <h2>EXIT STATUS</h2>
<p><b>foomatic-ppdfile</b> returns 0 on success, 1 otherwise.</p>
 <h2>AUTHOR</h2>
<p>Manfred Wassmann &lt;<i>manolo@NCC-1701.B.Shuttle.de</i>&gt; for the foomatic project using output from the associated binary.</p>
<p>Modified and updated by Patrick Powell &lt;<i>papowell at astart.com&gt;.</i></p>
 <h2>BUGS</h2>
<p>None so far.</p>
<p>Please post bug reports on</p>
<p>http://lists.freestandards.org/mailman/listinfo/printing-foomatic</p>
