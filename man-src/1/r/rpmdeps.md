---
title: "rpmdeps(1)"
name: "rpmdeps"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpmdeps/"
description: "rpmdeps – Generate RPM Package Dependencies"
---

<p>rpmdeps – Generate RPM Package Dependencies</p> <h2>SYNOPSIS</h2>
<p>rpmdeps &lt;operation&gt; [options]</p><p>rpmdeps &lt;operation&gt; [options] FILE ...</p><h2>DESCRIPTION</h2>
<p><b>rpmdeps</b> generates package dependencies for one or more files, received either as a list of filenames on the standard input, or command line arguments.</p>
<p><b>rpmdeps</b> is not normally invoked directly, but doing so can be useful for troubleshooting dependency generation and developing new dependency generators. The installation directory of <b>rpmdeps</b> can be determined with <b>rpm -E &quot;%{_rpmconfigdir}&quot;</b>.</p>
<p>Note that the actual <b>rpmdeps</b> command is only used for automatic dependency generation in a legacy compatibility mode of <b>rpmbuild</b>(1).</p> <h2>OPERATIONS</h2>
<p><b>--alldeps</b></p>
<p>Print all the dependencies.</p>
<p><b>--conflicts</b></p>
<p>Print the conflicts dependencies.</p>
<p><b>--enhances</b></p>
<p>Print the enhances dependencies.</p>
<p><b>--obsoletes</b></p>
<p>Print the obsoletes dependencies.</p>
<p><b>--orderwithrequires</b></p>
<p>Print the orderwithrequires dependencies.</p>
<p><b>-P, --provides</b></p>
<p>Print the provides dependencies.</p>
<p><b>--recommends</b></p>
<p>Print the recommends dependencies.</p>
<p><b>-R, --requires</b></p>
<p>Print the requires dependencies.</p>
<p><b>--suggests</b></p>
<p>Print the suggests dependencies.</p>
<p><b>--supplements</b></p>
<p>Print the supplements dependencies.</p> <h2>ARGUMENTS</h2>
<p><i>FILE</i></p>
<p>Any regular file.</p> <h2>OPTIONS</h2>
<p>See <b>rpm-common</b>(8) for the options common to all operations.</p> <h2>ENVIRONMENT</h2>
<p><b>RPM_BUILD_ROOT</b></p>
<p>The prefix path to strip out when generating dependencies based on actual paths.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a nonzero failure code otherwise.</p> <h2>EXAMPLES</h2>
<p><b>rpmdeps --requires /bin/ls</b></p>
<p>Output the automatic requires dependencies of the <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1) binary.</p>
<p><b>find popt-1.19-build/BUILDROOT -type f | /usr/lib/rpm/rpmdeps -P</b></p>
<p>Output the automatic provides of all files in the <i>popt-1.19-build/BUILDROOT</i> directory</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8), <b>rpmbuild</b>(1), <b>rpm-common</b>(8)</p>
