---
title: "dh_sameversiondep(1)"
name: "dh_sameversiondep"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_sameversiondep/"
description: "dh_sameversiondep – generate versioned dependency based on the versioned dependencies of the reference package."
---

<p>dh_sameversiondep – generate versioned dependency based on the versioned dependencies of the reference package.</p> <h2>SYNOPSIS</h2>
<pre><code>dh_sameversiondep [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_sameversiondep</b> is a helper tool which is able to generate a dependency that is versioned the same way as a dependency (coming from the same source) of another reference package. <b>dh_sameversiondep</b> scans debian/control for the specially formatted substvar (see &quot;sameVersionDep substvar SPECIFICATION&quot; section below), determines its value and writes it to <i>debian/package.substvars</i> file.</p>
<p>The most common use case for <b>dh_sameversiondep</b> tool is to keep your <i>liba-dev</i> package dependency on the external <i>libb-dev</i> package as tight as your <i>liba</i> package depends on the respective external <i>libb</i> package (see &quot;EXAMPLE&quot; section for more information about this use case).</p>
<p><b>dh_sameversiondep</b> works as follows:</p>
<ul> <li>Searches for the <b>sameVersionDep</b> substvar in the Depends, Recommends, Suggests, Enhances and Pre-Depends fields of the requested packages. When one is found, it is parsed and the <i>dependency package</i> name, <i>reference package</i> name and <i>dependency type</i> (either Depends or Recommends etc.) are determined.</li> <li>All dependencies of the requested <i>type</i> are collected for the <i>dependency</i> <i>package</i> based on the <i>dpkg-query --status</i> output. If a multi-arch aware dpkg is detected, this query is architecture-qualified as needed.</li> <li>All dependencies of the requested <i>type</i> are collected for the <i>reference</i> <i>package</i> either from <i>debian/control</i> (substvars are expanded) or from <i>dpkg-query --status</i> output if the package was not found in <i>debian/control</i>.</li> <li>Both collections are intersected leaving only common packages in both collections.</li> <li>Common package list is filtered by leaving only those which come from the same source as <i>dependency package</i>.</li> <li>Whatever packages are left (most likely only one), their names are replaced with <i>dependency package</i> name preserving all versioning information. This result is written to <i>debian/package.substvars</i> file as a value of the <b>sameVersionDep</b> substvar being processed.</li>
</ul>
<p><b>dh_sameversiondep</b> is very strict about errors. If either <i>dependency</i> <i>package</i> or the <i>reference package</i> cannot be found or the resulting dependency set is empty, it will fail with an error.</p>
<p><b>dh_sameversiondep</b> MUST be run before dh_gencontrol. However, it is recommended to run <b>dh_sameversiondep</b> after dh_shlibdeps.</p> <h2>sameVersionDep substvar SPECIFICATION</h2>
<p><b>sameVersionDep</b> substvar can appear in either Depends, Recommends, Suggests, Enhances or Pre-Depends field of any binary package. The field, which the substvar appears in, becomes the default <i>dependency type</i> for that substvar. <b>sameVersionDep</b> should be formatted as follows (everything is case sensitive):</p>
<p>${<b>sameVersionDep</b>:<i>dependency</i>[[:<i>reference</i>]-<i>dependency type</i>]}</p>
<dl> 
<dt><i>dependency</i> (mandatory)</dt> 
<dd>The name of the package which you want to add as a dependency.</dd> 
<dt><i>reference</i> (optional)</dt> 
<dd>The name of the package which dependencies are to be intersected with the dependencies of the <i>dependency</i> package. Defaults to the first package in debian/control if omitted.</dd> 
<dt><i>dependency type</i> (optional)</dt> 
<dd>Can be either Depends, Recommends, Suggests, Enhances or Pre-Depends. Defaults to the name of the field which the substvar was found in. Specifies which type of dependencies to consider when analyzing <i>dependency</i> package and <i>reference</i> package.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Assume we have the following in <i>debian/control</i>:</p>

<pre>    Package: liba
    Depends: libc (&gt;= 0.1), depa, depb, depc
    Package: libb
    Depends: libd (&gt;= 0.2), depd, depe, depf
    Package: libab-dev
    Depends: ${sameVersionDep:libc-dev}, ${sameVersionDep:libd-dev:libb}
</pre>
<p>Assuming that libc and libc-dev (both from the same source), as well as libd and libd-dev (both from the same source) are installed, the value of &quot;sameVersionDep:libc-dev&quot; will be <i>libc-dev (&gt;= 0.1)</i> and the value of &quot;sameVersionDep:libd-dev:libb&quot; will be <i>libd-dev (&gt;= 0.2)</i>.</p>
<p>&quot;sameVersionDep:libc-dev&quot; could also be written as &quot;sameVersionDep:libc-dev:liba-Depends&quot; and &quot;sameVersionDep:libd-dev:libb&quot; as &quot;sameVersionDep:libd-dev:libb-Depends&quot; but it is not necessary because defaults are sufficient.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Modestas Vainius &lt;modax@debian.org&gt;</p>
