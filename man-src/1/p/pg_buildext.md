---
title: "pg_buildext(1)"
name: "pg_buildext"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_buildext/"
description: "pg_buildext – Build and install a PostgreSQL extension"
---

<p>pg_buildext – Build and install a PostgreSQL extension</p> <h2>SYNOPSIS</h2>
<pre><code>pg_buildext [options] action [src-dir] [arguments]</code></pre><h2>DESCRIPTION</h2>
<p><b>pg_buildext</b> is a script that will build a PostgreSQL extension in a VPATH way, for potentially several PostgreSQL server versions in parallel. It builds for the intersection of versions known in debian/pgversions (versions supported by the package) and in /usr/share/postgresql-common/supported-versions (versions supported in this release).</p>
<p>Many PostgreSQL extension packages require no special handling at build time and can use <b>dh $@ --with pgxs</b> or <b>dh $@ --with pgxs_loop</b> to automatically execute the steps outlined below.</p> <h2>USAGE</h2>
<p>Packages using <b>pg_buildext</b> should be prepared to build binaries for PostgreSQL versions that are not present in Debian unstable, e.g. for older releases when building backports for Debian (old)stable (possibly including backports of newer PostgreSQL releases), or for all PostgreSQL releases when the package is built for <b>apt.postgresql.org</b>.</p>
<p>As the set of binary packages depends on the target PostgreSQL versions, debian/control is generated from a template in debian/control.in when <b>pg_buildext updatecontrol</b> is run. Package sections that contain <b>PGVERSION</b> in the package name are replaced by a list of sections, filling in the supported PostgreSQL versions. Package sections that contain <b>PGVERSION</b> outside the package name have the newest supported PostgreSQL version filled in (useful for meta packages); words containing <b>PGVERSIONS</b> be replaced by a list of words with the supported versions filled in, this is most useful in <b>Build-Depends</b>. Include /usr/share/postgresql-common/pgxs_debian_control.mk in debian/rules to run a check at build time if updating debian/control is required.</p>
<p>As <b>pg_buildext</b> invokes <b>make</b> for the <b>build</b>, <b>install</b>, and <b>clean</b> actions, invocations from debian/rules (which is a makefile) should be prefixed with <b>+</b> so the sub-makes can talk with the make jobserver. Additional makefile variables can be passed to <b>make</b> via the <b>-m</b> option.</p>
<p>Many extensions support <b>make installcheck</b> testing using <b>pg_regress</b>. As this needs the package to be installed, it cannot be run at build time. Instead, the tests should be run using <b>autopkgtest</b> from debian/tests/*.</p>
<p>If debian/tests/control.in exists, occurrences of package names containing <b>PGVERSION</b> are replaced by lists of package names with the target PostgreSQL versions filled in. (If no replacing is needed in debian/tests/control, it is fine to provide the tests control file directly.)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-cio</b> <i>arg</i></dt> 
 
<dt><b>-s</b></dt> 
<dd>Passed to <b>pg_virtualenv</b> when running <b>installcheck</b>. <p>These arguments can also be set via the <b>PG_VIRTUALENV_ARGS</b> environment variable.</p> </dd> 
<dt><b>-m</b> <i>arg</i></dt> 
<dd>Passed to <b>make</b>.</dd>
</dl> <h2>ACTIONS</h2>
<p>Most actions expect a directory name where to build the sources. It will get created for you if it does not exist. If the <i>build-dir</i> contains a %v sign, it will get replaced by the specific version of PostgreSQL being built against. (Usually this parameter is build-%v.)</p>
<dl> 
<dt><b>supported-versions</b></dt> 
<dd>Print effective list of supported versions, i.e. the intersection of the sets of versions supported by the system (from /usr/share/postgresql-common/supported-versions) and the package (from debian/pgversions). <p>Use this when building packages.</p> </dd> 
<dt><b>installed-versions</b></dt> 
<dd>In the list of installed packages, look for packages matching the <b>PGVERSION</b> package name templates from debian/control.in, and print the PostgreSQL major version number part. <p>Use this when testing packages.</p> </dd> 
<dt><b>checkcontrol</b></dt> 
<dd>Check if debian/control needs updating from debian/control.in. This is invoked from /usr/share/postgresql-common/pgxs_debian_control.mk. When building for a <b>backports</b> or <b>pgdg</b> suite as determined by debian/changelog, this action also updates the control file. Otherwise, <b>updatecontrol</b> needs to be run manually.</dd> 
<dt><b>updatecontrol</b></dt> 
<dd>Update debian/control from debian/control.in, and debian/tests/control from debian/tests/control.in if the latter exists.</dd> 
<dt><b>configure</b> [<i>src-dir</i>] <i>build-dir</i> [<i>extra-configure-options</i>]</dt> 
<dd>For every supported version, call <b>../configure</b> from the <i>build-dir</i> directory. (Most PostgreSQL extensions do not have a configure script.)</dd> 
<dt><b>build</b> [<i>src-dir</i>] <i>build-dir</i> [<i>extra-cflags</i>]</dt> 
<dd>Build the extension in the <i>build-dir</i> directory.</dd> 
<dt><b>install</b> [<i>src-dir</i>] <i>build-dir</i> <i>package-pattern</i></dt> 
<dd>Invoke <b>make install</b> from the <i>build-dir</i> directory. The third parameter specifies the package name to use. Most packages use <b>postgresql-%v-pkgname</b>. Make will be called with DESTDIR=&quot;$(CURDIR)/debian/<i>package</i>&quot;. <p>The <b>dpkg</b> substitution variable <b>postgresql:Depends</b> is set to depend on the required PostgreSQL server package. For compatibility with previous packaging standards, the dependency is also added to <b>misc:Depends</b> if postgresql:Depends is not used.</p> </dd> 
<dt><b>clean</b> [<i>src-dir</i>] [<i>build-dir</i>] [<i>package-pattern</i>]</dt> 
<dd>Clean the build directories.</dd> 
<dt><b>loop</b> [<i>src-dir</i>] <i>package-pattern</i></dt> 
<dd>As a variant to calling <b>build</b> and <b>install</b> separately for VPATH builds, loop over the supported PostgreSQL versions in the top source directory. This should be used if the package does not support VPATH builds. As it also invokes <b>make install</b>, it should be placed were installation happens in debian/rules, rather than where build would normally be called.</dd> 
<dt><b>installcheck</b> [<i>src-dir</i>] [<i>build-dir</i>] [<i>package-pattern</i>]</dt> 
<dd>Use <b>pg_virtualenv make installcheck</b> to run the extension regression tests. This is meant to be run from debian/tests/control using <b>autopkgtest</b>. If <i>build-dir</i> is omitted, the top source directory is used. <p>If <i>package-pattern</i> is given, options are passed to <b>pg_virtualenv</b> to set up the temporary PostgreSQL instance to find extension files in debian/package-directory/.</p> <p>Other than the other actions which run on the &quot;supported&quot; versions, if debian/control.in exists, this one runs on the &quot;installed&quot; versions as reported by <b>installed-versions</b> (unless <i>package-pattern</i> is provided, which means we are called during a build).</p> </dd> 
<dt><b>psql</b> [<i>src-dir</i>] [<i>build-dir</i>] [<i>package-pattern</i>]</dt> 
 
<dt><b>virtualenv</b> [<i>src-dir</i>] [<i>build-dir</i>] [<i>package-pattern</i>]</dt> 
<dd>Like <b>installcheck</b>, but invokes <b>psql</b>, or a shell, both wrapped in <b>pg_virtualenv</b>. Input is read from stdin.</dd> 
<dt><b>run</b> [<i>src-dir</i>] <i>command</i></dt> 
 
<dt><b>run_installed</b> [<i>src-dir</i>] <i>command</i></dt> 
<dd>Runs <i>command</i>, with <b>%v</b><b></b> placeholder replaced on all supported versions, or all installed versions, respectively.</dd>
</dl>
<p>Sometimes it is desirable to run extra code per version before invoking the action, in that case the loop over supported versions needs to be in the calling script. To facilitate this mode, actions can also be called as <i>action</i><b>-</b><i>version</i>. See the installcheck example below.</p> <h2>SUPPORTED VERSIONS</h2>
<p><b>pg_buildext</b> reads debian/pgversions to decide which PostgreSQL to build modules/extensions for. This file contains one PostgreSQL version number per line, in the following formats:</p>
<dl> 
<dt><b>all</b></dt> 
<dd>Support all versions. This is recommended unless there are known incompatibilities.</dd> 
<dt><i>NN</i></dt> 
<dd>Support this version.</dd> 
<dt><i>NN</i><b>+</b></dt> 
<dd>Support this and all greater versions.</dd> 
<dt><b>#</b><i>...</i></dt> 
<dd>Comment.</dd>
</dl>
<p>For a version to be used, it must also be listed in the output of /usr/share/postgresql-common/supported-versions. See this file for how to configure the list of supported versions on your system.</p> <h2>EXAMPLE</h2>
<dl> 
<dt><b>debian/control.in:</b></dt> 
<dd> <pre>  Source: postgresql-foobar
  Rules-Requires-Root: no
  Build-Depends:
   architecture-is-64-bit &lt;!pkg.postgresql.32-bit&gt;,
   debhelper-compat (= 13),
   postgresql-all &lt;!nocheck&gt;,
   postgresql-server-dev-all (&gt;= 217~),
  Package: postgresql-PGVERSION-foobar
  Architecture: any
  Depends:
   ${misc:Depends},
   ${postgresql:Depends},
   ${shlibs:Depends},
    </pre> </dd> 
<dt><b>debian/pgversions:</b></dt> 
<dd> <pre>  all
  # alternatives:
  #9.6
  #11+
    </pre> </dd> 
<dt><b>debian/rules</b> using <b>dh $@ --with pgxs</b>:</dt> 
<dd> <pre>  #!/usr/bin/make -f
  override_dh_installdocs:
          dh_installdocs --all README.*
  %:
          dh $@ --with pgxs
    </pre> </dd> 
<dt>If the package does no support building from subdirectories, use <b>dh $@ --with pgxs_loop</b>:</dt> 
<dd> <pre>  #!/usr/bin/make -f
  %:
          dh $@ --with pgxs_loop
    </pre> </dd> 
<dt>If the package does not use PGXS's &quot;make installcheck&quot; for testing:</dt> 
<dd> <pre>  override_dh_pgxs_test:
    </pre> </dd> 
<dt><b>debian/rules</b> using <b>pg_buildext</b> directly:</dt> 
<dd> <pre>  #!/usr/bin/make -f
  include /usr/share/postgresql-common/pgxs_debian_control.mk
  # omit this if the package does not use autoconf
  override_dh_auto_configure:
          +pg_buildext configure build-%v &quot;--libdir=/usr/lib/postgresql/%v/lib --datadir=/usr/share/postgresql-%v-foobar&quot;
  override_dh_auto_build:
          +pg_buildext build build-%v
  override_dh_auto_test:
          # nothing to do here, see debian/tests/* instead
  override_dh_auto_install:
          +pg_buildext install build-%v postgresql-%v-foobar
  override_dh_installdocs:
          dh_installdocs --all README.*
  override_dh_pgxs_test:
          +pg_buildext installcheck . build-%v postgresql-%v-foobar
  override_dh_auto_clean:
          +pg_buildext clean build-%v
  %:
          dh $@
    </pre> </dd> 
<dt><b>debian/tests/control:</b></dt> 
<dd> <pre>  Depends: @, postgresql-common-dev
  Tests: installcheck
  Restrictions: allow-stderr
    </pre> </dd> 
<dt><b>debian/tests/control.in:</b> (optional)</dt> 
<dd> <pre>  Depends: @, postgresql-common-dev, postgresql-PGVERSION-bar
  Tests: installcheck
  Restrictions: allow-stderr
    </pre> </dd> 
<dt><b>debian/tests/installcheck:</b></dt> 
<dd> <pre>  #!/bin/sh
  pg_buildext installcheck
  # alternatively: pg_buildext installcheck build-%v
  # Running extra code before invoking the actual action:
  set -e
  for v in $(pg_buildext installed-versions); do
          test -L build-$v/sql || ln -s ../sql build-$v/
          test -L build-$v/expected || ln -s ../expected build-$v/
          pg_buildext installcheck-$v build-$v
  done
    </pre> </dd>
</dl> <h2>SOURCE DIRECTORY</h2>
<p>If the package source code is not in the top level directory (i.e. the directory which has debian/ as subdirectory), use the <i>src-dir</i> argument, where <i>src-dir</i> must be an absolute path. Example:</p>

<pre>  override_dh_auto_build:
          +pg_buildext build $(CURDIR)/postgresql-module build-%v
</pre> <h2>COMPATIBILITY</h2>
<p><b>pg_buildext loop</b> was introduced in postgresql-server-dev-all (&gt;= 141~).</p>
<p>The usage of &quot;all&quot; or &quot;NN+&quot; in debian/pgversions was introduced in postgresql-server-dev-all (&gt;= 148~).</p>
<p><b>pg_buildext installcheck</b> was introduced in postgresql-server-dev-all (&gt;= 153~).</p>
<p><b>PG_VIRTUALENV_UNSHARE=-n</b> was introduced in postgresql-common (&gt;= 170~).</p>
<p>Handling of debian/tests/control.in with <b>PGVERSION</b> replacement was introduced in postgresql-common (&gt;= 171~).</p>
<p>The action <b>installed-versions</b> was introduced in postgresql-common (&gt;= 208~). <b>installcheck</b> was switched to use it in the same version.</p>
<p><b>dh $@ --with pgxs</b> and <b>pgxs_loop</b>, the corresponding <b>--buildsystem</b>, and the <b>psql</b> and <b>virtualenv</b> actions were introduced in postgresql-server-dev-all (&gt;= 217~).</p>
<p>The replacement of <b>PGVERSIONS</b> (plural) in debian/control.in and <b>pg_buildext run</b> and <b>run_installed</b> were introduced in postgresql-common (&gt;= 256~).</p>
<p>Setting <b>pg_virtualenv</b> arguments from <b>PG_VIRTUALENV_ARGS</b> was introduced in postgresql-common (&gt;= 259~).</p> <h2>SEE ALSO</h2>
<p>/usr/share/postgresql-common/supported-versions, <b>autopkgtest</b>(1), <b>pg_virtualenv</b>(1).</p> <h2>AUTHORS</h2>
<p>Dimitri Fontaine &lt;dim@tapoueh.org&gt;, with extensions by Christoph Berg &lt;myon@debian.org&gt;.</p>
