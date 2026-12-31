---

title: "foomatic-compiledb(1)"
name: "foomatic-compiledb"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foomatic-compiledb/"
description: "foomatic-compiledb – Compile the Foomatic printer/driver database"
---

<p>foomatic-compiledb – Compile the Foomatic printer/driver database</p> <h2>SYNOPSIS</h2>
<pre><code>foomatic-compiledb [ -t type ] [ -f ] [ -j n ] [ driver ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>foomatic-compiledb</b> generates all PPD files or Foomatic combo XML files for all possible printer/driver combos, or only for a selected range of drivers. It generally should not be necessary except for people who want to generate a set of Foomatic data files for distribution. For configuring single printers <b><a href="/docs/linux/man/1-foomatic-ppdfile/">foomatic-ppdfile</a>(1)</b> and especially <b><a href="/docs/linux/man/1-foomatic-configure/">foomatic-configure</a>(1)</b> will automagically compute just what they need.</p>
 <h3>Options</h3>
<dl> 
<dt><b>-t</b><i> type</i></dt> 
<dd>Output file type, either ppd or xml.  </dd> 
<dt><b>-f</b></dt> 
<dd>Force: Write into the destination directory even if it already exists.  </dd> 
<dt><b>-j</b><i> n</i></dt> 
<dd>n = number of work processes to run  </dd> 
<dt><i>driver ...</i></dt> 
<dd>only generate data files for these driver(s)  </dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-foomatic-ppdfile/">foomatic-ppdfile</a></i>(1),<i><a href="/docs/linux/man/1-foomatic-configure/">foomatic-configure</a></i>(1)</p>
 <h2>EXIT STATUS</h2>
<p><b>foomatic-compiledb</b> returns 0 unless something unexpected happens.</p>
 <h2>AUTHORS</h2>
<p>Manfred Wassmann &lt;<i>manolo@NCC-1701.B.Shuttle.de</i>&gt; and Till Kamppeter &lt;<i>till.kamppeter@gmail.com</i>&gt; for the foomatic project using output from the associated binary.</p>
 <h2>BUGS</h2>
<p>Existing files are always conserved instead of older files being overwritten. So deleting the destination directory (rm -rf dir) and calling foomatic-compiledb without the -f option is recommended.</p>
<p>Please post bug reports on</p>
<p>http://lists.freestandards.org/mailman/listinfo/printing-foomatic</p>
