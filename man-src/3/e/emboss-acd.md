---
title: "EMBOSS::ACD(3)"
name: "emboss-acd"
section: "3"
letter: "e"
url: "/docs/linux/man/3-emboss-acd/"
description: "EMBOSS::ACD – parse EMBOSS ACD (AJAX Command Definition) files"
---

<p>EMBOSS::ACD – parse EMBOSS ACD (AJAX Command Definition) files</p> <h2>AUTHOR</h2>
<p>Luke McCarthy &lt;lukem@gene.pbi.nrc.ca&gt;</p> <h2>SYNOPSIS</h2>
<pre><code>  use EMBOSS::ACD;
  
  $acd = EMBOSS::ACD-&gt;new($acdfile);
  
  $application = $acd-&gt;name;
  
  $description = $acd-&gt;documentation;
  @groups = $acd-&gt;groups;
  
  foreach $parameter ($acd-&gt;param) {
        while (($attribute, $value) = each %$parameter) {
                ...
        }
  }</code></pre><h2>DESCRIPTION</h2>
<p>EMBOSS::ACD parses EMBOSS Ajax Command Definition files and provides object-oriented access to the data contained therein.</p>
<p>For a complete specification of the ACD format, see http://emboss.sourceforge.net/developers/acd</p>
<p>Note that no checks are performed to ensure that the ACD file is semantically valid. Specifically, datatypes and attributes that aren't defined in the specification can occur in the file and will be parsed as normal. This is a good thing, as the module remains useful even if new datatypes are added by local developers or the EMBOSS crew.</p>
<p>Public methods are described below:</p>
<dl> 
<dt>new($acdfile)</dt> 
<dd>Parses the specified ACD file. Returns a new EMBOSS::ACD object on success, and dies on failure. <p>$acdfile is the full path to a valid ACD file.</p> </dd> 
<dt><b>name()</b></dt> 
<dd>Returns the name of the application whose ACD file was parsed.</dd> 
<dt><b>documentation()</b></dt> 
<dd>Returns a short description of the application whose ACD file was parsed.</dd> 
<dt><b>groups()</b></dt> 
<dd>Returns a list of functional groups to which the application belongs. For a list of possible groups, see http://emboss.sourceforge.net/developers/acd/syntax.html#sect2214</dd> 
<dt>param($param)</dt> 
<dd>Returns a reference to a hash describing the specified parameter. The hash contains key-value pairs corresponding to the attributes specified in the ACD file, plus the keys 'name' and 'datatype'. The value of the 'datatype' key is the canonical name of the data type, regardless of any abbreviation in the ACD file. For a list of possible data types, see http://emboss.sourceforge.net/developers/acd/syntax.html#sect23 <p>If no parameter is specified, a list of all parameters is returned. The members of the list are hash references as described above.</p> <p>Note that, in accordance with the ACD specification, attribute names are not expanded if they are abbreviated in the ACD file.</p> <p>$param is either undefined (see above) or the name of the desired parameter.</p> </dd> 
<dt>canonical_datatype($datatype)</dt> 
<dd>Returns the canonical name of the specified abbreviated datatype, or undefined if the abbreviation is ambiguous or not recognized.</dd>
</dl> <h2>BUGS</h2>
<p>None that I know of...</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 Luke McCarthy. All rights reserved. This program is free software. You may copy or redistribute it under the same terms as Perl itself.</p>
