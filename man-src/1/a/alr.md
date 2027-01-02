---
title: "alr(1)"
name: "alr"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alr/"
description: "alr – Ada Library Repository"
---

<p>alr – Ada Library Repository</p> <h2>SYNOPSIS</h2>
<pre><code>alr [global options] &lt;command&gt; [command options]] [&lt;arguments&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><i>Alire</i> is a source-based package manager for the Ada and SPARK programming languages.</p>
<p>It is a way for developers to easily build upon projects (libraries or programs) shared by the community, but also to easily share their projects for others to build upon.</p>
<p>In the Alire vocabulary, sources of projects/libraries/programs are provided by what is called a <i>crate</i>. A crate can depend on crates, and other crates can depend on it. For instance, the <i>libgpr</i> crate depends on the <i>xmlada</i> crate.</p>
<p>Crates can have multiple dependencies, themselves having multiple dependencies. This forms a dependency graph. Alire's main task is to automatically fetch, build and upgrade the crates of the dependency graph so you don't have to do it by hand.</p>
<p>The main interface into the <i>Alire</i> ecosystem is a command line tool called <i>alr</i>.</p> <h3>User defined command aliases</h3>
<p>Command aliases can be defined in local or global configuration.</p>
<p>For example the following command: &quot;$ alr config --set --global alias.graph 'show --graph'&quot; Defines a global alias for the 'show' command with a '--graph' switch.</p>
<p>&quot;$ alr graph&quot; is equivalent to &quot;alr show --graph&quot;</p> <h3>Naming rules for crate and index names</h3>
<p>Identifiers for crates and indexes must use lowercase alphanumeric characters from the latin alphabet. Underscores can also be used except as the first character.</p>
<p>Length must be of 3 to 64 characters.</p> <h3>Configuration and use of toolchains</h3>
<p>Alire indexes binary releases of GNAT and gprbuild. The compilers are indexed with their target name, e.g., gnat_native or gnat_riscv_elf.</p>
<p>Use alr toolchain --help to obtain information about toolchain management. Alire can be configured to rely on a toolchain installed by the user in the environment, or to use one of the indexed toolchains whenever possible.</p>
<p>Some crates may override the default toolchain by specifying dependencies on particular compiler crates, for example to use a cross-compiler. In this situation, a compiler already available (selected as default or already installed) will take precedence over a compiler available in the catalog.</p>
<p>See also https://alire.ada.dev/docs/#toolchains for additional details about compiler dependencies and toolchain interactions.</p>
 <h2>SEE ALSO</h2>
<p><i>alr-get(1)</i>, <i>alr-index(1)</i>, <i>alr-init(1)</i>, <i>alr-pin(1)</i>, <i>alr-search(1)</i>, <i>alr-show(1)</i>, <i>alr-update(1)</i>, <i>alr-with(1)</i>, <i>gprbuild(1)</i></p> <h2>AUTHOR</h2>
<p>Generated with generate-man from Alire execution</p>
