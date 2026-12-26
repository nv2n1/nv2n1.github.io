---
title: "go-packages(7)"
name: "go-packages"
section: "7"
letter: "g"
url: "/docs/linux/man/7-go-packages/"
description: "packages – package lists and patterns"
---

<p>packages – package lists and patterns</p> <h2>DESCRIPTION</h2>
<p>Many commands apply to a set of packages:</p>
<p><b>go</b> &lt;<i>action</i>&gt; [<i>packages</i>]</p>
<p>Usually, [<i>packages</i>] is a list of package patterns, which can take several forms:</p>
<ul> <li>A relative or absolute path to a file system directory, which can contain “...” wildcard elements.</li> <li>An import path, which can also contain “...” wildcard elements.</li> <li>A reserved name that expands to a set of packages</li> <li>A list of files</li>
</ul>
<p>If no import paths are given, the action applies to the package in the current directory.</p>
<p>“...” elements in filesystem or import paths expand to match 0 or more path elements. Specific rules are described below.</p>
<p>File system patterns</p>
<p>Patterns beginning with a file system root like / on Unixes, or a volume name like C: on Windows are interpreted as absolute file system paths. Patterns beginning with a “.” or “..” element are interpreted as relative file system paths. File system paths denote the package contained within the given directory.</p>
<p>Relative paths can be used as a shorthand on the command line. If you are working in the directory containing the code imported as “unicode” and want to run the tests for “unicode/utf8”, you can type “go test ./utf8” instead of needing to specify the full path. Similarly, in the reverse situation, “go test ..” will test “unicode” from the “unicode/utf8” directory. Relative patterns are also allowed, such as “go test ./...” to test all subdirectories.</p>
<p>File system patterns expanded with the “...” wildcard exclude the following:</p>
<ul> <li>Directories named “vendor”</li> <li>Directories named “testdata”</li> <li>Files and directories with names beginning with “_” or “.”</li> <li>Directories that contain a go.mod file</li> <li>Directories matching an ignore directive in a module’s go.mod file</li>
</ul>
<p>These can be included by either using them in the prefix, or changing into the directories. For example, “./...” won’t match a “./testdata/foo” package, but “./testdata/...” will.</p>
<p>Directories containing other go modules, which are denoted by the presence of a go.mod file, can only be matched by changing the working directory into module.</p>
<p>Import path patterns</p>
<p>Patterns may be import paths as described in “go help importpath”. Import path patterns natch the packages from modules in the build list. The “build list” is the list of module versions used for a build. See https://go.dev/ref/mod#glos-build-list for more details.</p>
<p>Some commands accept versioned package patterns, such as:</p>
<p>“example.com/my/module@v1.2.3”</p>
<p>These describe the matching package at the given version, independent of the versions used by the current module.</p>
<p>Import path patterns may also use a “...” wildcard, such as:</p>
<p>“example.com/my/module/...”.</p>
<p>This can be combined with the version specifier such as:</p>
<p>“example.com/my/module/...@latest”.</p>
<p>Import path pattern expansion with “...” depends on context:</p>
<ul> <li>“prefix/...” matches all packages in modules in the build list that share the prefix, even if they belong to different modules.</li> <li>patterns that include a version specifier such as in “prefix/...@latest” only match packages from the module that “prefix” belongs to.</li>
</ul>
<p>Reserved names</p>
<p>The following reserved names expand to a set of packages:</p>
<ul> <li>“work” expands to all packages in the main module (or workspace modules).</li> <li>“tool” expands to the tools defined in the current module’s go.mod file.</li> <li>“all” expands to all packages in the main module (or workspace modules) and their dependencies, including dependencies needed by tests of any of those. In the legacy GOPATH mode, “all” expands to all packages found in all the GOPATH trees.</li> <li>“std” expands to all the packages in the standard library and their internal libraries.</li> <li>“cmd” expands to the Go repository’s commands and their internal libraries.</li>
</ul>
<p>List of .go files</p>
<p>If the pattern is a list of Go files rather than a complete package, the go command synthesizes a virtual package named “command-line-arguments” containing just the given files. In most cases, it is an error to do so (e.g. “go build main.go” or “go build *.go”). Instead prefer to operate on complete packages (directories), such as: “go build .”</p>
<p>Package names</p>
<p>Packages are identified by their import path. Import paths for packages in the standard library use their relative path under “$GOROOT/src”. Import paths for all other packages are a combination of their module name and their relative directory path within the module. Within a program, all packages must be identified by a unique import path.</p>
<p>Packages also have names, declared with the “package” keyword in a .go file, and used as the identifier when imported by another package. By convention, the names of importable packages match the last element of their import path, generally the name of the directory containing the package.</p>
<p>Package names do not have to be unique within a module, but packages that share the same name can’t be imported together without one of them being aliased to a different name.</p>
<p>As the go command primarily operates on directories, all non test .go files within a directory (excluding subdirectories) should share the same package declaration. Test files may suffix their package declaration with “_test”, tests in these files are compiled as a separate package and don’t have access to unexported identifiers of their corresponding package. See “go help test” and “go help testflag” for details.</p>
<p>There following package names have special meanings:</p>
<ul> <li>“main” denotes the top-level package in a stand-alone executable. “main” packages cannot be imported.</li> <li>“documentation” indicates documentation for a non-Go program in the directory. Files in package documentation are ignored by the go command.</li> <li>“_test” suffix in “*_test.go” files. These form a separate test package that only has access to the colocated package’s exported identifiers. See “go doc testing” for details.</li>
</ul>
<p>For more information about import paths, see “go help importpath”.</p> <h2>AUTHOR</h2>
<p>This manual page was created using help2man and afterwards updating the output. It is maintained by the Debian Go Compiler Team &lt;team+go-compiler@tracker.debian.org&gt; for the Debian project (and may be used by others).</p>
