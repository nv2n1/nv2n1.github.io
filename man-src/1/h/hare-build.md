---
title: "hare-build(1)"
name: "hare-build"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hare-build/"
description: "hare-build – compile a Hare program or module"
---

<p>hare-build – compile a Hare program or module</p> <h2>SYNOPSIS</h2>
<pre><code>hare build [-hFqv]
[-a arch]
[-D ident[:type]=value]
[-j jobs]
[-L libdir]
[-l libname]
[-N namespace]
[-o path]
[-R]
[-T tagset]
[-t type]
[path]</code></pre><h2>DESCRIPTION</h2>
<p><b>hare build</b> compiles a Hare program or module. The <i>path</i> argument is a path to a Hare source file or to a directory which contains a Hare module (see <b>hare-module</b>(5)). If no path is given, the Hare module contained in the current working directory is built.</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Print the help text.</p>
<p><b>-F</b></p>
<p>Build for freestanding (non-hosted) environment. See <b>FREESTANDING</b> <b>ENVIRONMENT</b>.</p>
<p><b>-q</b></p>
<p>Outside of errors, don't write anything to stdout while building.</p>
<p><b>-v</b></p>
<p>Enable verbose logging. Specify twice to increase verbosity.</p>
<p><b>-a</b> <i>arch</i></p>
<p>Set the desired architecture for cross-compiling. See <b>ARCHITECTURES</b> for supported architecture names.</p>
<p><b>-D</b> <i>ident[:type]=value</i></p>
<p>Define a constant in the type system. <i>ident</i> is parsed as a Hare identifier (e.g. &quot;foo::bar::baz&quot;), <i>type</i> as a Hare type (e.g. &quot;str&quot; or &quot;struct { x: int, y: int }&quot;), and <i>value</i> as a Hare expression (e.g. &quot;42&quot;). Take care to address any necessary escaping to avoid conflicts between your shell syntax and Hare syntax.</p>
<p><b>-j</b> <i>jobs</i></p>
<p>Set the maximum number of jobs to execute in parallel. The default is the number of processors available on the host.</p>
<p><b>-L</b> <i>libdir</i></p>
<p>Add a directory to the linker library search path.</p>
<p><b>-l</b> <i>libname</i></p>
<p>Link with the named system library. The name is passed directly to the linker. Linking with any library will also link with <b><a href="/docs/linux/man/7-libc/">libc</a></b>(7) and add the +libc tag to the default build tags (see <b>BUILD TAGS</b> in <b>hare-module</b>(5)).</p>
<p><b>-N</b> <i>namespace</i></p>
<p>Override the namespace for the module.</p>
<p><b>-o</b> <i>path</i></p>
<p>Set the output file to the given path. Setting the path to <b>-</b> causes output to be written to stdout.</p>
<p><b>-R</b></p>
<p>Build in release mode. In debug mode (the default), the debug:: module is imported as a dependency, which automatically installs a number of runtime debugging features in your executable. See this module's documentation for details on these features.</p>
<p><b>-T</b> <i>tagset</i></p>
<p>Set or unset build tags. See <b>BUILD TAGS</b> in <b>hare-module</b>(5).</p>
<p><b>-t</b> <i>type</i></p>
<p>Set the build type. <i>type</i> should be one of s, o, or bin, for assembly, compiled object, or compiled binary, respectively. The default build type is compiled binary.</p> <h2>ARCHITECTURES</h2>
<p>The <b>-a</b> flag is used for cross-compilation to a target architecture different from the host architecture. The following architectures are currently supported:</p>

<ul> <li>aarch64</li> <li>riscv64</li> <li>x86_64</li>
</ul>
<p>The system usually provides reasonable defaults for the <b>AR</b>, <b>AS</b>, <b>LD</b>, and <b>CC</b> tools based on the desired target. However, you may wish to set these variables yourself to control the cross toolchain in use.</p> <h2>FREESTANDING ENVIRONMENT</h2>
<p>If run with <b>-F</b>, hare build will target a freestanding environment. This has the following effects:</p>

<ul> <li>No constraints are imposed on the signature of &quot;main&quot;</li> <li>Specifying external libraries with <b>-l</b> will <b>not</b> automatically:</li>
</ul> <ul> <li>Link with libc (add <b>-lc</b> manually if required)</li> <li>Add the +libc flag (add <b>-T+libc</b> manually if required)</li> <li>Use the C compiler for linking (use <b>LD=cc</b> if required)</li>
</ul> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect <b>hare build</b>'s execution:</p>

<table> <tr> <td><b>HARECACHE</b></td> <td>The path to the build cache. Defaults to <b>$XDG_CACHE_HOME/hare</b>, or <b>~/.cache/hare</b> if <b>$XDG_CACHE_HOME</b> isn't set.</td> </tr> <tr> <td><b>HAREPATH</b></td> <td>The list of directories to search for module dependencies in. See <b>hare-module</b>(5).</td> </tr> <tr> <td><b>NO_COLOR</b></td> <td>Disables all color output when set to a non-empty string.</td> </tr> <tr> <td><b>HAREC_COLOR</b></td> <td>Disables color output for <b>harec</b> when set to 0, enables it when set to any other value. This overrides <b>NO_COLOR</b>.</td> </tr> <tr> <td><b>HAREC</b></td> <td>Name of the <b>harec</b> command to use.</td> </tr> <tr> <td><b>HARECFLAGS</b></td> <td>Additional flags to pass to <b>harec</b>.</td> </tr> <tr> <td><b>QBE</b></td> <td>Name of the <b>qbe</b> command to use.</td> </tr> <tr> <td><b>QBEFLAGS</b></td> <td>Additional flags to pass to <b>qbe</b>.</td> </tr> <tr> <td><b>AR</b></td> <td>Name of the <b><a href="/docs/linux/man/1-ar/">ar</a></b>(1) command to use.</td> </tr> <tr> <td><b>ARFLAGS</b></td> <td>Additional flags to pass to <b><a href="/docs/linux/man/1-ar/">ar</a></b>(1).</td> </tr> <tr> <td><b>AS</b></td> <td>Name of the <b><a href="/docs/linux/man/1-as/">as</a></b>(1) command to use.</td> </tr> <tr> <td><b>ASFLAGS</b></td> <td>Additional flags to pass to <b><a href="/docs/linux/man/1-as/">as</a></b>(1).</td> </tr> <tr> <td><b>LD</b></td> <td>Name of the <b><a href="/docs/linux/man/1-ld/">ld</a></b>(1) command to use.</td> </tr> <tr> <td><b>LDLINKFLAGS</b></td> <td>Additional flags to pass to <b><a href="/docs/linux/man/1-ld/">ld</a></b>(1).</td> </tr> <tr> <td><b>CC</b></td> <td>Name of the <b><a href="/docs/linux/man/1-cc/">cc</a></b>(1) command to use when linking external libraries.</td> </tr> <tr> <td><b>LDFLAGS</b></td> <td>Additional linker flags to pass to <b><a href="/docs/linux/man/1-cc/">cc</a></b>(1).</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b>hare-run</b>(1), <b>hare-test</b>(1), <b>hare-module</b>(5), <b><a href="/docs/linux/man/1-ar/">ar</a></b>(1), <b><a href="/docs/linux/man/1-as/">as</a></b>(1), <b><a href="/docs/linux/man/1-cc/">cc</a></b>(1), <b><a href="/docs/linux/man/1-ld/">ld</a></b>(1)</p>
