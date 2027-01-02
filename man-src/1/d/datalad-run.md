---
title: "datalad-run(1)"
name: "datalad-run"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-run/"
description: "datalad run – run an arbitrary shell command and record its impact on a dataset."
---

<p><b>datalad run</b> - run an arbitrary shell command and record its impact on a dataset.</p> <h2>SYNOPSIS</h2>
<pre><code>datalad run [-h] [-d DATASET] [-i PATH] [-o PATH] [--expand {inputs|outputs|both}] [--assume-ready {inputs|outputs|both}] [--explicit] [-m MESSAGE] [--sidecar {yes|no}] [--dry-run {basic|command}] [-J NJOBS] [--version] ...</code></pre><h2>DESCRIPTION</h2>
<p>It is recommended to craft the command such that it can run in the root directory of the dataset that the command will be recorded in. However, as long as the command is executed somewhere underneath the dataset root, the exact location will be recorded relative to the dataset root.</p>
<p>If the executed command did not alter the dataset in any way, no record of the command execution is made.</p>
<p>If the given command errors, a COMMANDERROR exception with the same exit code will be raised, and no modifications will be saved. A command execution will not be attempted, by default, when an error occurred during input or output preparation. This default ``stop`` behavior can be overridden via --on-failure ....</p>
<p>In the presence of subdatasets, the full dataset hierarchy will be checked for unsaved changes prior command execution, and changes in any dataset will be saved after execution. Any modification of subdatasets is also saved in their respective superdatasets to capture a comprehensive record of the entire dataset hierarchy state. The associated provenance record is duplicated in each modified (sub)dataset, although only being fully interpretable and re-executable in the actual top-level superdataset. For this reason the provenance record contains the dataset ID of that superdataset.</p> <h3>Command format</h3>
<p>A few placeholders are supported in the command via Python format specification. &quot;{pwd}&quot; will be replaced with the full path of the current working directory. &quot;{dspath}&quot; will be replaced with the full path of the dataset that run is invoked on. &quot;{tmpdir}&quot; will be replaced with the full path of a temporary directory. &quot;{inputs}&quot; and &quot;{outputs}&quot; represent the values specified by --input and --output. If multiple values are specified, the values will be joined by a space. The order of the values will match that order from the command line, with any globs expanded in alphabetical order (like bash). Individual values can be accessed with an integer index (e.g., &quot;{inputs[0]}&quot;).</p>
<p>Note that the representation of the inputs or outputs in the formatted command string depends on whether the command is given as a list of arguments or as a string (quotes surrounding the command). The concatenated list of inputs or outputs will be surrounded by quotes when the command is given as a list but not when it is given as a string. This means that the string form is required if you need to pass each input as a separate argument to a preceding script (i.e., write the command as &quot;./script {inputs}&quot;, quotes included). The string form should also be used if the input or output paths contain spaces or other characters that need to be escaped.</p>
<p>To escape a brace character, double it (i.e., &quot;{{&quot; or &quot;}}&quot;).</p>
<p>Custom placeholders can be added as configuration variables under &quot;datalad.run.substitutions&quot;. As an example:</p>
<p>Add a placeholder &quot;name&quot; with the value &quot;joe&quot;::</p>
<p> <br/> % datalad configuration --scope branch set datalad.run.substitutions.name=joe <br/> % datalad save -m &quot;Configure name placeholder&quot; .datalad/config</p>
<p>Access the new placeholder in a command::</p>
<p> <br/> % datalad run &quot;echo my name is {name} &gt;me&quot;</p> <h3>Examples</h3>
<p>Run an executable script and record the impact on a dataset::</p>
<p> <br/> % datalad run -m 'run my script' 'code/script.sh'</p>
<p>Run a command and specify a directory as a dependency for the run. The contents of the dependency will be retrieved prior to running the script::</p>
<p> <br/> % datalad run -m 'run my script' -i 'data/*' 'code/script.sh'</p>
<p>Run an executable script and specify output files of the script to be unlocked prior to running the script::</p>
<p> <br/> % datalad run -m 'run my script' -i 'data/*' -o 'output_dir/*' 'code/script.sh'</p>
<p>Specify multiple inputs and outputs::</p>
<p> <br/> % datalad run -m 'run my script' -i 'data/*' -i 'datafile.txt' -o 'output_dir/*' -o 'outfile.txt' 'code/script.sh'</p>
<p>Use ** to match any file at any directory depth recursively. Single * does not check files within matched directories.::</p>
<p> <br/> % datalad run -m 'run my script' -i 'data/**/*.dat' -o 'output_dir/**' 'code/script.sh'</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>COMMAND</dt> 
<dd>command for execution. A leading '--' can be used to disambiguate this command from the preceding options to DataLad.  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-d</b> <i>DATASET</i>, <b>--dataset</b> <i>DATASET</i></dt> 
<dd>specify the dataset to record the command results in. An attempt is made to identify the dataset based on the current working directory. If a dataset is given, the command will be executed in the root directory of this dataset. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>-i</b> PATH, <b>--input</b> PATH</dt> 
<dd>A dependency for the run. Before running the command, the content for this relative path will be retrieved. A value of &quot;.&quot; means &quot;run datalad get .&quot;. The value can also be a glob. This option can be given more than once.</dd> 
<dt><b>-o</b> PATH, <b>--output</b> PATH</dt> 
<dd>Prepare this relative path to be an output file of the command. A value of &quot;.&quot; means &quot;run datalad unlock .&quot; (and will fail if some content isn't present). For any other value, if the content of this file is present, unlock the file. Otherwise, remove it. The value can also be a glob. This option can be given more than once.</dd> 
<dt><b>--expand</b> {inputs|outputs|both}</dt> 
<dd>Expand globs when storing inputs and/or outputs in the commit message. Constraints: value must be one of ('inputs', 'outputs', 'both')</dd> 
<dt><b>--assume-ready</b> {inputs|outputs|both}</dt> 
<dd>Assume that inputs do not need to be retrieved and/or outputs do not need to unlocked or removed before running the command. This option allows you to avoid the expense of these preparation steps if you know that they are unnecessary. Constraints: value must be one of ('inputs', 'outputs', 'both')</dd> 
<dt><b>--explicit</b></dt> 
<dd>Consider the specification of inputs and outputs to be explicit. Don't warn if the repository is dirty, and only save modifications to the listed outputs.</dd> 
<dt><b>-m</b> MESSAGE, <b>--message</b> MESSAGE</dt> 
<dd>a description of the state or the changes made to a dataset. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--sidecar</b> {yes|no}</dt> 
<dd>By default, the configuration variable 'datalad.run.record-sidecar' determines whether a record with information on a command's execution is placed into a separate record file instead of the commit message (default: off). This option can be used to override the configured behavior on a case-by-case basis. Sidecar files are placed into the dataset's '.datalad/runinfo' directory (customizable via the 'datalad.run.record-directory' configuration variable). Constraints: value must be NONE or value must be convertible to type bool</dd> 
<dt><b>--dry-run</b> {basic|command}</dt> 
<dd>Do not run the command; just display details about the command execution. A value of &quot;basic&quot; reports a few important details about the execution, including the expanded command and expanded inputs and outputs. &quot;command&quot; displays the expanded command only. Note that input and output globs underneath an uninstalled dataset will be left unexpanded because no subdatasets will be installed for a dry run. Constraints: value must be one of ('basic', 'command')</dd> 
<dt><b>-J</b> NJOBS, <b>--jobs</b> NJOBS</dt> 
<dd>how many parallel jobs (where possible) to use. &quot;auto&quot; corresponds to the number defined by 'datalad.runtime.max-annex-jobs' configuration item NOTE: This option can only parallelize input retrieval (get) and output recording (save). DataLad does NOT parallelize your scripts for you. Constraints: value must be convertible to type 'int' or value must be NONE or value must be one of ('auto',)</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
