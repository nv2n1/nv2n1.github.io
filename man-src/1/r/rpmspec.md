---
title: "rpmspec(1)"
name: "rpmspec"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpmspec/"
description: "rpmspec – RPM Spec Tool"
---

<p>rpmspec – RPM Spec Tool</p> <h2>SYNOPSIS</h2>
<p>rpmspec {-q|--query} [options] [query-options] SPEC_FILE ...</p><p>rpmspec {-P|--parse} [options] SPEC_FILE ...</p><p>rpmspec --shell [options] [SPEC_FILE ...]</p><h2>DESCRIPTION</h2>
<p><b>rpmspec</b> is a tool for querying a spec file. More specifically for querying hypothetical packages which would be created from the given spec file. So querying a spec file with <b>rpmspec</b> is similar to querying a package built from that spec file. But it is not identical. With <b>rpmspec</b> you can't query all fields which you can query from a built package. E. g. you can't query BUILDTIME with <b>rpmspec</b> for obvious reasons. You also cannot query other fields automatically generated during a build of a package like auto generated dependencies.</p> <h2>OPERATIONS</h2>
<p><b>-q</b>, <b>--query</b></p>
<p>Query parsed spec header, similarly to querying packages.</p>
<p><b>-P</b>, <b>--parse</b></p>
<p>Output parsed spec file to the standard output. That is, conditionals are handled, macros parsed and so on.</p>
<p><b>--shell</b></p>
<p>Invoke an interactive shell for inspecting macros, optionally after parsing a spec. Mainly useful for troubleshooting.</p> <h2>ARGUMENTS</h2>
<p><i>SPECFILE</i></p>
<p>RPM spec file used for building packages with rpmbuild.</p> <h2>OPTIONS</h2>
<p>See <b>rpm-common</b>(8) for the options common to all operations.</p> <h2>QUERY OPTIONS</h2>
<p><b>--qf</b> <i>QUERYFMT</i>, <b>--queryformat</b> <i>QUERYFMT</i></p>
<p>Specify output format for spec queries. See <b>rpm-queryformat</b>(7) for details.</p>
<p><b>--rpms</b></p>
<p>Operate on the all binary package headers generated from spec.</p>
<p><b>--builtrpms</b></p>
<p>Operate only on the binary package headers of packages which would be built from spec. That means ignoring package headers of packages that won't be built from spec i. e. ignoring package headers of packages without file section.</p>
<p><b>--srpm</b></p>
<p>Operate on the source package header(s) generated from spec.</p> <h2>ENVIRONMENT</h2>
<p>See <b>rpm-common</b>(8).</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a nonzero failure code otherwise.</p> <h2>EXAMPLES</h2>
<p><b>rpmspec -q rpm.spec</b></p>
<p>Get list of binary packages which would be generated from the rpm spec file, eg:</p>
<pre>rpm-4.11.3-3.fc20.x86_64
rpm-libs-4.11.3-3.fc20.x86_64
rpm-build-libs-4.11.3-3.fc20.x86_64
...</pre> <p><b>rpmspec -q --qf &quot;%{name}: %{summary}n&quot; rpm.spec</b></p>
<p>Get summary infos for single binary packages generated from the rpm spec file, eg:</p>
<pre>rpm: The RPM package management system
rpm-libs: Libraries for manipulating RPM packages
rpm-build-libs: Libraries for building and signing RPM packages
...</pre> <p><b>rpmspec -q --srpm rpm.spec</b></p>
<p>Get the source package which would be generated from the rpm spec file, eg:</p>
<pre>rpm-4.11.3-3.fc20.x86_64</pre> <p><b>rpmspec -P rpm.spec</b></p>
<p>Parse the rpm spec file to standard output, eg:</p>
<pre>Summary: The RPM package management system
Name: rpm
Version: 4.14.0
...</pre> <p><b>rpmspec --shell</b></p>
<p>Run interactive macro shell for debugging macros, eg:</p>
<pre>&gt; %define foo bar
&gt; %foo
bar
&gt; %(date)
Tue Apr 13 03:55:37 PM EEST 2021
&gt; %getncpus
8</pre> <p><b>rpmspec --shell popt.spec</b></p>
<p>Run interactive macros shell in spec context, eg:</p>
<pre>%name
popt
%version
1.18</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-popt/">popt</a></b>(3), <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8), <b>rpmbuild</b>(1), <b>rpm-queryformat</b>(7), <b>rpm-macros</b>(7)</p>
<p><b>rpmspec --help</b> - as rpm supports customizing the options via popt aliases it's impossible to guarantee that what's described in the manual matches what's available.</p>
<p><b>http://www.rpm.org/</b></p>
