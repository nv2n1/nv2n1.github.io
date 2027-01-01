---
title: "Alien::Package::Slp(3)"
name: "alien-package-slp"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-package-slp/"
description: "Alien::Package::Slp – an object that represents a slp package"
---

<p>Alien::Package::Slp – an object that represents a slp package</p> <h2>DESCRIPTION</h2>
<p>This is an object class that represents a slp package. It is derived from Alien::Package.</p> <h2>CLASS DATA</h2>
<p>The following data is global to the class, and is used to describe the slp package format, which this class processes directly.</p>
<dl> 
<dt>footer_size</dt> 
<dd>Complete sizeof(slpformat) from slp.h in the stampede package manager source.</dd> 
<dt>footer_packstring</dt> 
<dd>This is the pack format string for the footer. (A=space terminated character, I=unsigned integer.)</dd> 
<dt>footer_version</dt> 
<dd>What package format are we up to now? (Lowest one this is still compatible with.)</dd> 
<dt>archtrans</dt> 
<dd>This is a translation table between architectures and the number that represents them in a slp package.</dd> 
<dt>fieldlist</dt> 
<dd>This is a list of all the fields in the order they appear in the footer.</dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>compresstype</dt> 
<dd>Holds the compression type used in the slp file.</dd> 
<dt>slpkgversion</dt> 
<dd>Holds the slp package format version of the slp file.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>checkfile</dt> 
<dd>Detect slp files by their extension.</dd> 
<dt>install</dt> 
<dd>Install a slp. Pass in the filename of the slp to install.</dd> 
<dt>getfooter</dt> 
<dd>Pulls the footer out of the slp file and returns it.</dd> 
<dt>scan</dt> 
<dd>Implement the scan method to read a slp file.</dd> 
<dt>unpack</dt> 
<dd>Unpack a slp file. They can be compressed in various ways, depending on what is in the compresstype field.</dd> 
<dt>build</dt> 
<dd>Build a slp.</dd> 
<dt>conffiles</dt> 
<dd>Set/get conffiles. <p>When the conffiles are set, the format used by slp (a colon-delimited list) is turned into the real list that is used internally. The list is changed back into slp's internal format when it is retrieved.</p> </dd> 
<dt>copyright</dt> 
<dd>Set/get copyright. <p>When the copyright is set, the number used by slp is changed into a textual description. This is changed back into a number when the value is retrieved.</p> </dd> 
<dt>arch</dt> 
<dd>Set/get arch. <p>When the arch is set, the number used by slp is changed into a textual description. This is changed back into a number when the value is retrieved.</p> </dd> 
<dt>release</dt> 
<dd>Set/get release version. <p>When the release version is retrieved, it is converted to an unsigned integer, as is required by the slp package format.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joey@kitenet.net&gt;</p>
