---
title: "AptPkg::PkgRecords(3)"
name: "aptpkg-pkgrecords"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aptpkg-pkgrecords/"
description: "AptPkg::PkgRecords – APT package description class"
---

<p>AptPkg::PkgRecords – APT package description class</p> <h2>SYNOPSIS</h2>
<pre><code>use AptPkg::PkgRecords;</code></pre><h2>DESCRIPTION</h2>
<p>The AptPkg::PkgRecords module provides an interface to the parsed contents of package files.</p> <h3>AptPkg::PkgRecords</h3>
<p>The AptPkg::PkgRecords package Implements the <b>APT</b> pkgRecords class.</p>
<p>An instance of the AptPkg::PkgRecords class may be fetched using the &quot;packages&quot; method from an AptPkg::Cache object.</p>
<p><i>Methods</i></p>
<dl> 
<dt>lookup(<i>PACK</i>)</dt> 
<dd>Return a hash (or hash reference, depending on context) for the given package. <p><i>PACK</i> may either be an AptPkg::Cache::VerFile object, an AptPkg::Cache::DescFile object or a package name.</p> <p>The hash contains the following keys:</p> </dd>
</dl> 
<p>&quot;FileName&quot;, &quot;Checksum-FileSize&quot;, &quot;MD5Hash&quot;, &quot;SHA256&quot;, &quot;SourcePkg&quot;, &quot;SourceVer&quot;, &quot;Maintainer&quot;, &quot;ShortDesc&quot;, &quot;LongDesc&quot; and &quot;Name&quot;.</p> <p>with values taken from the packages or translation file.</p>
<p>Note that &quot;LongDesc&quot; is generally not useful for AptPkg::Cache::VerFile objects, which refer to the Packages file, as these no longer contain the full description (now in the Translation files).</p>
<p>If <i>PACK</i> is a package name, these additional values are set:</p>

<p>&quot;Section&quot; and &quot;VerStr&quot;.</p> <p>and the following values are overridden with the translated versions:</p>

<p>&quot;ShortDesc&quot; and &quot;LongDesc&quot;.</p>  <h2>SEE ALSO</h2>
<p><b>AptPkg::Cache</b>(3pm), <b>AptPkg</b>(3pm).</p> <h2>AUTHOR</h2>
<p>Brendan O'Dea &lt;bod@debian.org&gt;</p>
