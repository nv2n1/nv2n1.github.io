---
title: "Dpkg::Control::Info(3)"
name: "dpkg-control-info"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-control-info/"
description: "Dpkg::Control::Info – parse files like debian/control"
---

<p>Dpkg::Control::Info – parse files like debian/control</p> <h2>DESCRIPTION</h2>
<p>It provides a class to access data of files that follow the same syntax as <i>debian/control</i>.</p> <h2>METHODS</h2>
<dl> 
<dt>$c = Dpkg::Control::Info-&gt;new(%opts)</dt> 
<dd>Create a new Dpkg::Control::Info object. Loads <i>debian/control</i> by default. If a single scalar is passed, it will be used as the filename to load instead of the default. If filename is &quot;-&quot;, it parses the standard input. If filename is undef no loading will be performed. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>filename</b></dt> 
<dd>Loads the file from the filename, instead of <i>debian/control</i>.</dd>
</dl> 
<dl> 
<dt>$c-&gt;<b>reset()</b></dt> 
<dd>Resets what got read.</dd> 
<dt>$c-&gt;parse($fh, $description)</dt> 
<dd>Parse a control file from the given filehandle. Exits in case of errors. $description is used to describe the filehandle, ideally it's a filename or a description of where the data comes from. It is used in error messages. The data in the object is reset before parsing new control files.</dd> 
<dt>$c-&gt;load($file)</dt> 
<dd>Load the content of $file. Exits in case of errors. If file is &quot;-&quot;, it loads from the standard input.</dd> 
<dt>$c-&gt;[0]</dt> 
 
<dt>$c-&gt;<b>get_source()</b></dt> 
<dd>Returns a Dpkg::Control object containing the fields concerning the source package.</dd> 
<dt>$c-&gt;get_pkg_by_idx($idx)</dt> 
<dd>Returns a Dpkg::Control object containing the fields concerning the binary package numbered $idx (starting at 1).</dd> 
<dt>$c-&gt;get_pkg_by_name($name)</dt> 
<dd>Returns a Dpkg::Control object containing the fields concerning the binary package named $name.</dd> 
<dt>$c-&gt;<b>get_packages()</b></dt> 
<dd>Returns a list containing the Dpkg::Control objects for all binary packages.</dd> 
<dt>$str = $c-&gt;output([$fh])</dt> 
<dd>Return the content info into a string. If $fh is specified print it into the filehandle.</dd> 
<dt>&quot;$c&quot;</dt> 
<dd>Return a string representation of the content.</dd> 
<dt>@{$c}</dt> 
<dd>Return a list of Dpkg::Control objects, the first one is corresponding to source information and the following ones are the binary packages information.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.01 (dpkg 1.18.0)</h3>
<p>New argument: The $c-&gt;<b>new()</b> constructor accepts an %opts argument.</p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
