---
title: "hare-module(5)"
name: "hare-module"
section: "5"
letter: "h"
url: "/docs/linux/man/5-hare-module/"
description: "hare-module – Hare module layout"
---

<p>hare-module – Hare module layout</p> <h2>DESCRIPTION</h2>
<p>Hare modules are represented as directories in the filesystem. A directory is a valid Hare module if it contains at least one Hare source file (with the file extension <b>.ha</b>), or if it contains a file named <b>README</b>.</p>
<p>All files which end in <b>.ha</b>, <b>.s</b>, and <b>.o</b> are treated as inputs to the module, and are respectively treated as Hare sources, assembly sources, and objects to be linked into the final binary.</p>
<p>The list of files considered eligible may be filtered by build tags (see <b>BUILD</b> <b>TAGS</b> below). The format for the filename is <i>name</i>[<i>tagset</i>].<i>ext</i>, where the <i>name</i> is user-defined, the <i>ext</i> is either <b>ha</b>, <b>s</b>, or <b>o</b>, and a tagset (see <b>BUILD TAGS</b>) is optionally provided after the name. A file will only be included if all tags included (with +) in the tagset are present, and no tags excluded (with -) in the tagset are present.</p>
<p>Only one file for a given combination of <i>name</i> and <i>ext</i> will be selected for the build; the file selected is the one with the most tag specifiers. If there are two or more such files, the build driver will error out.</p>
<p>For example, if the following files are present in a directory:</p>

<ul> <li>foo.ha</li> <li>bar.ha</li> <li>bar+linux.ha</li> <li>bar+plan9.ha</li> <li>baz+x86_64.s</li> <li>bat-x86_64.ha</li>
</ul>
<p>If the build tags are +linux+x86_64, then the files which are included in the module are foo.ha, bar+linux.ha, and baz+x86_64.s. If the following files are added:</p>

<ul> <li>meep+linux-libc.ha</li> <li>meep+linux+x86_64.ha</li>
</ul>
<p>then the build driver will error out, unless +libc is added to the build tags.</p>
<p>Additionally, subdirectories in a module will be considered part of that module if their name consists only of a tagset, e.g. &quot;+linux&quot; or &quot;-x86_64&quot;. A directory with only a name (but without a tagset, e.g. &quot;example&quot;) is considered a submodule, and as such must be imported separately. For example, &quot;foo::bar&quot; refers to foo/bar/. If a directory name contains both a name and a tagset, the build driver will error out.</p> <h2>DEPENDENCY RESOLUTION</h2>
<p>The &quot;use&quot; directives in each Hare source file used as an input to <b>hare-build</b>(1), <b>hare-run</b>(1), or <b>hare-test</b>(1) are scanned and used to determine the dependencies for a program. This process is repeated for each dependency to obtain a complete dependency tree.</p>
<p>Dependencies are searched for by examining first the current working directory, then each component of the <b>HAREPATH</b>, which is a list of paths separated by colons. <b>HAREPATH</b> is obtained from the environment variable of the same name. If the environment variable is unset, a default value is used, which can be viewed with the <b>hare version -v</b> command. Typically, it is set to include the path to the standard library installed on the system, as well as a system-provided location for third-party modules installed via the system package manager.</p>
<p><b>hare-deps</b>(1) may be used to print the dependency tree of a Hare module.</p> <h2>BUILD TAGS</h2>
<p>Build tags allow you to add constraints on what features or platforms are enabled for your build. A tag is a name, consisting of characters which aren't any of '+', '-', or '.', and a '+' or '-' prefix to signal inclusivity or exclusivity.</p>
<p>To add or remove build tags, use the <b>-T</b> flag. For example, <b>-T +foo-bar</b> will add the 'foo' tag and remove the 'bar' tag.</p>
<p>Some tags are enabled by default, enabling features for the host platform. You can view the default tagset by running <b>hare version -v</b>. To remove all default tags, use <b>-T^</b>.</p> <h2>SEE ALSO</h2>
<p><b>hare</b>(1), <b>hare-build</b>(1), <b>hare-run</b>(1), <b>hare-test</b>(1)</p>
