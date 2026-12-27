---
title: "iex(1)"
name: "iex"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iex/"
description: "iex – The Elixir shell"
---

<p><code>iex</code> – The Elixir shell</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>iex</code></td> <td>[<var>OPTIONS</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The interactive shell is used for evaluation, debugging and introspection of the Elixir runtime system. It is also possible to use the program for testing the work of small pieces of code escaping the stage of saving the code in a file.</p> <h2>OPTIONS</h2>
<p>Note that many of the options mentioned here were borrowed from the Erlang shell, therefore erl(1) can be used as an additional source of information on the options.</p>
<dl> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Displays the help message to the standard error (stderr) and exits.</dd> 
<dt><code>-v</code>, <code>--version</code></dt> 
<dd>Displays the Elixir version to the standard output (stdout) and exits.</dd> 
<dt><code>-e</code>, <code>--eval</code> <var>expression</var></dt> 
<dd>Evaluates the specified expression (see the <code>--rpc-eval</code> option).</dd> 
<dt><code>-r</code> <var>file</var></dt> 
<dd>Requires the specified file. In other words, the file is checked for existence at the start of <code>iex</code>.</dd> 
<dt><code>-S</code> <var>script</var></dt> 
<dd>Runs the specified script.</dd> 
<dt><code>-pa</code> <var>directory</var></dt> 
<dd>Adds the specified directory to the beginning of the code path. If the directory already exists, it will be removed from its old position and put to the beginning. <p>See also the function <b>Code.prepend_path/1</b>.</p> </dd> 
<dt><code>-pr</code> <var>file</var></dt> 
<dd>Does the same thing as <code>-r</code> (see above) but in parallel.</dd> 
<dt><code>-pz</code> <var>directory</var></dt> 
<dd>Adds the specified directory to the end of the code path. If the directory already exists, it will be neither removed from its old position nor put to the end. <p>See also the function <b>Code.append_path/1</b>.</p> </dd> 
<dt><code>--app</code> <var>application</var></dt> 
<dd>Starts the specified application and all its dependencies.</dd> 
<dt><code>--boot</code> <var>file</var></dt> 
<dd>Specifies the name of the boot file, <var>file</var>.boot, which is used to start the system. Unless File contains an absolute path, the system searches for <var>file</var>.boot in the current and $ROOT/bin directories. <p>Defaults to $ROOT/bin/start.boot.</p> <p>The option is equivalent to Erlang's <code>-boot</code>.</p> </dd> 
<dt><code>--boot-var</code> <var>var</var> <var>dir</var></dt> 
<dd>If the boot script contains a path variable <var>var</var> other than $ROOT, this variable is expanded to <var>dir</var>. Used when applications are installed in another directory than $ROOT/lib. <p>The option is equivalent to Erlang's <code>-boot_var</code>.</p> <p>See also the function <b>:systools.make_script/1,2</b> in SASL.</p> </dd> 
<dt><code>--erl</code> <var>parameters</var></dt> 
<dd>Serves the same purpose as ELIXIR_ERL_OPTIONS (see the <b>ENVIRONMENT</b> section)</dd> 
<dt><code>--erl-config</code> <var>file</var></dt> 
<dd>Specifies the name of a configuration file, <var>file</var>.config, which is used to configure applications. Note that the configuration file must be written in Erlang. <p>The option is equivalent to Erlang's <code>-config</code>.</p> </dd> 
<dt><code>--cookie</code> <var>value</var></dt> 
<dd>Specifies the magic cookie value. If the value isn't specified via the option when the node starts, it will be taken from the file ~/.erlang.cookie (see the <b>FILES</b> section). Distributed nodes can interact with each other only when their magic cookies are equal. <p>See also the function <b>Node.set_cookie/2</b>.</p> </dd> 
<dt><code>--hidden</code></dt> 
<dd>Starts a hidden node. <p>Connections between nodes are transitive. For example, if node A is connected to node B, and node B is connected to node C, then node A is connected to node C. The option <code>--hidden</code> allows creating a node which can be connected to another node, escaping redundant connections.</p> <p>The function <b>Node.list/0</b> allows getting the list of nodes connected to the target node; however, the list won't include hidden nodes. Depending on the input parameter, the function <b>Node.list/1</b> allows getting the list which contains only hidden nodes (the parameter <var>:hidden</var>) or both hidden and not hidden nodes (the parameter <var>:connected</var>).</p> </dd> 
<dt><code>--logger-otp-reports</code> <var>val</var></dt> 
<dd>Enables or disables OTP reporting (<var>val</var> can be either true or false).</dd> 
<dt><code>--logger-sasl-reports</code> <var>val</var></dt> 
<dd>Enables or disables SASL reporting (<var>val</var> can be either true or false).</dd> 
<dt><code>--sname</code> <var>name</var></dt> 
<dd>Gives a node a short name and starts it. Short names take the form of <var>name</var>@host, where host is the name of the target host (<a href="/docs/linux/man/1-hostname/">hostname</a>(1)) which runs the node. The nodes with short names can interact with each other only in the same local network.</dd> 
<dt><code>--name</code> <var>name</var></dt> 
<dd>Gives a node a long name and starts it. Long names take the form of <var>name</var>@host, where host is the IP address of the host which runs the node. In contrast to the nodes with short names, the nodes with long names aren't limited by boundaries of a local network (see above).</dd> 
<dt><code>--pipe-to</code> <var>pipedir</var> <var>logdir</var></dt> 
<dd>Starts the Erlang VM as a named <var>pipedir</var> and <var>logdir</var> (only for Unix-like operating systems).</dd> 
<dt><code>--rpc-eval</code> <var>node</var> <var>expression</var></dt> 
<dd>Evaluates the specified expression on the specified node (see the <code>--eval</code> option).</dd> 
<dt><code>--vm-args</code> <var>file</var></dt> 
<dd>Reads the command-line arguments from <var>file</var> and passes them to the Erlang VM. <p>The option is equivalent to Erlang's <code>-args_file</code>.</p> </dd> 
<dt><code>--dot-iex</code> <var>file</var></dt> 
<dd>Loads the specified file instead of .iex.exs (see the <b>FILES</b> section).</dd> 
<dt><code>--remsh</code> <var>node</var></dt> 
<dd>Connects to the specified node which was started with the <code>--sname</code> or <code>--name</code> options (see above).</dd> 
<dt><code>--</code></dt> 
<dd>Separates the options passed to the compiler from the options passed to the executed code.</dd>
</dl> <h2>NOTES</h2>
<p>The following options can be given more than once: <code>--boot-var</code>, <code>--erl-config</code>, <code>--eval</code>, <code>--rpc-eval</code>.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>ELIXIR_ERL_OPTIONS</code></dt> 
<dd>Allows passing parameters to the Erlang runtime.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.erlang.cookie</dt> 
<dd>Stores the magic cookie value which is used only when it wasn't specified via the option <code>--cookie</code> (see above). If the file doesn't exist when a node starts, it will be created.</dd> 
<dt>.iex.exs</dt> 
<dd>After <code>iex</code> starts, it seeks the file .iex.exs and, in a case of success, executes the code from the file in the context of the shell. At first the search starts in the current working directory; then, if necessary, it continues in the home directory.</dd>
</dl> <h2>SEE ALSO</h2>
<p>elixir(1), elixirc(1), mix(1)</p> <h2>AUTHOR</h2>
<dl> 
<dt>Elixir is maintained by The Elixir Team.</dt> <dd style="width: auto;"> </dd> 
<dt>This manual page was contributed by Evgeny Golyshev.</dt> <dd style="width: auto;"> </dd> 
<dt>Copyright (c) 2012 Plataformatec.</dt> <dd style="width: auto;"> </dd> 
<dt>Copyright (c) 2021 The Elixir Team.</dt> <dd style="width: auto;"> </dd>
</dl> <h2>INTERNET RESOURCES</h2>
<dl> 
<dt>Main website: https://elixir-lang.org</dt> <dd style="width: auto;"> </dd> 
<dt>Documentation: https://elixir-lang.org/docs.html</dt> <dd style="width: auto;"> </dd>
</dl>
