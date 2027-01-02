---
title: "Debian::Debhelper::Buildsystem::golang(3)"
name: "debian-debhelper-buildsystem-golang"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-debhelper-buildsystem-golang/"
description: "dh-golang – debhelper build system class for Go packages"
---

<p>dh-golang -- debhelper build system class for Go packages</p> <h2>DESCRIPTION</h2>
<p>The dh-golang package provides a build system for debhelper which can be used by adding <b>dh-sequence-golang</b> to the package build dependencies, and passing the following options to <b>dh</b>:</p>

<pre> %:
        dh $@ --builddirectory=_build --buildsystem=golang
</pre>
<p>Starting with debhelper 13.4 (a versioned build dependency is currently required), the build system can be automatically detected and if there is no other upstream build system with a higher <b>dh</b> priority, then the following might be enough, but it should be verified before removal:</p>

<pre> %:
        dh $@ --builddirectory=_build
</pre>
<p>Starting with debhelper compatibility level 14, the build directory defaults to <i>_build</i>, and the following might be enough, with the same caveat about the buildsystem as with the previous example:</p>

<pre> %:
        dh $@
</pre>
<p><b>Note</b>: Depending on the upstream project and their objectives, removing the explicit <b>--buildsystem=golang</b> option might be error prone if it is likely that new upstream versions could introduce additional build systems with a higher <b>dh</b> priority.</p> <h2>IMPLEMENTATION</h2>
<p>Here is a brief description of how the golang build system implements each debhelper build system stage:</p>
<dl> 
<dt><b>configure</b></dt> 
<dd>Creates a Go workspace (see https://golang.org/doc/code.html#Workspaces) in the build directory. Copies the source code into that workspace and symlinks all available libraries from /usr/share/gocode/src into the workspace because the <b><a href="/docs/linux/man/1-go/">go</a></b>(1) tool requires write access to the workspace. See also &quot;DH_GOLANG_INSTALL_EXTRA&quot; and &quot;DH_GOLANG_INSTALL_ALL&quot;.</dd> 
<dt><b>build</b></dt> 
<dd>Determines build targets (see also &quot;DH_GOLANG_BUILDPKG&quot; and &quot;DH_GOLANG_EXCLUDES&quot;), possibly calls &quot;go generate&quot; (see also &quot;DH_GOLANG_GO_GENERATE&quot;), then calls &quot;go install&quot;.</dd> 
<dt><b>test</b></dt> 
<dd>Calls &quot;go test -v&quot; on all build targets.</dd> 
<dt><b>install</b></dt> 
<dd>Installs binaries and sources from the build directory into the Debian package destdir. See also &quot;--no-source&quot; and &quot;--no-binaries&quot;.</dd> 
<dt><b>clean</b></dt> 
<dd>Removes the build directory.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>dh_auto_install</b></dt> 

</dl> <dl> 
<dt><b>--no-source</b></dt> 
<dd>By default, all files within the src/ subdirectory of the build directory will be copied to /usr/share/gocode/src/ of the Debian package destdir. Specifying the &quot;--no-source&quot; option disables this behavior, which is useful if you are packaging a program (as opposed to a library). <p>Example (in &quot;debian/rules&quot;):</p>  <pre> override_dh_auto_install:
        dh_auto_install -- --no-source
    </pre> </dd> 
<dt><b>--no-binaries</b></dt> 
<dd>By default, all files within the bin/ subdirectory of the build directory will be copied to /usr/bin/ of the Debian package destdir. Specifying the &quot;--no-binaries&quot; option disables this behavior. <p>Example (in &quot;debian/rules&quot;):</p>  <pre> override_dh_auto_install:
        dh_auto_install -- --no-binaries
    </pre> <p>Note: instead of using this option (which was added for symmetry with &quot;--no-source&quot;), consider not building unwanted binaries in the first place to save CPU time on our build daemons; see &quot;DH_GOLANG_EXCLUDES&quot;.</p> </dd>
</dl>  <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;DH_GOPKG&quot;</dt> 
<dd>&quot;DH_GOPKG&quot; (string) contains the Go package name which this Debian package is building. <p>&quot;DH_GOPKG&quot; is automatically set to the value of the first import path of the &quot;XS-Go-Import-Path&quot; &quot;debian/control&quot; field, which can contain several comma-separated import paths.</p> <p>Example (in &quot;debian/control&quot;):</p>  <pre> XS-Go-Import-Path:
  github.com/go-mgo/mgo,
  gopkg.in/mgo.v2,
  labix.org/v2/mgo,
  launchpad.net/mgo,
    </pre> <p>&quot;DH_GOPKG&quot; is set by dh-golang, and as a consequence it is not present in the &quot;debian/rules&quot; environment. If you need to use the Go package name in the &quot;debian/rules&quot; file, you must define it yourself.</p> <p>Example (in &quot;debian/rules&quot;):</p>  <pre> export DH_GOPKG := github.com/go-mgo/mgo
    </pre> <p>Historical note: before the &quot;XS-Go-Import-Path&quot; field was introduced, we used to set &quot;DH_GOPKG&quot; in &quot;debian/rules&quot;. When you encounter such a package, please convert it by moving the value from &quot;debian/rules&quot; to &quot;debian/control&quot;. It is preferable to use the &quot;debian/control&quot; field because it is machine-readable and picked up/used by various Debian infrastructure tools, whereas &quot;debian/rules&quot; is very hard to parse.</p> </dd> 
<dt>DH_GOLANG_INSTALL_EXTRA</dt> 
<dd>&quot;DH_GOLANG_INSTALL_EXTRA&quot; (list of strings, whitespace-separated, default empty) enumerates files and directories which are additionally installed into the build directory. By default, only files with the following extension are installed: .go, .c, .cc, .cpp, .h, .hh, hpp, .proto, .s. Starting with dh-golang 1.31, testdata directory contents are installed by default. Starting with dh-golang 1.39, go.mod and go.sum are installed by default to support Go 1.11 modules. Starting with dh-golang 1.64, go.mod and go.sum from subdirectories are installed by default as well (multiple modules in one repository). <p>Example (in &quot;debian/rules&quot;):</p>  <pre> export DH_GOLANG_INSTALL_EXTRA := example.toml marshal_test.toml
    </pre> </dd> 
<dt>DH_GOLANG_INSTALL_ALL</dt> 
<dd>&quot;DH_GOLANG_INSTALL_ALL&quot; (bool, default false) controls whether all files are installed into the build directory. By default, only files with the following extension are installed: .go, .c, .cc, .cpp, .h, .hh, .hpp, .proto, .s. Starting with dh-golang 1.31, testdata directory contents are installed by default. Starting with dh-golang 1.39, go.mod and go.sum are installed by default to support Go 1.11 modules. Starting with dh-golang 1.64, go.mod and go.sum from subdirectories are installed by default as well (multiple modules in one repository). <p>Example (in &quot;debian/rules&quot;):</p>  <pre> export DH_GOLANG_INSTALL_ALL := 1
    </pre> <p>Note: prefer the &quot;DH_GOLANG_INSTALL_EXTRA&quot; environment variable because it is self-documenting and future-proof: when using &quot;DH_GOLANG_INSTALL_ALL&quot;, readers of your package cannot easily tell which extra files in particular need to be installed, and newer upstream versions might result in unexpected extra files.</p> </dd> 
<dt>DH_GOLANG_BUILDPKG</dt> 
<dd>&quot;DH_GOLANG_BUILDPKG&quot; (list of strings, whitespace-separated, default &quot;${DH_GOPKG}/...&quot;) defines the build targets for compiling this Go package. In other words, this is what will be passed to &quot;go install&quot;. <p>The default value matches all Go packages within the source, which is usually desired, but you might need to exclude example programs, for which you should use the &quot;DH_GOLANG_EXCLUDES&quot; environment variable.</p> <p>Example (in &quot;debian/rules&quot;):</p>  <pre> # Install only programs for end users, the also-included Go packages are not
 # yet mature enough to be shipped for other packages to consume (despite what
 # upstream claims).
 export DH_GOLANG_BUILDPKG := github.com/debian/ratt/cmd/...
    </pre> </dd> 
<dt>DH_GOLANG_EXCLUDES</dt> 
<dd>&quot;DH_GOLANG_EXCLUDES&quot; (list of Perl regular expressions, whitespace-separated, default empty) defines regular expression patterns to exclude from the build targets expanded from &quot;DH_GOLANG_BUILDPKG&quot;. <p>Please note that with DH_COMPAT level inferior or equal to 11, the default is to only exclude pattern from the build target. (see &quot;DH_GOLANG_EXCLUDES_ALL&quot; below)</p> <p>Example (in &quot;debian/rules&quot;):</p>  <pre> # We want to build only the library packages themselves, not the accompanying
 # example binaries.
 export DH_GOLANG_EXCLUDES := examples/
    </pre> </dd> 
<dt>DH_GOLANG_EXCLUDES_ALL</dt> 
<dd>&quot;DH_GOLANG_EXCLUDES_ALL&quot; (boolean, default to true starting from DH_COMPAT level 12) makes &quot;DH_GOLANG_EXCLUDE&quot; excludes files not only during the building process but also for install. This is useful, if, for instance, examples are installed with &quot;dh_installexamples&quot;. If you only want to exclude files from the building process but keep them in the source, set this to false. Example (in &quot;debian/rules&quot;):  <pre> # We want to ship only the library packages themselves in the go source, not
 # the accompanying example binaries.
 export DH_GOLANG_EXCLUDES := examples/
 export DH_GOLANG_EXCLUDES_ALL := 1
    </pre> </dd> 
<dt>DH_GOLANG_GO_GENERATE</dt> 
<dd>&quot;DH_GOLANG_GO_GENERATE&quot; (bool, default false) controls whether &quot;go generate&quot; is called on all build targets (see &quot;DH_GOLANG_BUILDPKG&quot;). <p>It is convention in the Go community to commit all &quot;go generate&quot; artifacts to version control, so re-generating these artifacts is usually not required.</p> <p>Depending on what the Go package in question uses &quot;go generate&quot; for, you may want to enable &quot;DH_GOLANG_GO_GENERATE&quot;:</p> </dd>
</dl> <ul> <li>If the Go package uses &quot;go generate&quot; to generate artifacts purely from inputs within its own source (e.g. creating a perfect hash table), there usually is no need to re-generate that output. It does not necessarily hurt, either, but some &quot;go generate&quot; commands might be poorly tested and break the build.</li> <li>If the Go package uses &quot;go generate&quot; to (e.g.) bundle a JavaScript library into a template file which is then compiled into a Go program, it is advisable to re-generate that output so that the Debian version of the JavaScript library is picked up, as opposed to the pre-generated version.</li>
</ul> <p>Example (in &quot;debian/rules&quot;):</p>

<pre> export DH_GOLANG_GO_GENERATE := 1
</pre>
<p>Note: this option should default to true, but it was introduced after dh-golang was already widely used, and nobody made the transition happen yet (i.e. inspect and possibly fix any resulting breakages).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dh/">dh</a></b>(1), <b>dh_golang</b>(1p), <b>dh-make-golang</b>(1)</p>
