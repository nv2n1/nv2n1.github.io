---
title: "AptPkg::Cache(3)"
name: "aptpkg-cache"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aptpkg-cache/"
description: "AptPkg::Cache – APT package cache interface"
---

<p>AptPkg::Cache – APT package cache interface</p> <h2>SYNOPSIS</h2>
<pre><code>use AptPkg::Cache;</code></pre><h2>DESCRIPTION</h2>
<p>The AptPkg::Cache module provides an interface to <b>APT</b>'s package cache.</p> <h3>AptPkg::Cache</h3>
<p>The AptPkg::Cache package implements the <b>APT</b> pkgCacheFile class as a hash reference (inherits from AptPkg::hash). The hash keys are the names of packages in the cache, and the values are AptPkg::Cache::Package objects (which in turn appear as hash references, see below).</p>
<p><i>Constructor</i></p>
<dl> 
<dt>new([<i>LOCK</i>])</dt> 
<dd>Instantiation of the object uses configuration from the $AptPkg::Config::_config and $AptPkg::System::_system objects (automatically initialised if not done explicitly). <p>The cache initialisation can be quite verbose--controlled by the value of $_config-&gt;{quiet}, which is set to &quot;2&quot; (quiet) if the $_config object is auto-initialised.</p> <p>The cache directory is locked if LOCK is true.</p> <p>It is important to note that the structure of the returned object contains self-referential elements, so some care must be taken if attempting to traverse it recursively.</p> </dd>
</dl>
<p><i>Methods</i></p>
<dl> 
<dt>files</dt> 
<dd>Return a list of AptPkg::Cache::PkgFile objects describing the package files.</dd> 
<dt>packages</dt> 
<dd>Return an AptPkg::PkgRecords object which may be used to retrieve additional information about packages.</dd> 
<dt>get, exists, keys</dt> 
<dd>These methods are used to implement the hashref abstraction: $obj-&gt;get($pack) and $obj-&gt;{$pack} are equivalent.</dd> 
<dt>is_multi_arch</dt> 
<dd>Cache is multi-arch enabled.</dd> 
<dt>native_arch</dt> 
<dd>Native architecture.</dd>
</dl> <h3>AptPkg::Cache::Package</h3>
<p>Implements the <b>APT</b> pkgCache::PkgIterator class as a hash reference.</p>
<p><i>Keys</i></p>
<dl> 
<dt>Name</dt> 
 
<dt>Section</dt> 
 
<dt>Arch</dt> 
<dd>Package name, section and architecture.</dd> 
<dt>FullName</dt> 
<dd>Fully qualified name, including architecture.</dd> 
<dt>ShortName</dt> 
<dd>The shortest unambiguous package name: the same as &quot;Name&quot; for native packages, and &quot;FullName&quot; for non-native.</dd> 
<dt>SelectedState</dt> 
 
<dt>InstState</dt> 
 
<dt>CurrentState</dt> 
<dd>Package state from the status file. <p>SelectedState may be &quot;Unknown&quot;, &quot;Install&quot;, &quot;Hold&quot;, &quot;DeInstall&quot; or &quot;Purge&quot;.</p> <p>InstState may be &quot;Ok&quot;, &quot;ReInstReq&quot;, &quot;HoldInst&quot; or &quot;HoldReInstReq&quot;.</p> <p>CurrentState may be &quot;NotInstalled&quot;, &quot;UnPacked&quot;, &quot;HalfConfigured&quot;, &quot;HalfInstalled&quot;, &quot;ConfigFiles&quot; or &quot;Installed&quot;.</p> <p>In a numeric context, SelectedState, InstState and CurrentState evaluate to an AptPkg::State:: constant.</p> </dd> 
<dt>VersionList</dt> 
<dd>A reference to an array of AptPkg::Cache::Version objects describing available versions of the package.</dd> 
<dt>CurrentVer</dt> 
<dd>An AptPkg::Cache::Version object describing the currently installed version (if any) of the package.</dd> 
<dt>RevDependsList</dt> 
<dd>A reference to an array of AptPkg::Cache::Depends objects describing packages which depend upon the current package.</dd> 
<dt>ProvidesList</dt> 
<dd>For virtual packages, this is a reference to an array of AptPkg::Cache::Provides objects describing packages which provide the current package.</dd> 
<dt>Flags</dt> 
<dd>A comma separated list if flags: &quot;Auto&quot;, &quot;Essential&quot; or &quot;Important&quot;. <p>In a numeric context, evaluates to a combination of AptPkg::Flag:: constants.</p> <p>[Note: the only one of these you need worry about is &quot;Essential&quot;, which is set based on the package's header of the same name. &quot;Auto&quot; seems to be used internally by <b>APT</b>, and &quot;Important&quot; seems to only be set on the apt package.]</p> </dd> 
<dt>Index</dt> 
<dd>Internal <b>APT</b> unique reference for the package record.</dd>
</dl> <h3>AptPkg::Cache::Version</h3>
<p>Implements the <b>APT</b> pkgCache::VerIterator class as a hash reference.</p>
<p><i>Keys</i></p>
<dl> 
<dt>VerStr</dt> 
 
<dt>Section</dt> 
 
<dt>Arch</dt> 
<dd>The package version, section and architecture.</dd> 
<dt>MultiArch</dt> 
<dd>Multi-arch state: &quot;No&quot;, &quot;All&quot;, &quot;Foreign&quot;, &quot;Same&quot;, &quot;Allowed&quot;, &quot;AllForeign&quot; or &quot;AllAllowed&quot;. <p>In a numeric context, evaluates to an AptPkg::Version:: constant.</p> </dd> 
<dt>ParentPkg</dt> 
<dd>An AptPkg::Cache::Package objct describing the package providing this version.</dd> 
<dt>DescriptionList</dt> 
<dd>A list of AptCache::Cache::Description objects describing the files which describe a package version. The list includes both Package files and Translation files, which contain translated Description fields.</dd> 
<dt>TranslatedDescription</dt> 
<dd>An AptCache::Cache::Description object for the current locale, which will generally be a Translation file.</dd> 
<dt>DependsList</dt> 
<dd>A reference to an array of AptPkg::Cache::Depends objects describing packages which the current package depends upon.</dd> 
<dt>ProvidesList</dt> 
<dd>A reference to an array of AptPkg::Cache::Provides objects describing virtual packages provided by this version.</dd> 
<dt>FileList</dt> 
<dd>A reference to an array of AptPkg::Cache::VerFile objects describing the packages files which include the current version.</dd> 
<dt>Size</dt> 
<dd>The <i>.deb</i> file size, in bytes.</dd> 
<dt>InstalledSize</dt> 
<dd>The disk space used when installed, in bytes.</dd> 
<dt>Index</dt> 
<dd>Internal <b>APT</b> unique reference for the version record.</dd> 
<dt>Priority</dt> 
<dd>Package priority: &quot;important&quot;, &quot;required&quot;, &quot;standard&quot;, &quot;optional&quot; or &quot;extra&quot;. <p>In a numeric context, evaluates to an AptPkg::VerPriority:: constant.</p> </dd>
</dl> <h3>AptPkg::Cache::Depends</h3>
<p>Implements the <b>APT</b> pkgCache::DepIterator class as a hash reference.</p>
<p><i>Keys</i></p>
<dl> 
<dt>DepType</dt> 
<dd>Type of dependency: &quot;Depends&quot;, &quot;PreDepends&quot;, &quot;Suggests&quot;, &quot;Recommends&quot;, &quot;Conflicts&quot;, &quot;Replaces&quot; or &quot;Obsoletes&quot;. <p>In a numeric context, evaluates to an AptPkg::Dep:: constant.</p> </dd> 
<dt>ParentPkg</dt> 
 
<dt>ParentVer</dt> 
<dd>AptPkg::Cache::Package and AptPkg::Cache::Version objects describing the package declaring the dependency.</dd> 
<dt>TargetPkg</dt> 
<dd>AptPkg::Cache::Package object describing the depended package.</dd> 
<dt>TargetVer</dt> 
<dd>For versioned dependencies, TargetVer is a string giving the version of the target package required.</dd> 
<dt>CompType</dt> 
 
<dt>CompTypeDeb</dt> 
<dd>CompType gives a normalised comparison operator (&gt;, &gt;=, etc) describing the relationship to TargetVer (&quot;&quot; if none). <p>CompTypeDeb returns Debian-style operators (&gt;&gt; rather than &gt;).</p> <p>In a numeric context, both CompType and CompTypeDeb evaluate to an AptPkg::Dep:: constant.</p> <p>Alternative dependencies (Depends: a | b) are identified by all but the last having the AptPkg::Dep::Or bit set in the numeric representation of CompType (and CompTypeDeb).</p> </dd> 
<dt>Index</dt> 
<dd>Internal <b>APT</b> unique reference for the dependency record.</dd>
</dl> <h3>AptPkg::Cache::Provides</h3>
<p>Implements the <b>APT</b> pkgCache::PrvIterator class as a hash reference.</p>
<p><i>Keys</i></p>
<dl> 
<dt>Name</dt> 
<dd>Name of virtual package.</dd> 
<dt>OwnerPkg</dt> 
 
<dt>OwnerVer</dt> 
<dd>AptPkg::Cache::Package and AptPkg::Cache::Version objects describing the providing package.</dd> 
<dt>ProvideVersion</dt> 
<dd>Version of the virtual package. [Not currently supported by dpkg]</dd> 
<dt>Index</dt> 
<dd>Internal <b>APT</b> unique reference for the provides record.</dd>
</dl> <h3>AptPkg::Cache::VerFile</h3>
<p>Implements the <b>APT</b> pkgCache::VerFileIterator class as a hash reference.</p>
<p><i>Keys</i></p>
<dl> 
<dt>File</dt> 
<dd>An AptPkg::Cache::PkgFile object describing the packages file.</dd> 
<dt>Offset</dt> 
<dd>The byte offset of the entry in the file.</dd> 
<dt>Index</dt> 
<dd>Internal <b>APT</b> unique reference for the version file record.</dd>
</dl> <h3>AptPkg::Cache::PkgFile</h3>
<p>Implements the <b>APT</b> pkgCache::PkgFileIterator class as a hash reference.</p>
<p><i>Keys</i></p>
<dl> 
<dt>FileName</dt> 
<dd>Packages file path.</dd> 
<dt>IndexType</dt> 
<dd>File type: &quot;Debian Package Index&quot;, &quot;Debian dpkg status file&quot;.</dd> 
<dt>Archive</dt> 
 
<dt>Component</dt> 
 
<dt>Version</dt> 
 
<dt>Origin</dt> 
 
<dt>Label</dt> 
 
<dt>Site</dt> 
<dd>Fields from the Release file.</dd> 
<dt>Index</dt> 
<dd>Internal <b>APT</b> unique reference for the package file record.</dd>
</dl> <h3>AptPkg::Cache::DescFile</h3>
<p>Implements the <b>APT</b> pkgCache::DescFileIterator class as a hash reference.</p>
<p><i>Keys</i></p>
<dl> 
<dt>File</dt> 
<dd>An AptPkg::Cache::PkgFile object describing the packages file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>AptPkg::Config</b>(3pm), <b>AptPkg::System</b>(3pm), <b>AptPkg</b>(3pm), <b>AptPkg::hash</b>(3pm), <b>AptPkg::PkgRecords</b>(3pm), <b>AptPkg::Policy</b>(3pm).</p> <h2>AUTHOR</h2>
<p>Brendan O'Dea &lt;bod@debian.org&gt;</p>
