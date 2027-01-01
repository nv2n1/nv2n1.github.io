---
title: "Lintian::Processable(3)"
name: "lintian-processable"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-processable/"
description: "Lintian::Processable – An (abstract) object that Lintian can process"
---

<p>Lintian::Processable -- An (abstract) object that Lintian can process</p> <h2>SYNOPSIS</h2>
<pre><code> use Lintian::Processable;</code></pre><h2>DESCRIPTION</h2>
<p>Instances of this perl class are objects that Lintian can process (e.g. deb files). Multiple objects can then be combined into groups, which Lintian will process together.</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>name</dt> 
<dd>Returns the name of the package.</dd> 
<dt>type</dt> 
<dd>Returns the type of package (e.g. binary, source, udeb ...)</dd> 
<dt>hints</dt> 
 
<dt>$proc-&gt;version</dt> 
<dd>Returns the version of the package.</dd> 
<dt>$proc-&gt;path</dt> 
<dd>Returns the path to the packaged version of actual package. This path is used in case the data needs to be extracted from the package.</dd> 
<dt>basename</dt> 
<dd>Returns the basename of the package path.</dd> 
<dt>$proc-&gt;architecture</dt> 
<dd>Returns the architecture(s) of the package. May return multiple values from changes processables. For source processables it is &quot;source&quot;.</dd> 
<dt>$proc-&gt;source_name</dt> 
<dd>Returns the name of the source package.</dd> 
<dt>$proc-&gt;source_version</dt> 
<dd>Returns the version of the source package.</dd> 
<dt>$proc-&gt;tainted</dt> 
<dd>Returns a truth value if one or more fields in this Processable is tainted. On a best effort basis tainted fields will be sanitized to less dangerous (but possibly invalid) values.</dd> 
<dt>fields</dt> 
<dd>Lintian::Deb822::Section with primary field values.</dd> 
<dt>$proc-&gt;pooldir</dt> 
<dd>Returns a reference to lab this Processable is in.</dd> 
<dt>$proc-&gt;basedir</dt> 
<dd>Returns the base directory of this package inside the lab.</dd> 
<dt>&quot;identifier&quot;</dt> 
<dd>Produces an identifier for this processable. The identifier is based on the type, name, version and architecture of the package.</dd> 
<dt>clean_field</dt> 
<dd>Cleans a field of evil characters to prevent traversal or worse.</dd> 
<dt>guess_name</dt> 

</dl> <h2>AUTHOR</h2>
<p>Originally written by Niels Thykier &lt;niels@thykier.net&gt; for Lintian. Substantial portions written by Russ Allbery &lt;rra@debian.org&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
<p>Lintian::Processable::Installable</p>
<p>Lintian::Processable::Buildinfo</p>
<p>Lintian::Processable::Changes</p>
<p>Lintian::Processable::Source</p>
<p>Lintian::Group</p>
