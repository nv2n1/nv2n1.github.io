---

title: "go-clean(1)"
name: "go-clean"
section: "1"
letter: "g"
url: "/docs/linux/man/1-go-clean/"
description: "go-clean – remove object files and cached files"
---

<p>go-clean – remove object files and cached files</p> <h2>SYNOPSIS</h2>
<pre><code>go clean [-i] [-r] [-cache]
    [-testcache] [-modcache] [-fuzzcache] [build
    flags] [packages]</code></pre><h2>DESCRIPTION</h2>
<p>Clean removes object files from package source directories. The go command builds most objects in a temporary directory, so go clean is mainly concerned with object files left by other tools or by manual invocations of go build.</p>
<p>If a package argument is given or the <b>-i</b> or <b>-r</b> flag is set, clean removes the following files from each of the source directories corresponding to the import paths:</p>
<dl> 
<dt><b>_obj/</b></dt> 
<dd>old object directory, left from Makefiles</dd> 
<dt><b>_test/</b></dt> 
<dd>old test directory, left from Makefiles</dd> 
<dt><b>_testmain.go</b></dt> 
<dd>old gotest file, left from Makefiles</dd> 
<dt><b>test.out</b></dt> 
<dd>old test log, left from Makefiles</dd> 
<dt><b>build.out</b></dt> 
<dd>old test log, left from Makefiles</dd> 
<dt><b>*.[568ao]</b></dt> 
<dd>object files, left from Makefiles</dd> 
<dt><b>DIR(.exe)</b></dt> 
<dd>from go build</dd> 
<dt><b>DIR.test(.exe)</b></dt> 
<dd>from go test <b>-c</b></dd> 
<dt><b>MAINFILE(.exe)</b></dt> 
<dd>from go build MAINFILE.go</dd> 
<dt><b>*.so</b></dt> 
<dd>from SWIG</dd>
</dl>
<p>In the list, DIR represents the final path element of the directory, and MAINFILE is the base name of any Go source file in the directory that is not included when building the package.</p> <h2>OPTIONS</h2>
<p>The <b>-i</b> flag causes clean to remove the corresponding installed archive or binary (what `go install' would create).</p>
<p>The <b>-n</b> flag causes clean to print the remove commands it would execute, but not run them.</p>
<p>The <b>-r</b> flag causes clean to be applied recursively to all the dependencies of the packages named by the import paths.</p>
<p>The <b>-x</b> flag causes clean to print remove commands as it executes them.</p>
<p>The <b>-cache</b> flag causes clean to remove the entire go build cache.</p>
<p>The <b>-testcache</b> flag causes clean to expire all test results in the go build cache.</p>
<p>The <b>-modcache</b> flag causes clean to remove the entire module download cache, including unpacked source code of versioned dependencies.</p>
<p>The <b>-fuzzcache</b> flag causes clean to remove files stored in the Go build cache for fuzz testing. The fuzzing engine caches files that expand code coverage, so removing them may make fuzzing less effective until new inputs are found that provide the same coverage. These files are distinct from those stored in testdata directory; clean does not remove those files.</p>
<p>For more about build flags, see `go help build'.</p>
<p>For more about specifying packages, see `go help packages'.</p> <h2>AUTHOR</h2>
<p>This manual page was created using help2man and afterwards updating the output. It is maintained by the Debian Go Compiler Team &lt;team+go-compiler@tracker.debian.org&gt; for the Debian project (and may be used by others).</p>
