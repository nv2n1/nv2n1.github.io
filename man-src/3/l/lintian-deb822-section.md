---
title: "Lintian::Deb822::Section(3)"
name: "lintian-deb822-section"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-deb822-section/"
description: "Lintian::Deb822::Section – A paragraph in a control file"
---

<p>Lintian::Deb822::Section -- A paragraph in a control file</p> <h2>SYNOPSIS</h2>
<pre><code> use Lintian::Deb822::Section;</code></pre><h2>DESCRIPTION</h2>
<p>Represents a paragraph in a Deb822 control file.</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>legend</dt> 
<dd>Returns exact field names for their lowercase versions.</dd> 
<dt>verbatim</dt> 
<dd>Returns a hash to the raw, unedited and verbatim field values.</dd> 
<dt>unfolded</dt> 
<dd>Returns a hash to unfolded field values. Continuations lines have been connected.</dd> 
<dt>positions</dt> 
<dd>The original line positions.</dd> 
<dt>trimmed_list(FIELD [, SEPARATOR])</dt> 
 
<dt>unfolded_value (FIELD)</dt> 
<dd>This method returns the unfolded value of the control field FIELD in the control file for the package. For a source package, this is the *.dsc file; for a binary package, this is the control file in the control section of the package. <p>If FIELD is passed but not present, then this method returns undef.</p> </dd> 
<dt>value (FIELD)</dt> 
<dd>If FIELD is given, this method returns the value of the control field FIELD.</dd> 
<dt>untrimmed_value (FIELD)</dt> 
<dd>If FIELD is given, this method returns the value of the control field FIELD.</dd> 
<dt>text (FIELD)</dt> 
 
<dt>store (FIELD, VALUE)</dt> 
 
<dt>drop (FIELD)</dt> 
 
<dt>declares (NAME)</dt> 
<dd>Returns a boolean for whether the named field exists.</dd> 
<dt>names</dt> 
<dd>Returns an array with the literal field names.</dd> 
<dt>literal_name</dt> 
<dd>Returns an array with the literal, true case field names.</dd> 
<dt>position</dt> 
<dd>With an argument, returns the starting line of the named field. <p>Without an argument, return the starting line of the paragraph.</p> </dd> 
<dt>extra</dt> 

</dl> <h2>AUTHOR</h2>
<p>Originally written by Felix Lechner &lt;felix.lechner@lease-up.com&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
