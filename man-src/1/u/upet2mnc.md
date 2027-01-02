---
title: "upet2mnc(1)"
name: "upet2mnc"
section: "1"
letter: "u"
url: "/docs/linux/man/1-upet2mnc/"
description: "upet2mnc – convert a Concorde microPET format file to a MINC format file."
---

<p>upet2mnc – convert a Concorde microPET format file to a MINC format file.</p>
 <h2>SYNOPSIS</h2>
<p>upet2mnc [&lt;options&gt;] &lt;infile&gt; &lt;outfile.mnc&gt;</p><p>upet2mnc -help</p><h2>DESCRIPTION</h2>
<p>The <b>upet2mnc</b> command is used to convert Concorde microPET format files to MINC format.</p>
<p>The microPET format consists of two files, a binary image and a text header. The header file generally has the same name as the image with the suffix &quot;.hdr&quot; appended. Normally you can specify the name of either the binary image or the text header file on the command line. However, both of the files should be in the same directory for the converter to locate both files correctly.</p>
 <h2>OPTIONS</h2>
<p>Note that options can be specified in abbreviated form (as long as they are unique) and can be given anywhere on the command line.</p>

<dl> 
<dt><b>-head</b></dt> 
<dd>Orient the image according to typical neurological conventions, with the Y axis oriented from the posterior to anterior, the Z axis oriented from inferior to superior, and X oriented from patient left to patient right.  </dd> 
<dt><b>-body</b></dt> 
<dd>Orient the image such that the Y axis is oriented from superior to inferior, the Z axis is oriented from posterior to anterior, and X from patient left to patient right.  </dd> 
<dt><b>-quiet</b></dt> 
<dd>Quiet operation - do not print progress or debugging information.  </dd>
</dl> <h2>Generic options for all commands</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and abort</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program and library versions and abort  </dd>
</dl> <h2>AUTHOR</h2>
<p>Robert Vincent (bert@bic.mni.mcgill.ca)</p>
 <h2>COPYRIGHTS</h2>
<p>Copyrights 2005 by Robert Vincent for the Montreal Neurological Institute.</p>
