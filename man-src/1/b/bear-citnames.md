---
title: "bear-citnames(1)"
name: "bear-citnames"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bear-citnames/"
description: "bear-citnames – deduce command semantic"
---

<p>bear-citnames – deduce command semantic</p> <h2>SYNOPSIS</h2>
<pre><code>bear citnames [options] --input &lt;file&gt; --output &lt;file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The name citnames comes from to reverse the word “semantic”.</p>
<p>Because when you type a command, you know your intent. The command execution is just a thing to achieve your goal. This program takes the command which was executed, and try to find out what the intent was to run that command. It deduces the semantic of the command.</p>
<p>This is useful to generate a compilation database. Citnames get a list of commands, and it creates a JSON compilation database. (This is currently the only output of the tool.)</p> <h2>OPTIONS</h2>
<dl> 
<dt>--version</dt> 
<dd>Print version number.</dd> 
<dt>--help</dt> 
<dd>Print help message.</dd> 
<dt>--verbose</dt> 
<dd>Enable verbose logging.</dd> 
<dt>--input <i>file</i></dt> 
<dd>Specify input file. (Default file name provided.) The input is a command execution list, with some extra information. The syntax is detailed in a separate section.</dd> 
<dt>--output <i>file</i></dt> 
<dd>Specify output file. (Default file name provided.) The output is currently a JSON compilation database.</dd> 
<dt>--append</dt> 
<dd>Use previously generated output file and append the new entries to it. This way you can run continuously during work, and it keeps the compilation database up to date. File deletion and addition are both considered. But build process change (compiler flags change) might cause duplicate entries.</dd> 
<dt>--run-checks</dt> 
<dd>Allow the program to verify file location checks on the current machine it runs. (Default value provided. Run help to query it.) This is important if the execution list is not from the current host.</dd> 
<dt>--config <i>file</i></dt> 
<dd>Specify a configuration file. The configuration file captures how the output should be formatted and which entries it shall contain.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>Citnames exit status is non-zero in case of IO problems, otherwise it’s zero. The exit status is independent of how many command it recognized or was it recognized at all.</p> <h2>OBSERVABILITY</h2>
<p>Any insight about the command recognition logic can be observed with --verbose flag on the standard error. Otherwise, the command is silent.</p> <h2>INPUT FILE</h2>
<p>It’s a JSON file, with the command execution history. (Plus some metadata, that is useful for debugging the application which was produced it.) This file can be produced by the bear intercept command, which records the process executions of a build.</p>
<p>Read more about the syntax of the file in the bear-intercept(1) man page.</p> <h2>OUTPUT FILE</h2>
<p>Currently, the only output format is the JSON compilation database. Read more about the syntax of that in the bear(1) man page.</p> <h2>CONFIG FILE</h2>
<p>The config file influences the command recognition (by the section “compilation”) and the output format (by the section “output”).</p>
<p>The config file is optional. The program will use default values, which can be dumped with the --verbose flags.</p>
<p>Some parts of the file has overlap with the command line arguments. If both present the command line argument overrides the config file values.</p>
<dl> 
 
<dd> <pre>{
  &quot;compilation&quot;: {
    &quot;compilers_to_recognize&quot;: [
      {
        &quot;executable&quot;: &quot;/usr/bin/mpicc&quot;,
        &quot;flags_to_add&quot;: [&quot;-I/opt/MPI/include&quot;],
        &quot;flags_to_remove&quot;: [&quot;-Wall&quot;]
      }
    ],
    &quot;compilers_to_exclude&quot;: []
  },
  &quot;output&quot;: {
    &quot;content&quot;: {
      &quot;include_only_existing_source&quot;: true,
      &quot;paths_to_include&quot;: [],
      &quot;paths_to_exclude&quot;: [],
      &quot;duplicate_filter_fields&quot;: &quot;file_output&quot;
    },
    &quot;format&quot;: {
      &quot;command_as_array&quot;: true,
      &quot;drop_output_field&quot;: false
    }
  }
}
    </pre> </dd>
</dl>
<dl> 
<dt><b></b><b>compilation.compilers_to_recognize</b><b></b></dt> 
<dd>where compiler can be specified, which are not yet recognized by default. The executable is an absolute path to the compiler. The flags_to_add is an optional attribute, which contains flags which will append to the final output. (It’s a good candidate to use this for adding OpenMPI compiler wrapper flags from the mpicc --showme:compile output.) The flags_to_remove is an optional attribute, where the given flags will be removed for the final argument list. (The flags checked for equality only, no regex match. Flags with arguments are not good candidates to put here, because the removal logic is too simple for that.)</dd> 
<dt><b></b><b>compilation.compilers_to_exclude</b><b></b></dt> 
<dd>this is an optional list of executables (with absolute path) which needs to be removed from the output.</dd> 
<dt><b></b><b>output.content</b><b></b></dt> 
<dd>The paths_to_include and paths_to_exclude are for filter out entries from these directories. (Directory names can be absolute paths or relative to the current working directory if the --run-checks flag passed.) The include_only_existing_source allows or disables file check for the output. The --run-checks flag overrides this config value. The duplicate_filter_fields select the method how duplicate entries are detected in the output. The possible values for this field are: all, file and file_output.</dd> 
<dt><b></b><b>output.format</b><b></b></dt> 
<dd>The command_as_array controls which command field is emitted in the output. True produces arguments, false produces command field. The drop_output_field will disable the output field from the output.</dd>
</dl> <h2>SEE ALSO</h2>
<p>bear(1), bear-intercept(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012-2024 by László Nagy &lt;https://github.com/rizsotto/Bear&gt;</p> <h2>AUTHORS</h2>
<p>László Nagy.</p>
