---
title: "atfsit(1)"
name: "atfsit"
section: "1"
letter: "a"
url: "/docs/linux/man/1-atfsit/"
description: "atfsit – A program to prepare files for version control"
---

<p>atfsit – A program to prepare files for version control</p> <h2>SYNOPSIS</h2>
<pre><code>atfsit [ -cFhfsmM ] [ -qad ] [ -Iflags ] [ -Rflags ] [ -tdirectory ] file1 ...</code></pre><h2>DESCRIPTION</h2>
<p><i>Atfsit</i> is a semi-intelligent program to prepare files for <i>ShapeTools version control.</i> This involves putting the correct type of headings at the top of the file so that <i>retrv</i> will update a header and log changes in the file.</p>
<p>By default, <i>atfsit</i> will use default headers ``hard-wired'' into itself for each different file type that it ``knows'' about. (See below for list of known file types).</p>
<p>If the -t<i>directory</i> option is specified, then <i>atfsit</i> will use ``.template.suffix'' files (where ``suffix'' is a suffix that <i>atfsit</i> ``knows'' about) found in <i>directory.</i> If a directory name is not specified on the command line, then the environment variable TEMPLATES is used. If $TEMPLATES is not set, then the environment variable, HOME is tried.</p>
<p>The following template files are recognized:</p>

<pre>	Template Name	File Type
	---------------------------------------
	.template.c	Standard C
	.template.h	C Include
	.template.f	Fortran
	.template.sh	Shell Script
	.template.make	Makefile
	.template.man	Manual</pre>

<p><i>Atfsit</i> is ``semi-intelligent'' in that it can guess the type of headers to put in the file by the type of file (C program, C include, makefile, shell script, or manual). It determines the file type by looking at the name of the file. If the name of the file is ``Makefile'' or ``makefile'', then the file type is taken to be for <i><a href="/docs/linux/man/1-make/">make</a>(1).</i> The suffix after the last ``.'' in the file name is then used. The following table shows the suffixes that <i>atfsit</i> knows about:</p>
<pre>	Suffix	File Type
	---------------------------------------------
	c	C Program
	F	C Program (with compile flags)
	h	C Include
	f	Fortran
	mk	<i>Make(1)</i> file
	sh	Shell Script
	csh	Shell Script
	[1-9]	Manual (digits 1 - 9)</pre>
<p>If the environment variable ``ATFSDIR'' is present, then <i>atfsit</i> will attempt to make a link from it to ``AtFS'' in the current directory if the -<i>I</i> option is used and there is no directory called ``AtFS'' already, in the current directory. If the -<i>I</i> option is used and ``ATFSDIR'' is not specified in the environment, then a normal directory called ``AtFS'' will be created. This feature can be overrided with the -<i>d</i> option.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>c</b></dt> 
<dd>Force file type to be ``Standard C''.</dd> 
<dt><b>F</b></dt> 
<dd>Force file type to be ``Standard C''. Add a special header-line for recording of compile-time options in addition to the default header. The inserted line has the form static char *ConfFlg = CFFLGS<i>.</i> <i>CFFLGS must be a string value. As it is very inconvenient, to define</i> <i>the proper value of CFFLGS from the command-line, this feature is</i> <i>more intended to be used from within Makefiles.</i></dd> 
<dt><b>h</b></dt> 
<dd>Force file type to be ``C Include''.</dd> 
<dt><b>f</b></dt> 
<dd>Force file type to be ``Fortran''.</dd> 
<dt><b>M</b></dt> 
<dd>Force file type to be ``Manual''. Note: If you also specify the ``I<i>flags</i>'' option, <i>atfsit</i> will run <i>vadm(1)</i> to tell ShapeTools what kind of comment string to use for the manual file.</dd> 
<dt><b>s</b></dt> 
<dd>Force file type to be ``Shell Script''.</dd> 
<dt><b>m</b></dt> 
<dd>Force file type to be ``Makefile''. Note that this does the same thing as the -s option does. It just prints a different message.</dd> 
<dt><b>t</b></dt> 
<dd>Do not use any Template files for the headers.</dd> 
<dt><b>q</b></dt> 
<dd>Be quiet. Don't print out what is going on. Only error messages are printed.</dd> 
<dt><b>d</b></dt> 
<dd>Do not attempt to make the directory ``AtFS''. See above for more info.</dd> 
<dt><b>a</b></dt> 
<dd>Turn off auto guessing of file type.</dd> 
<dt><b>I<i>flags</i></b></dt> 
<dd>Check In file. Run <i>save(1)</i> on the file with ``flags'' being passed onto <i>save(1)</i> as the command line arguments.</dd> 
<dt><b>R<i>flags</i></b></dt> 
<dd>Run <i>vadm(1)</i> with ``flags'' as the command line arguments.</dd>
</dl> <h2>FILES</h2>
<p>/tmp/atfsit*	- temporary buffer <br/> ~/.template.* - template files to use as the header.</p> <h2>AUTHOR</h2>
<p>Michael Cooper (mcooper@usc-oberon.ARPA) <br/> Modified for use with <i>ShapeTools</i> by Axel.Mahler@cs.tu-berlin.de</p> <h2>SEE ALSO</h2>
<p>save(1), vadm(1), retrv(1).</p> <h2>DIAGNOSTICS</h2>
<p>Complains about the usual stuff. (i.e. - the specified file doesn't exist, or it can't read it...just things like that.)</p>
