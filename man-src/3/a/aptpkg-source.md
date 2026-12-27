---
title: "AptPkg::Source(3)"
name: "aptpkg-source"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aptpkg-source/"
description: "AptPkg::Source – APT source package interface"
---

<p>AptPkg::Source – APT source package interface</p> <h2>SYNOPSIS</h2>
<pre><code>use AptPkg::Source;</code></pre><h2>DESCRIPTION</h2>
<p>The AptPkg::Source module provides an interface to <b>APT</b>'s source package lists.</p> <h3>AptPkg::Source</h3>
<p>The AptPkg::Source package implements the <b>APT</b> pkgSrcRecords class as a hash reference (inherits from AptPkg::hash). The hash is keyed on source or binary package name and the value is an array reference of the details of matching source packages.</p>
<p>Note that there is no iterator class, so it is not possible to get a list of all keys (with keys or each).</p>
<p><i>Constructor</i></p>
<dl> 
<dt>new([<i>SOURCELIST</i>])</dt> 
<dd>Instantiation of the object uses configuration from the $AptPkg::Config::_config object (automatically initialised if not done explicitly). <p>If no <i>SOURCELIST</i> is specified, then the value of Dir::Etc::sourcelist from the configuration object is used (generally /etc/apt/sources.list).</p> </dd>
</dl>
<p><i>Methods</i></p>
<dl> 
<dt>find(<i>PACK</i>, [<i>SRCONLY</i>])</dt> 
<dd>In a list context, return a list of source package details for the given <i>PACK</i>, which may either be a source package name, or the name of one of the binaries provided (unless <i>SRCONLY</i> is provided and true). <p>In a scalar context, the source package name of the first entry is returned.</p> </dd> 
<dt>get, exists</dt> 
<dd>These methods are used to implement the hashref abstraction: $obj-&gt;get($pack) and $obj-&gt;{$pack} are equivalent. <p>The get method has the same semantics as find, but returns an array reference in a scalar context.</p> </dd>
</dl>
<p>The list returned by the find (and get) methods consists of hashes which describe each available source package (in order of discovery from the deb-src files described in sources.list).</p>
<p>Each hash contains the following entries:</p>
<dl> 
<dt>Package</dt> 
 
<dt>Version</dt> 
 
<dt>Maintainer</dt> 
 
<dt>Section</dt> 
<dd>Strings giving the source package name, version, maintainer and section.</dd> 
<dt>AsStr</dt> 
<dd>The full source record as a string in Debian control file syntax &lt;https://www.debian.org/doc/debian-policy/ch-controlfields.html#s-controlsyntax&gt;, which is an RFC822-like set of key-value pairs with the values potentially wrapped. It is relatively trivial to parse:  <pre>  my %fields = map { split /:\s+/ } split /\n(?! )/, $as_str;
    </pre> </dd> 
<dt>Binaries</dt> 
<dd>A list of binary package names from the package.</dd> 
<dt>BuildDepends</dt> 
<dd>A hash describing the build dependencies of the package. Possible keys are:</dd>
</dl> 
<p>&quot;Build-Depends&quot;, &quot;Build-Depends-Indep&quot;, &quot;Build-Conflicts&quot;, &quot;Build-Conflicts-Indep&quot;.</p> <p>The values are a list of dependencies/conflicts with each item being a list containing the package name followed optionally by an operator and version number.</p>
<p>Operator values evaluate to a comparison string* (&gt;, &gt;=, etc) or one of the AptPkg::Dep:: constants in a numeric context (see &quot;pkgCache::Dep::DepCompareOp&quot; in <b>AptPkg</b>(3pm)).</p>
<p>*Note that this is a normalised, rather than Debian-style (&gt;&gt; vs &gt;) string.</p> <dl> 
<dt>Files</dt> 
<dd>A list of files making up the source package, each described by a hash containing the keys:</dd>
</dl> 
<p>&quot;Checksum-FileSize&quot;, &quot;MD5Hash&quot;, &quot;SHA256&quot;, &quot;Size&quot;, &quot;ArchiveURI&quot;, &quot;Type&quot;.</p>  <h2>SEE ALSO</h2>
<p><b>AptPkg::Config</b>(3pm), <b>AptPkg::Cache</b>(3pm), <b>AptPkg</b>(3pm), <b>AptPkg::hash</b>(3pm).</p> <h2>AUTHOR</h2>
<p>Brendan O'Dea &lt;bod@debian.org&gt;</p>
