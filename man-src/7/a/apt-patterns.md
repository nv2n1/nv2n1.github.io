---
title: "apt-patterns(7)"
name: "apt-patterns"
section: "7"
letter: "a"
url: "/docs/linux/man/7-apt-patterns/"
description: "apt-patterns – Syntax and semantics of apt search patterns"
---

<p>apt-patterns – Syntax and semantics of apt search patterns</p> <h2>DESCRIPTION</h2>
<p>Starting with version 2.0, <b>APT</b> provides support for patterns, which can be used to query the apt cache for packages.</p> <h2>LOGIC PATTERNS</h2>
<p>These patterns provide the basic means to combine other patterns into more complex expressions, as well as ?true and ?false patterns.</p>
<p>?and(PATTERN, PATTERN, ...), PATTERN PATTERN ...</p>
<p>Selects objects where all specified patterns match.</p>
<p>?false, ~F</p>
<p>Selects nothing.</p>
<p>?not(PATTERN), !PATTERN</p>
<p>Selects objects where PATTERN does not match.</p>
<p>?or(PATTERN, PATTERN, ...), PATTERN | PATTERN | ...</p>
<p>Selects objects where at least one of the specified patterns match.</p>
<p>?true, ~T</p>
<p>Selects all objects.</p>
<p>(PATTERN)</p>
<p>Selects the same as PATTERN, can be used to work around precedence, for example, (~ramd64|~ri386)~nfoo</p> <h2>NARROWING PATTERNS</h2>
<p>?all-versions(PATTERN)</p>
<p>Selects packages where all versions match PATTERN. When matching versions instead, same as PATTERN.</p>
<p>?any-version(PATTERN)</p>
<p>Selects any version where the pattern matches on the version.</p><p>For example, while ?and(?version(1),?version(2)) matches a package which has one version containing 1 and one version containing 2, ?any-version(?and(?version(1),?version(2))) restricts the ?and to act on the same version.</p> <p>?narrow(PATTERN...)</p>
<p>Selects any version matching all PATTERNs, short for ?any-version(?and(PATTERN...)).</p> <h2>PACKAGE PATTERNS</h2>
<p>These patterns select specific packages.</p>
<p>?architecture(WILDCARD), ~rWILDCARD</p>
<p>Selects packages matching the specified architecture, which may contain wildcards using any.</p>
<p>?automatic, ~M</p>
<p>Selects packages that were installed automatically.</p>
<p>?broken, ~b</p>
<p>Selects packages that have broken dependencies.</p>
<p>?config-files, ~c</p>
<p>Selects packages that are not fully installed, but have solely residual configuration files left.</p>
<p>?essential, ~E</p>
<p>Selects packages that have Essential: yes set in their control file.</p>
<p>?exact-name(NAME)</p>
<p>Selects packages with the exact specified name.</p>
<p>?garbage, ~g</p>
<p>Selects packages that can be removed automatically.</p>
<p>?installed, ~i</p>
<p>Selects packages that are currently installed. Since version 2.5.4, narrowing this pattern (see narrowing patterns above) makes it only match installed versions (see version patterns below).</p>
<p>?name(REGEX), ~nREGEX</p>
<p>Selects packages where the name matches the given regular expression.</p>
<p>?obsolete, ~o</p>
<p>Selects packages that no longer exist in repositories.</p>
<p>?phasing</p>
<p>Selects packages that will be kept back in upgrades due to phasing.</p>
<p>?upgradable, ~U</p>
<p>Selects packages that can be upgraded (have a newer candidate).</p>
<p>?virtual, ~v</p>
<p>Selects all virtual packages; that is packages without a version. These exist when they are referenced somewhere in the archive, for example because something depends on that name.</p> <h2>VERSION PATTERNS</h2>
<p>These patterns select specific versions of a package.</p>
<p>?archive(REGEX), ~AREGEX</p>
<p>Selects versions that come from the archive that matches the specified regular expression. Archive, here, means the values after a= in <b>apt-cache policy</b>.</p>
<p>?codename(REGEX)</p>
<p>Selects versions that come from the codename that matches the specified regular expression. Codename, here, means the values after n= in <b>apt-cache policy</b>.</p>
<p>?installed, ~i</p>
<p>Selects package versions that are currently installed. Versions prior to 2.5.4 only matched at the package level, hence ?any-version(?installed?version(2.0))matched even if 2.0 was not installed, but another version was.</p>
<p>?origin(REGEX), ~OREGEX</p>
<p>Selects versions that come from the origin that matches the specified regular expression. Origin, here, means the values after o= in <b>apt-cache policy</b>.</p>
<p>?section(REGEX), ~sREGEX</p>
<p>Selects versions where the section matches the specified regular expression.</p>
<p>?source-package(REGEX), ~eREGEX</p>
<p>Selects versions where the source package name matches the specified regular expression.</p>
<p>?source-version(REGEX)</p>
<p>Selects versions where the source package version matches the specified regular expression.</p>
<p>?version(REGEX), ~VREGEX</p>
<p>Selects versions where the version string matches the specified regular expression.</p>
<p>?priority(NAME), ~pNAME</p>
<p>Selects versions where the Priority string equals the given name.</p>
<p>?security</p>
<p>Selects packages that are a security update or succeed a security update.</p> <h2>PACKAGE RELATIONSHIP PATTERNS</h2>
<p>These patterns match specific package versions that depend/conflict with some other packages.</p>
<p>?depends(PATTERN), ~DPATTERN, ?predepends(PATTERN), ~DPreDepends:PATTERN, ?suggests(PATTERN), ~DSuggests:PATTERN, ?recommends(PATTERN), ~DRecommends:PATTERN, ?conflicts(PATTERN), ~DConflicts:PATTERN, ?replaces(PATTERN), ~DReplaces:PATTERN, ?obsoletes(PATTERN), ~DObsoletes:PATTERN, ?breaks(PATTERN), ~DBreaks:PATTERN, ?enhances(PATTERN), ~DEnhances:PATTERN</p>
<p>Selects versions depending/pre-depending/suggesting/recommending/conflicting/etc on/with/ packages matching PATTERN.</p>
<p>?reverse-<i>depType</i>(PATTERN), ~R<i>DepType</i>:PATTERN</p>
<p>Opposite of ?depends and friends - selects all packages that have reverse-dependencies (versions) matching PATTERN.</p><p><i>depType</i> is one of the dependency types such as depends, so that we don't have to repeat the entire list from the first paragraph here.</p> <h2>EXAMPLES</h2>
<p>apt remove ?garbage</p>
<p>Remove all packages that are automatically installed and no longer needed - same as apt autoremove</p>
<p>apt purge ?config-files</p>
<p>Purge all packages that only have configuration files left</p>
<p>apt list '~i !~M (~slibs|~sperl|~spython)'</p>
<p>List all manually-installed packages in sections matching libs, perl, or python.</p> <h2>MIGRATING FROM APTITUDE</h2>
<p>Patterns in apt are heavily inspired by patterns in aptitude, but with some tweaks:</p>

<p>•Syntax is uniform: If there is an opening parenthesis after a term, it is always assumed to be the beginning of an argument list.</p><p>In aptitude, a syntactic form &quot;?foo(bar)&quot; could mean &quot;?and(?foo,bar)&quot; if foo does not take an argument. In APT, this will cause an error.</p> 
<p>•Not all patterns are supported.</p>

<p>•Some additional patterns are available, for example, for finding gstreamer codecs.</p>

<p>•Escaping terms with ~ is not supported.</p>

<p>•A trailing comma is allowed in argument lists</p>

<p>•?narrow accepts infinite arguments</p>

<p>•foo cannot be used as a shortform for ?name(foo), as this can cause typos to go unnoticed: Consider ?and(...,~poptional): this requires the package to have required priority, but if you do not type the ~, it would require the package name to contain poptional.</p>

<p>•Dependency types for ~D and related operators need to be specified in the canonical case.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8), <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8)</p> <h2>BUGS</h2>
<p><b>APT bug page</b>[1]. If you wish to report a bug in APT, please see /usr/share/doc/debian/bug-reporting.txt or the <b>reportbug</b>(1) command.</p> <h2>AUTHOR</h2>
<p>APT was written by the APT team &lt;apt@packages.debian.org&gt;.</p> <h2>AUTHORS</h2>
<p><b>Jason Gunthorpe</b></p>

<p><b>APT team</b></p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>APT bug page</dd>
</dl>
<p>https://bugs.debian.org/src:apt</p>
