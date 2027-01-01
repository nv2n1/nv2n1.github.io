---
title: "debrepro(1)"
name: "debrepro"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debrepro/"
description: "debrepro – reproducibility tester for Debian packages"
---

<p>debrepro – reproducibility tester for Debian packages</p> <h2>SYNOPSIS</h2>
<pre><code>debrepro [OPTIONS] [SOURCEDIR]</code></pre><h2>DESCRIPTION</h2>
<p><b>debrepro</b> will build a given source directory twice, with a set of variations between the first and the second build, and compare the produced binary packages. If <b>diffoscope</b> is installed, it is used to compare non-matching binaries. If <b>disorderfs</b> is installed, it is used during the build to inject non-determinism in filesystem listing operations.</p>
<p><i>SOURCEDIR</i> must be a directory containing an unpacked Debian source package. If <i>SOURCEDIR</i> is omitted, the current directory is assumed.</p> <h2>OUTPUT DIRECTORY</h2>
<p>At the very end of a build, <b>debrepro</b> will inform the location of the output directory where the build artifacts can be found. In that directory, you will find:</p>
<dl> 
<dt><i>$OUTPUTDIR</i><i>/first</i></dt> 
<dd>Contains the results of the first build, including a copy of the source tree, and the resulting binary packages.</dd> 
<dt><i>$OUTPUTDIR</i><i>/first/build.sh</i></dt> 
<dd>Contains the exact build script that was used in the first build.</dd> 
<dt><i>$OUTPUTDIR</i><i>/second</i></dt> 
<dd>Contains the results of the second build, including a copy of the source tree, and the resulting binary packages.</dd> 
<dt><i>$OUTPUTDIR</i><i>/second/build.sh</i></dt> 
<dd>Contains the exact build script that was used in the second build.</dd>
</dl>
<p>Taking a <b><a href="/docs/linux/man/1-diff/">diff</a>(1)</b> between <i>$OUTPUTDIR</i><i>/first/build.sh</i> and <i></i><i>$OUTPUTDIR</i><i>/second/build.sh</i> is an excellent way of figuring out exactly what changed between the two builds.</p> <h2>SUPPORTED VARIATIONS</h2>
<dl> 
<dt><b>user</b></dt> 
<dd>The <i>$USER</i><i></i> environment variable will contain different values between the first and second builds.</dd> 
<dt><b>path</b></dt> 
<dd>During the second build, a fake, non-existing directory will be appended to the <i>$PATH</i><i></i> environment variable.</dd> 
<dt><b>umask</b></dt> 
<dd>The builds will use different umask settings.</dd> 
<dt><b>locale</b></dt> 
<dd>Both <i>$LC_ALL</i><i></i> and <i></i><i>$LANG</i><i></i> will be different across the two builds.</dd> 
<dt><b>timezone</b></dt> 
<dd><i>$TZ</i><i></i> will be different across builds.</dd> 
<dt><b>filesystem-ordering</b></dt> 
<dd>If <b>disorderfs</b> is installed, both builds will be done under a disorderfs overlay directory. This will cause filesystem listing operations to be return items in a non-deterministic order.</dd> 
<dt><b>time</b></dt> 
<dd>The second build will be executed 213 days, 7 hours and 13 minutes in the future with regards to the current time (using <b><a href="/docs/linux/man/1-faketime/">faketime</a>(1)</b>).</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-s VARIATION, --skip VARIATION</dt> 
<dd>Don't perform the named VARIATION. Variation names are the ones used in their description in section <b>SUPPORTED VARIATIONS</b>.</dd> 
<dt>-b COMMAND, --before-second-build COMMAND</dt> 
<dd>Run COMMAND before performing the second build. This can be used for example to apply a patch to a source tree for the second build, and check whether (or how) the resulting binaries are affected. <p>Examples:</p>  <pre>  $ debrepro --before-second-build &quot;git checkout branch-with-changes&quot;
  $ debrepro --before-second-build &quot;patch -p1 &lt; /path/to/patch&quot;
    </pre> </dd> 
<dt>-B COMMAND, --build-command COMMAND</dt> 
<dd>Use custom build command. Default: <i>dpkg-buildpackage -b -us -uc</i>. <p>If a custom build command is specified, the restriction of only running against a Debian source tree is relaxed and you can run debrepro against any source directory.</p> </dd> 
<dt>-a PATTERN, --artifact-pattern PATTERN</dt> 
<dd>Define a file glob pattern to determine which artifacts need to be compared across the builds. Default: <i>../*.deb</i>.</dd> 
<dt>-n, --no-copy</dt> 
<dd>Do not copy the source directory to the temporary work directory before each build. Use this to run debrepro against the source directory directly.</dd> 
<dt>-t TIME, --timeout TIME</dt> 
<dd>Apply a timeout to all builds. <i>TIME</i> must be a time specification compatible with GNU <b><a href="/docs/linux/man/1-timeout/">timeout</a></b>(1).</dd> 
<dt>-h, --help</dt> 
<dd>Display this help message and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>Package is reproducible. <p>Reproducible here means that the two builds produced the exactly the same binaries, under the set of variations that <b>debrepro</b> tests. Other sources of non-determinism in builds that are not yet tested might still affect builds in the wild.</p> </dd> 
<dt>1</dt> 
<dd>Package is not reproducible.</dd> 
<dt>2</dt> 
<dd>The given input is not a valid Debian source package.</dd> 
<dt>3</dt> 
<dd>Required programs are missing.</dd>
</dl> <h2>SEE ALSO</h2>
<p>diffoscope (1), disorderfs (1), <b><a href="/docs/linux/man/1-timeout/">timeout</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Antonio Terceiro &lt;terceiro@debian.org&gt;.</p>
