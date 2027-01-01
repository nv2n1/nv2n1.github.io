---
title: "PDL::IO::FastRaw(3)"
name: "pdl-io-fastraw"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-io-fastraw/"
description: "PDL::IO::FastRaw – A simple, fast and convenient io format for PerlDL."
---

<p>PDL::IO::FastRaw -- A simple, fast and convenient io format for PerlDL.</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL;
 use PDL::IO::FastRaw;
 writefraw($pdl,"fname");         # write a raw file
 $pdl2 = readfraw("fname");       # read a raw file
 $pdl2 = PDL-&gt;readfraw("fname");
 gluefraw($pdlx, "fname");        # append to existing file
 $pdlx-&gt;gluefraw("fname");
 $pdl3 = mapfraw("fname2",{ReadOnly =&gt; 1}); # mmap a file, don't read yet
 $pdl4 = maptextfraw("fname3",{...}); # map a text file into a 1-D pdl.</code></pre><h2>DESCRIPTION</h2>
<p>This is a very simple and fast io format for PerlDL. The disk data consists of two files, a header metadata file in ASCII and a binary file consisting simply of consecutive bytes, shorts or whatever.</p>
<p>It is hoped that this will not only make for a simple PerlDL module for saving and retrieving these files but also make it easy for other programs to use these files.</p>
<p>The format of the ASCII header is simply</p>

<pre>        &lt;typeid&gt;
        &lt;ndims&gt;
        &lt;dim0&gt; &lt;dim1&gt; ...
</pre>
<p>You should probably stick with the default header name. You may want to specify your own header, however, such as when you have a large collection of data files with identical dimensions and data types. Under these circumstances, simply specify the &quot;Header&quot; option in the options hash.</p>
<p>The binary files are in general NOT interchangeable between different architectures since the binary file is simply dumped from the memory region of the ndarray. This is what makes the approach efficient.</p>
<p>It is also possible to mmap the file which can give a large speedup in certain situations as well as save a lot of memory by using a disk file as virtual memory. When a file is mapped, parts of it are read only as they are accessed in the memory (or as the kernel decides: if you are reading the pages in order, it may well preread some for you).</p>
<p>Note that memory savings and copy-on-write are operating-system dependent - see Core.xs and your operating system documentation for exact semantics of whatever. Basically, if you write to a mmapped file without &quot;ReadOnly&quot;, the change will be reflected in the file immediately. &quot;ReadOnly&quot; doesn't really make it impossible to write to the ndarray but maps the memory privately so the file will not be changed when you change the ndarray. Be aware though that mmapping a 40Mb file without &quot;ReadOnly&quot; spends no virtual memory but with &quot;ReadOnly&quot; it does reserve 40Mb.</p> <h3>Example: Converting ASCII to raw</h3>
<p>You have a whole slew of data files in ASCII from an experiment that you ran in your lab. You're still tweaking the analysis and plots, so you'd like if your data could load as fast as possible. Eventually you'll read the data into your scripts using &quot;readfraw&quot;, but the first thing you might do is create a script that converts all the data files to raw files:</p>

<pre> #!/usr/bin/perl
 # Assumes that the data files end with a .asc or .dat extension
 # and saves the raw file output with a .bdat extension.
 # call with
 #  &gt;./convert_to_raw.pl file1.dat file2.dat ...
 # or
 #  &gt;./convert_to_raw.pl *.dat
 
 use PDL;
 use PDL::IO::FastRaw;  # for saving raw files
 use PDL::IO::Misc;             # for reading ASCII files with rcols
 while(shift) {                 # run through the entire supplied list of file names
         ($newName = $_) =~ s/\.(asc|dat)/.bdat/;
         print &quot;Saving contents of $_ to $newName\n&quot;;
         $data = rcols($_);
         writefraw($data, $newName);
 }
</pre> <h3>Example: readfraw</h3>
<p>Now that you've got your data into a raw file format, you can start working on your analysis scripts. If you scripts used &quot;rcols&quot; in the past, the reading portion of the script should go much, much faster now:</p>

<pre> #!/usr/bin/perl
 # My plotting script.
 # Assume I've specified the files to plot on the command line like
 #  &gt;./plot_script.pl file1.bdat file2.bdat ...
 # or
 #  &gt;./plot_script.pl *.bdat
 
 use PDL;
 use PDL::IO::FastRaw;
 while(shift) {                 # run through the entire supplied list of file names
         $data = readfraw($_);
         my_plot_func($data);
 }
</pre> <h3>Example: Custom headers</h3>
<p>In the first example, I allow &quot;writefraw&quot; to use the standard header file name, which would be &quot;file.bdat.hdr&quot;. However, I often measure time series that have identical length, so all of those header files are redundant. To fix that, I simply pass the Header option to the &quot;writefraw&quot; command. A modified script would look like this:</p>

<pre> #!/usr/bin/perl
 # Assumes that the data files end with a .asc or .dat extension
 # and saves the raw file output with a .bdat extension.
 # call with
 #  &gt;./convert_to_raw.pl [-hHeaderFile] &lt;fileglob&gt; [-hHeaderFile] &lt;fileglob&gt; ...
 
 use PDL;
 use PDL::IO::FastRaw;  # for saving raw files
 use PDL::IO::Misc;             # for reading ASCII files with rcols
 my $header_file = undef;
 CL_OPTION: while($_ = shift @ARGV) {   # run through the entire list of command-line options
         if(/-h(.*)/) {
                 $header_file = $1;
                 next CL_OPTION;
         }
         ($newName = $_) =~ s/\.(asc|dat)/.bdat/;
         print &quot;Saving contents of $_ to $newName\n&quot;;
         $data = rcols($_);
         writefraw($data, $newName, {Header =&gt; $header_file});
 }
</pre>
<p>Modifying the read script is left as an exercise for the reader. :]</p> <h3>Example: Using mapfraw</h3>
<p>Sometimes you'll want to use &quot;mapfraw&quot; rather than the read/write functions. In fact, the original author of the module doesn't use the read/write functions anymore, prefering to always use &quot;mapfraw&quot;. How would you go about doing this?</p>
<p>Assuming you've already saved your data into the raw format, the only change you would have to make to the script in example 2 would be to change the call to &quot;readfraw&quot; to &quot;mapfraw&quot;. That's it. You will probably see differences in performance, though I (David Mertens) couldn't tell you about them because I haven't played around with &quot;mapfraw&quot; much myself.</p>
<p>What if you eschew the use of &quot;writefraw&quot; and prefer to only use &quot;mapfraw&quot;? How would you save your data to a raw format? In that case, you would have to create a &quot;mapfraw&quot; ndarray with the correct dimensions first using</p>

<pre> $ndarray_on_hd = mapfraw('fname', {Creat =&gt; 1, Dims =&gt; [dim1, dim2, ...]});
</pre>
<p>Note that you must specify the dimensions and you must tell &quot;mapfraw&quot; to create the new ndarray for you by setting the &quot;Creat&quot; option to a true value, not &quot;Create&quot; (note the missing final 'e').</p> <h2>FUNCTIONS</h2> <h3>writefraw</h3>
<p>Write a raw format binary file</p>

<pre> writefraw($pdl,&quot;fname&quot;);
 writefraw($pdl,&quot;fname&quot;, {Header =&gt; 'headerfname'});
</pre>
<p>The &quot;writefraw&quot; command supports the following option:</p>
<dl> 
<dt>Header</dt> 
<dd>Specify the header file name.</dd>
</dl> <h3>readfraw</h3>
<p>Read a raw format binary file</p>

<pre> $pdl2 = readfraw(&quot;fname&quot;);
 $pdl2 = PDL-&gt;readfraw(&quot;fname&quot;);
 $pdl2 = readfraw(&quot;fname&quot;, {Header =&gt; 'headerfname'});
</pre>
<p>The &quot;readfraw&quot; command supports the following option:</p>
<dl> 
<dt>Header</dt> 
<dd>Specify the header file name.</dd>
</dl> <h3>gluefraw</h3>
<p>Append a single data item to an existing binary file written by &quot;writefraw&quot;. Error if dims not compatible with existing data.</p>

<pre>  gluefraw($file, $pdl[, $opts]);
</pre> <h3>mapfraw</h3>
<p>Memory map a raw format binary file (see the module docs also)</p>

<pre> $pdl3 = mapfraw(&quot;fname2&quot;,{ReadOnly =&gt; 1});
</pre>
<p>The &quot;mapfraw&quot; command supports the following options (not all combinations make sense):</p>
<dl> 
<dt>Dims, Datatype</dt> 
<dd>If creating a new file or if you want to specify your own header data for the file, you can give an array reference and a scalar, respectively.</dd> 
<dt>Creat</dt> 
<dd>Create the file. Also writes out a header for the file.</dd> 
<dt>Trunc</dt> 
<dd>Set the file size. Automatically enabled with &quot;Creat&quot;. NOTE: This also clears the file to all zeroes.</dd> 
<dt>ReadOnly</dt> 
<dd>Disallow writing to the file.</dd> 
<dt>Header</dt> 
<dd>Specify the header file name.</dd>
</dl> <h3>maptextfraw</h3>
<p>Memory map a text file (see the module docs also).</p>
<p>Note that this function maps the raw format so if you are using an operating system which does strange things to e.g. line delimiters upon reading a text file, you get the raw (binary) representation.</p>
<p>The file doesn't really need to be text but it is just mapped as one large binary chunk.</p>
<p>This function is just a convenience wrapper which firsts &quot;stat&quot;s the file and sets the dimensions and datatype.</p>

<pre> $pdl4 = maptextfraw(&quot;fname&quot;, {options}
</pre>
<p>The options other than Dims, Datatype of &quot;mapfraw&quot; are supported.</p> <h2>BUGS</h2>
<p>Should be documented better. &quot;writefraw&quot; and &quot;readfraw&quot; should also have options (the author nowadays only uses &quot;mapfraw&quot; ;)</p> <h2>AUTHOR</h2>
<p>Copyright (C) Tuomas J. Lukka 1997. All rights reserved. There is no warranty. You are allowed to redistribute this software / documentation under certain conditions. For details, see the file COPYING in the PDL distribution. If this file is separated from the PDL distribution, the copyright notice should be included in the file.</p>
