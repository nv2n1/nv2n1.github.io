---
title: "cdtool2cddb(1)"
name: "cdtool2cddb"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdtool2cddb/"
description: "cdtool2cddb – convert .cdtooldb file to set of CDDB files"
---

<p>cdtool2cddb – convert .cdtooldb file to set of CDDB files</p>
 <h2>SYNOPSIS</h2>
<pre><code>cdtool2cddb [-rvx] [-d dir] [-l len] [input...]</code></pre><h2>DESCRIPTION</h2>
<p><i>cdtool2cddb</i> converts one or more <b>.cdtooldb</b> files to <b>CDDB</b>-format files suitable for using with many CD player applications. The output is a set of files, each named for the 32-bit hexadecimal CDDB ID number of a given audio CD. These files are placed in the current directory unless <i>-d</i> is specified.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b><i> directory</i></dt> 
<dd>Specify the output directory. This is where the 8-digit output filenames go. There will be one file for each CD definition in your <b>.cdtooldb</b> file(s).</dd> 
<dt><b>-l</b><i> length</i></dt> 
<dd>Specify the maximum line length for the output file. Comment lines may be any length, but the <i>CDDB</i> format specifies that data lines must wrap at 76 characters. Thus, this is the default for <i>cdtool2cddb</i>, but you may change it if you wish.</dd> 
<dt><b>-r</b></dt> 
<dd>At least one CD player application (<i>groovycd</i>) requires lines of its <i>CDDB</i> files to end with CR-LF, because they come over the network that way. The <b>-r</b> option tells <i>cdtool2cddb</i> to output such lines; otherwise lines will end with LF only.</dd> 
<dt><b>-v</b></dt> 
<dd>Increment the verbosity level.</dd> 
<dt><b>-x</b></dt> 
<dd>Use an alternate identification string in the output file. If you wish to upload a <i>CDDB</i> file to a <i>CDDB</i> server via e-mail, the server will probably check the ID string in the file to make sure it is from a &quot;trusted&quot; CD player application. <i>cdtool</i> is not trusted, but <i>xmcd</i> is, so the <b>-x</b> option pretends we are <i>xmcd</i>.</dd>
</dl>
 <h2>FILES</h2>
<dl> 
<dt><b>~/.cdtooldb</b></dt> 
<dd>A typical cdtooldb input file</dd> 
<dt><b>/var/lib/cddb/misc</b>, <b>~/.groovycd</b></dt> 
<dd>Typical output directories (see <b>-d</b>).  </dd>
</dl> <h2>SEE ALSO</h2>
<p>cdir(1), cdown(1), cdadd(1)</p> <h2>AUTHOR</h2>
<p>Peter Samuelson &lt;peter@cadcamlab.org&gt;</p>
