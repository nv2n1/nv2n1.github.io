---
title: "mix(1)"
name: "mix"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mix/"
description: "mix – The software project management tool"
---

<p><code>mix</code> – The software project management tool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mix</code></td> <td>[<var>TASK</var>] [<var>project_name</var>]</td> </tr>
</table><table> <tr> <td><code>elixir</code></td> <td>[<var>OPTIONS</var>] <code>-S</code> <code>mix</code> [<var>TASK</var>] [<var>project_name</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mix</code> is intended for both organizing code into projects and their maintenance. For the latter the tool offers some advanced features like dependency management, packaging, preparing documentation, testing and so on.</p>
<p>Have a look at the <b>SYNOPSIS</b> section and the second way of running <code>mix</code> it offers. The point is that the tool is none other than the Elixir script, therefore it can be invoked via elixir(1) in the same way as any other script. It's useful when you want to run <code>mix</code> with particular options.</p> <h2>DEFINITIONS</h2>
<p>All the <code>mix</code> functionality is represented by a set of tasks. A <i>task</i> is a piece of code written in Elixir and intended for solving a particular problem. Like programs, many tasks accept input parameters and/or support options which slightly modify their behavior, but others do not. There are two types of tasks: those that are available after installation this or that archive (local tasks) and those that are offered by <code>mix</code> (built-in tasks). The <b>run</b> task will be executed by default if none other has been specified.</p>
<p>In spite of the fact that the greater part of <code>mix</code> is tasks, the man page doesn't contain the help information related to each of them because <code>mix</code> is self-descriptive. Thus, using the <b>help</b> task, you can get both the full list of local/built-in tasks and the information related to a particular task.</p>
<p>An <i>archive</i>, in terms of Erlang/OTP, is the ZIP file with the <i>.ez</i> extension which contains a precompiled OTP application with all its dependencies [1].</p>
<p>An <i>application</i> is an entity that helps to combine sets of components into a single unit to simplify their reusing in other systems [2].</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>MIX_ARCHIVES</code></dt> 
<dd>Allows specifying the directory into which the archives should be installed (see <b>mix help archive.install</b>). The <i>~/.mix/archives</i> directory is used for this purpose by default.</dd> 
<dt><code>MIX_DEBUG</code></dt> 
<dd>When set, outputs debug information about each task before running it.</dd> 
<dt><code>MIX_ENV</code></dt> 
<dd>Allows specifying which environment should be used. The <i>dev</i> environment is used by default if none other has been specified. <p>Sometimes you have to use a particular set of configuration parameter values or perform particular steps when you compile or run a project (or in some other cases). The <code>mix</code> environments allow grouping values of configuration parameters and steps to switch between them by specifying the necessary environment via MIX_ENV.</p> </dd> 
<dt><code>MIX_TARGET</code></dt> 
<dd>Allows specifying which target should be used. The <i>host</i> target is used by default if none other has been specified.</dd> 
<dt><code>MIX_EXS</code></dt> 
<dd>Allows changing the full path to the <i>mix.exs</i> file (see <b>FILES</b> section). The most obvious use case is to have more than one copy of <i>mix.exs</i> in a project, but it's worth noting that MIX_EXS should be used only if the <code>mix</code> environments (see above) are not enough to solve the problem.</dd> 
<dt><code>MIX_HOME</code></dt> 
<dd>path to Mix's home directory, stores configuration files and scripts used by Mix</dd> 
<dt>MIX_INSTALL_DIR</dt> 
<dd>Specifies directory where Mix.install/2 keeps installs cache</dd> 
<dt>MIX_INSTALL_FORCE</dt> 
<dd>Runs Mix.install/2 with empty install cache</dd> 
<dt><code>MIX_PATH</code></dt> 
<dd>Allows expanding the code path. If the MIX_PATH environment variable has a value which consists of multiple paths, they must be colon-separated (for Unix-like operating systems) or semicolon-separated (for Windows). <p>As mentioned above, there are two types of tasks: local and built-in. These tasks are always visible for <code>mix</code> because the directories, in which they are located, are a part of code path. If a task belongs to neither the one type nor the other, MIX_PATH helps you say to <code>mix</code> where it should search the task.</p> </dd> 
<dt><code>MIX_QUIET</code></dt> 
<dd>When set, does not print information messages to the terminal.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>mix.exs</dt> 
<dd>Contains the most significant information related to the project, such as its name, version, list of dependencies and so on. As a rule, the file is named <i>mix.exs</i> and located at the top of the project's source tree, but you can change the full path to it using the MIX_EXS environment variable (see the <b>ENVIRONMENT</b> section).</dd> 
<dt>mix.lock</dt> 
<dd>Allows locking down the project dependencies with a proper version range before performing any updates. It is useful when you know that your project is incompatible with newer versions of certain dependencies. The file is located at the top of the project's source tree as well as <i>mix.exs</i> (see above).</dd>
</dl> <h2>REFERENCES</h2>
<dl> 
<dt>[1] https://www.erlang.org/doc/man/code.html#id103620</dt> <dd style="width: auto;"> </dd> 
<dt>[2] https://www.erlang.org/doc/design_principles/applications.html</dt> <dd style="width: auto;"> </dd>
</dl> <h2>SEE ALSO</h2>
<p>elixir(1), elixirc(1), iex(1)</p> <h2>AUTHOR</h2>
<dl> 
<dt>Elixir is maintained by The Elixir Team.</dt> <dd style="width: auto;"> </dd> 
<dt>This manual page was contributed by Evgeny Golyshev.</dt> <dd style="width: auto;"> </dd> 
<dt>Copyright (c) 2012 Plataformatec.</dt> <dd style="width: auto;"> </dd> 
<dt>Copyright (c) 2021 The Elixir Team.</dt> <dd style="width: auto;"> </dd>
</dl> <h2>INTERNET RESOURCES</h2>
<dl> 
<dt>Main website: https://elixir-lang.org</dt> <dd style="width: auto;"> </dd> 
<dt>Documentation: https://elixir-lang.org/docs.html</dt> <dd style="width: auto;"> </dd> 
<dt>Package manager: https://hex.pm</dt> <dd style="width: auto;"> </dd>
</dl>
