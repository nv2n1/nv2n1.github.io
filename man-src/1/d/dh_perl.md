---

title: "dh_perl(1)"
name: "dh_perl"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_perl/"
description: "dh_perl – calculates Perl dependencies and cleans up after MakeMaker"
---

<p>dh_perl – calculates Perl dependencies and cleans up after MakeMaker</p> <h2>SYNOPSIS</h2>
<pre><code>dh_perl [debhelper options] [-d] [library dirs ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_perl</b> is a debhelper program that is responsible for generating the <b>${perl:Depends}</b> substitutions and adding them to substvars files.</p>
<p>The program will look at Perl scripts and modules in your package, and will use this information to generate a dependency on <b>perl</b> or <b>perlapi</b>. The dependency will be substituted into your package's <i>control</i> file wherever you place the token <b>${perl:Depends}</b>.</p>
<p><b>dh_perl</b> also cleans up empty directories that MakeMaker can generate when installing Perl modules.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>In some specific cases you may want to depend on <b>perl-base</b> rather than the full <b>perl</b> package. If so, you can pass the -d option to make <b>dh_perl</b> generate a dependency on the correct base package. This is only necessary for some packages that are included in the base system. <p>Note that this flag may cause no dependency on <b>perl-base</b> to be generated at all. <b>perl-base</b> is Essential, so its dependency can be left out, unless a versioned dependency is needed.</p> </dd> 
<dt><b>-V</b></dt> 
<dd>By default, scripts and architecture independent modules don't depend on any specific version of <b>perl</b>. The <b>-V</b> option causes the current version of the <b>perl</b> (or <b>perl-base</b> with <b>-d</b>) package to be specified.</dd> 
<dt><i>library dirs</i></dt> 
<dd>If your package installs Perl modules in non-standard directories, you can make <b>dh_perl</b> check those directories by passing their names on the command line. It will only check the <i>vendorlib</i> and <i>vendorarch</i> directories by default.</dd>
</dl> <h2>CONFORMS TO</h2>
<p>Debian policy, version 3.8.3</p>
<p>Perl policy, version 1.20</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Brendan O'Dea &lt;bod@debian.org&gt;</p>
