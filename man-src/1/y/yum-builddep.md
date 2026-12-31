---

title: "yum-builddep(1)"
name: "yum-builddep"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yum-builddep/"
description: "yum-builddep – redirecting to DNF builddep Plugin"
---

<p>yum-builddep – redirecting to DNF builddep Plugin</p>
<p>Install whatever is needed to build the given .src.rpm, .nosrc.rpm or .spec file.</p>
<p><b>Warning:</b></p> <p>Build dependencies in a package (i.e. src.rpm) might be different than you would expect because they were evaluated according macros set on the package build host.</p><h2>SYNOPSIS</h2>
<pre><code>dnf builddep &lt;package&gt;...</code></pre><h2>ARGUMENTS</h2> <dl> 
<dt><b><b>&lt;package&gt;</b></b></dt> 
<dd>Either path to .src.rpm, .nosrc.rpm or .spec file or package available in a repository.</dd>
</dl><h2>OPTIONS</h2>
<p>All general DNF options are accepted, see <i>Options</i> in <b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b> for details.</p> <dl> 
<dt><b><b>--help-cmd</b></b></dt> 
<dd>Show this help.</dd> 
<dt><b><b>-D &lt;macro expr&gt;, --define &lt;macro expr&gt;</b></b></dt> 
<dd>Define the RPM macro named <i>macro</i> to the value <i>expr</i> when parsing spec files. Does not apply for source rpm files.</dd> 
<dt><b><b>--spec</b></b></dt> 
<dd>Treat arguments as .spec files.</dd> 
<dt><b><b>--srpm</b></b></dt> 
<dd>Treat arguments as source rpm files.</dd> 
<dt><b><b>--skip-unavailable</b></b></dt> 
<dd>Skip build dependencies not available in repositories. All available build dependencies will be installed.</dd>
</dl><p>Note that <i>builddep</i> command does not honor the <i>–skip-broken</i> option, so there is no way to skip uninstallable packages (e.g. with broken dependencies).</p> <h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf builddep foobar.spec</b></b></dt> 
<dd>Install the needed build requirements, defined in the foobar.spec file.</dd> 
<dt><b><b>dnf builddep --spec foobar.spec.in</b></b></dt> 
<dd>Install the needed build requirements, defined in the spec file when filename ends with something different than <b>.spec</b>.</dd> 
<dt><b><b>dnf builddep foobar-1.0-1.src.rpm</b></b></dt> 
<dd>Install the needed build requirements, defined in the foobar-1.0-1.src.rpm file.</dd> 
<dt><b><b>dnf builddep foobar-1.0-1</b></b></dt> 
<dd>Look up foobar-1.0-1 in enabled repositories and install build requirements for its source rpm.</dd> 
<dt><b><b>dnf builddep -D 'scl python27' python-foobar.spec</b></b></dt> 
<dd>Install the needed build requirements for the python27 SCL version of python-foobar.</dd>
</dl><h2>Author</h2>
<p>See AUTHORS in your Core DNF Plugins distribution</p> <h2>Copyright</h2>
<p>2014, Red Hat, Licensed under GPLv2+</p>
