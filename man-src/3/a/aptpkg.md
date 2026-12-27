---
title: "AptPkg(3)"
name: "aptpkg"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aptpkg/"
description: "AptPkg – interface to libapt-pkg"
---

<p>AptPkg – interface to libapt-pkg</p> <h2>SYNOPSIS</h2>
<pre><code>use AptPkg;</code></pre><h2>DESCRIPTION</h2>
<p>The AptPkg module provides a low-level XS interface to libapt-pkg.</p>
<p>Note that this interface is intended to be internal, and may change, see the AptPkg::Config, AptPkg::System, AptPkg::Version, AptPkg::Cache, Apt::Policy and AptPkg::Source classes for a higher level interface.</p> <h3>AptPkg</h3>
<p>The AptPkg package provides the following functions:</p>
<dl> 
<dt>_init_config(<i>CONF</i>)</dt> 
<dd>Initialise a Configuration object (pkgInitConfig). See the init method in AptPkg::Config.</dd> 
<dt>_init_system(<i>CONF</i>)</dt> 
<dd>Return a pointer to the system object (pkgInitSystem). See the system method in AptPkg::Config.</dd> 
<dt>_parse_cmdline(<i>CONF</i>, <i>ARG_DEFS</i>, ...)</dt> 
<dd>Constructs a CommandLine instance, invokes the Parse method and returns the remaining arguments. See the parse_cmdline method in AptPkg::Config.</dd>
</dl> <h3>AptPkg::_config</h3>
<p>The AptPkg::_config package wraps a Perl class around the Configuration class. It provides an instance of the global _config object, and exposes the following methods:</p>

<pre>    Find, FindFile, FindDir, FindB, FindAny, Set, Exists,
    ExistsAny, Tree and Dump.
</pre>
<p>The functions ReadConfigFile and ReadConfigDir are also provided within the package and may be used as methods.</p> <h3>AptPkg::_config::item</h3>
<p>The AptPkg::_config::item package wraps a Perl class around the Configuration::Item class. The AptPkg::_config Tree method returns an instance of this class.</p>
<p>Methods:</p>

<pre>    Value, Tag, FullTag, Parent, Child and Next.
</pre> <h3>AptPkg::System</h3>
<p>The AptPkg::System package wraps a Perl class around the pkgSystem class. It provides an instance of the global _system object, and exposes the following methods:</p>

<pre>    Label, VS, Lock and UnLock.
</pre> <h3>AptPkg::Version</h3>
<p>The AptPkg::Version package wraps a Perl class around the pkgVersioningSystem class. It exposes the following methods:</p>

<pre>    Label, CmpVersion, CmpReleaseVer, CheckDep and UpstreamVersion.
</pre> <h3>AptPkg::_cache</h3>
<p>The AptPkg::_cache package wraps a Perl class around the pkgCacheFile class. It exposes the following methods:</p>

<pre>    Open, Close, FindPkg, PkgBegin, FileList, Packages, Policy, MultiArchCache
    and NativeArch.
</pre> <h3>AptPkg::Cache::_package</h3>
<p>The AptPkg::Cache::_package package wraps a Perl class around the pkgCache::PkgIterator class. It exposes the following methods:</p>

<pre>    Next, Name, FullName, Arch, Section, VersionList, CurrentVer,
    RevDependsList, ProvidesList, Index, SelectedState, InstState,
    CurrentState and Flags.
</pre> <h3>AptPkg::Cache::_version</h3>
<p>The AptPkg::Cache::_version package wraps a Perl class around the pkgCache::VerIterator class. It exposes the following methods:</p>

<pre>    VerStr, Section, MultiArch, Arch, ParentPkg, DescriptionList,
    TranslatedDescription, DependsList, ProvidesList, FileList, Index
    and Priority.
</pre> <h3>AptPkg::Cache::_depends</h3>
<p>The AptPkg::Cache::_depends package wraps a Perl class around the pkgCache::DepIterator class. It exposes the following methods:</p>

<pre>    TargetVer, TargetPkg, ParentVer, ParentPkg, Index, CompType and
    DepType.
</pre> <h3>AptPkg::Cache::_provides</h3>
<p>The AptPkg::Cache::_provides package wraps a Perl class around the pkgCache::PrvIterator class. It exposes the following methods:</p>

<pre>    Name, ProvideVersion, OwnerVer, OwnerPkg and Index.
</pre> <h3>AptPkg::Cache::_description</h3>
<p>The AptPkg::Cache::_description package wraps a Perl class around the pkgCache::DescIterator class. It exposes the following methods:</p>

<pre>    LanguageCode, md5 and FileList.
</pre> <h3>AptPkg::Cache::_pkg_file</h3>
<p>The AptPkg::Cache::_pkg_file package wraps a Perl class around the pkgCache::PkgFileIterator class. It exposes the following methods:</p>

<pre>    FileName, Archive, Component, Version, Origin, Label, Site,
    IndexType and Index.
</pre> <h3>AptPkg::Cache::_ver_file</h3>
<p>The AptPkg::Cache::_ver_file package wraps a Perl class around the pkgCache::VerFileIterator class. It exposes the following methods:</p>

<pre>    File, Index and Offset.
</pre> <h3>AptPkg::Cache::_desc_file</h3>
<p>The AptPkg::Cache::_desc_file package wraps a Perl class around the pkgCache::DescFileIterator class. It exposes the following methods:</p>

<pre>    File
</pre> <h3>AptPkg::Cache::_pkg_records</h3>
<p>The AptPkg::Cache::_pkg_records package wraps a Perl class around the pkgRecords class. It exposes the following methods:</p>

<pre>    Lookup.
</pre> <h3>AptPkg::_policy</h3>
<p>The AptPkg::_policy package wraps a Perl class around the pkgPolicy class. It exposes the following methods:</p>

<pre>    GetPriority and GetCandidateVer.
</pre> <h3>AptPkg::_source_list</h3>
<p>The AptPkg::_source_list package wraps a Perl class around the pkgSourceList class. Required as an argument to the AptPkg::_src_records constructor.</p> <h3>AptPkg::_src_records</h3>
<p>The AptPkg::_src_records package wraps a Perl class around the pkgSrcRecords class. It exposes the following methods:</p>

<pre>    Restart, Find.
</pre> <h3>Constants</h3>
<p>The following <b>APT</b> enumerations are included, used by attributes of AptPkg::Cache.</p>
<p><i>pkgCache::Version::VerMultiArch</i></p>
<p>&quot;AptPkg::Version::No&quot;, &quot;AptPkg::Version::All&quot;, &quot;AptPkg::Version::Foreign&quot;, &quot;AptPkg::Version::Same&quot;, &quot;AptPkg::Version::Allowed&quot;, &quot;AptPkg::Version::AllForeign&quot; and &quot;AptPkg::Version::AllAllowed&quot;.</p>
<p><i>pkgCache::Dep::DepType</i></p>
<p>&quot;AptPkg::Dep::Depends&quot;, &quot;AptPkg::Dep::PreDepends&quot;, &quot;AptPkg::Dep::Suggests&quot;, &quot;AptPkg::Dep::Recommends&quot;, &quot;AptPkg::Dep::Conflicts&quot;, &quot;AptPkg::Dep::Replaces&quot;, &quot;AptPkg::Dep::Obsoletes&quot; &quot;AptPkg::Dep::DpkgBreaks&quot; and &quot;AptPkg::Dep::Enhances&quot;.</p>
<p><i>pkgCache::Dep::DepCompareOp</i></p>
<p>&quot;AptPkg::Dep::Or&quot;, &quot;AptPkg::Dep::NoOp&quot;, &quot;AptPkg::Dep::LessEq&quot;, &quot;AptPkg::Dep::GreaterEq&quot;, &quot;AptPkg::Dep::Less&quot;, &quot;AptPkg::Dep::Greater&quot;, &quot;AptPkg::Dep::Equals&quot; and &quot;AptPkg::Dep::NotEquals&quot;.</p>
<p><i>pkgCache::State::VerPriority</i></p>
<p>&quot;AptPkg::State::Important&quot;, &quot;AptPkg::State::Required&quot;, &quot;AptPkg::State::Standard&quot;, &quot;AptPkg::State::Optional&quot; and &quot;AptPkg::State::Extra&quot;.</p>
<p><i>pkgCache::State::PkgSelectedState</i></p>
<p>&quot;AptPkg::State::Unknown&quot;, &quot;AptPkg::State::Install&quot;, &quot;AptPkg::State::Hold&quot;, &quot;AptPkg::State::DeInstall&quot; and &quot;AptPkg::State::Purge&quot;.</p>
<p><i>pkgCache::State::PkgInstState</i></p>
<p>&quot;AptPkg::State::Ok&quot;, &quot;AptPkg::State::ReInstReq&quot;, &quot;AptPkg::State::HoldInst&quot; and &quot;AptPkg::State::HoldReInstReq&quot;.</p>
<p><i>pkgCache::State::PkgCurrentState</i></p>
<p>&quot;AptPkg::State::NotInstalled&quot;, &quot;AptPkg::State::UnPacked&quot;, &quot;AptPkg::State::HalfConfigured&quot;, &quot;AptPkg::State::HalfInstalled&quot;, &quot;AptPkg::State::ConfigFiles&quot;, &quot;AptPkg::State::Installed&quot;, &quot;AptPkg::State::TriggersAwaited&quot; and &quot;AptPkg::State::TriggersPending&quot;.</p>
<p><i>pkgCache::Flag::PkgFlags</i></p>
<p>&quot;AptPkg::Flag::Auto&quot;, &quot;AptPkg::Flag::Essential&quot; and &quot;AptPkg::Flag::Important&quot;.</p> <h2>SEE ALSO</h2>
<p><b>AptPkg::Config</b>(3pm), <b>AptPkg::System</b>(3pm), <b>AptPkg::Version</b>(3pm), <b>AptPkg::Cache</b>(3pm), <b>AptPkg::Source</b>(3pm).</p> <h2>AUTHOR</h2>
<p>Brendan O'Dea &lt;bod@debian.org&gt;</p>
