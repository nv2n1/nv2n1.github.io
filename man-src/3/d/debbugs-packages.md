---
title: "Debbugs::Packages(3)"
name: "debbugs-packages"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-packages/"
description: "Debbugs::Packages – debbugs binary/source package handling"
---

<p>Debbugs::Packages – debbugs binary/source package handling</p> <h2>DESCRIPTION</h2>
<p>The Debbugs::Packages module provides support functions to map binary packages to their corresponding source packages and vice versa. (This makes sense for software distributions, where developers may work on a single source package which produces several binary packages for use by users; it may not make sense in other contexts.)</p> <h2>METHODS</h2> <h3>getpkgsrc</h3>
<p>Returns a reference to a hash of binary package names to their corresponding source package names.</p> <h3>getpkgcomponent</h3>
<p>Returns a reference to a hash of binary package names to the component of the archive containing those binary packages (e.g. &quot;main&quot;, &quot;contrib&quot;, &quot;non-free&quot;).</p> <h3>getsrcpkgs</h3>
<p>Returns a list of the binary packages produced by a given source package.</p> <h3>binary_to_source</h3>
<pre>     binary_to_source(package =&gt; 'foo',
                      version =&gt; '1.2.3',
                      arch    =&gt; 'i386');
</pre>
<p>Turn a binary package (at optional version in optional architecture) into a single (or set) of source packages (optionally) with associated versions.</p>
<p>By default, in LIST context, returns a LIST of array refs of source package, source version pairs corresponding to the binary package(s), arch(s), and verion(s) passed.</p>
<p>In SCALAR context, only the corresponding source packages are returned, concatenated with ', ' if necessary.</p>
<p>If no source can be found, returns undef in scalar context, or the empty list in list context.</p>
<dl> 
<dt>binary -- binary package name(s) as a SCALAR or ARRAYREF</dt> 
 
<dt>version -- binary package version(s) as a SCALAR or ARRAYREF; optional, defaults to all versions.</dt> 
 
<dt>arch -- binary package architecture(s) as a SCALAR or ARRAYREF; optional, defaults to all architectures.</dt> 
 
<dt>source_only -- return only the source name (forced on if in SCALAR context), defaults to false.</dt> 
 
<dt>scalar_only -- return a scalar only (forced true if in SCALAR context, also causes source_only to be true), defaults to false.</dt> 
 
<dt>cache -- optional HASHREF to be used to cache results of binary_to_source.</dt> 

</dl> <h3>sourcetobinary</h3>
<p>Returns a list of references to triplets of binary package names, versions, and architectures corresponding to a given source package name and version. If the given source package name and version cannot be found in the database but the source package name is in the unversioned package-to-source map file, then a reference to a binary package name and version pair will be returned, without the architecture.</p> <h3>getversions</h3>
<p>Returns versions of the package in a distribution at a specific architecture</p> <h3>get_versions</h3>
<pre>     get_versions(package=&gt;'foopkg',
                  dist =&gt; 'unstable',
                  arch =&gt; 'i386',
                 );
</pre>
<p>Returns a list of the versions of package in the distributions and architectures listed. This routine only returns unique values.</p>
<dl> 
<dt>package -- package to return list of versions</dt> 
 
<dt>dist -- distribution (unstable, stable, testing); can be an arrayref</dt> 
 
<dt>arch -- architecture (i386, source, ...); can be an arrayref</dt> 
 
<dt>time -- returns a version=&gt;time hash at which the newest package matching this version was uploaded</dt> 
 
<dt>source -- returns source/version instead of just versions</dt> 
 
<dt>no_source_arch -- discards the source architecture when arch is not passed. [Used for finding the versions of binary packages only.] Defaults to 0, which does not discard the source architecture. (This may change in the future, so if you care, please code accordingly.)</dt> 
 
<dt>return_archs -- returns a version=&gt;[archs] hash indicating which architectures are at which versions.</dt> 
 
<dt>largest_source_version_only -- if there is more than one source version in a particular distribution, discards all versions but the largest in that distribution. Defaults to 1, as this used to be the way that the Debian archive worked.</dt> 

</dl>
<p>When called in scalar context, this function will return hashrefs or arrayrefs as appropriate, in list context, it will return paired lists or unpaired lists as appropriate.</p> <h3>makesourceversions</h3>
<pre>     @{$cgi_var{found}} = makesourceversions($cgi_var{package},undef,@{$cgi_var{found}});
</pre>
<p>Canonicalize versions into source versions, which have an explicitly named source package. This is used to cope with source packages whose names have changed during their history, and with cases where source version numbers differ from binary version numbers.</p> <h3>make_source_versions</h3>
<pre>     make_source_versions(package =&gt; 'foo',
                          arch    =&gt; 'source',
                          versions =&gt; '0.1.1',
                          guess_source =&gt; 1,
                          warnings =&gt; \$warnings,
                         );
</pre>
<p>An extended version of makesourceversions (which calls this function internally) that allows for multiple packages, architectures, and outputs warnings and debugging information to provided SCALARREFs or HANDLEs.</p>
<p>The guess_source option determines whether the source package is guessed at if there is no obviously correct package. Things that use this function for non-transient output should set this to false, things that use it for transient output can set this to true. Currently it defaults to true, but that is not a sane option.</p>
