---
title: "datalad-foreach-dataset(1)"
name: "datalad-foreach-dataset"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-foreach-dataset/"
description: "datalad foreach-dataset – run a command or Python code on the dataset and/or each of its sub-datasets."
---

<p><b>datalad foreach-dataset</b> - run a command or Python code on the dataset and/or each of its sub-datasets.</p> <h2>SYNOPSIS</h2>
<pre><code>datalad foreach-dataset [-h] [--cmd-type {auto|external|exec|eval}] [-d DATASET] [--state {present|absent|any}] [-r] [-R LEVELS] [--contains PATH] [--bottomup] [-s] [--output-streams {capture|pass-through|relpath}] [--chpwd {ds|pwd}] [--safe-to-consume {auto|all-subds-done|superds-done|always}] [-J NJOBS] [--version] ...</code></pre><h2>DESCRIPTION</h2>
<p>This command provides a convenience for the cases were no dedicated DataLad command is provided to operate across the hierarchy of datasets. It is very similar to `git submodule foreach` command with the following major differences</p>
<p>- by default (unless --subdatasets-only) it would include operation on the original dataset as well, - subdatasets could be traversed in bottom-up order, - can execute commands in parallel (see JOBS option), but would account for the order, e.g. in bottom-up order command is executed in super-dataset only after it is executed in all subdatasets.</p>
<p>Additional notes:</p>
<p>- for execution of &quot;external&quot; commands we use the environment used to execute external git and git-annex commands.</p> <h3>Command format</h3>
<p>--cmd-type external: A few placeholders are supported in the command via Python format specification:</p>
<p>- &quot;{pwd}&quot; will be replaced with the full path of the current working directory. - &quot;{ds}&quot; and &quot;{refds}&quot; will provide instances of the dataset currently operated on and the reference &quot;context&quot; dataset which was provided via ``dataset`` argument. - &quot;{tmpdir}&quot; will be replaced with the full path of a temporary directory.</p> <h3>Examples</h3>
<p>Aggressively git clean all datasets, running 5 parallel jobs::</p>
<p> <br/> % datalad foreach-dataset -r -J 5 git clean -dfx</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>COMMAND</dt> 
<dd>command for execution. A leading '--' can be used to disambiguate this command from the preceding options to DataLad. For --cmd-type exec or eval only a single command argument (Python code) is supported.  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>--cmd-type</b> {auto|external|exec|eval}</dt> 
<dd>type of the command. EXTERNAL: to be run in a child process using dataset's runner; 'exec': Python source code to execute using 'exec(), no value returned; 'eval': Python source code to evaluate using 'eval()', return value is placed into 'result' field. 'auto': If used via Python API, and `cmd` is a Python function, it will use 'eval', and otherwise would assume 'external'. Constraints: value must be one of ('auto', 'external', 'exec', 'eval') [Default: 'auto']</dd> 
<dt><b>-d</b> <i>DATASET</i>, <b>--dataset</b> <i>DATASET</i></dt> 
<dd>specify the dataset to operate on. If no dataset is given, an attempt is made to identify the dataset based on the input and/or the current working directory. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>--state</b> {present|absent|any}</dt> 
<dd>indicate which (sub)datasets to consider: either only locally present, absent, or any of those two kinds. Constraints: value must be one of ('present', 'absent', 'any') [Default: 'present']</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>if set, recurse into potential subdatasets.</dd> 
<dt><b>-R</b> LEVELS, <b>--recursion-limit</b> LEVELS</dt> 
<dd>limit recursion into subdatasets to the given number of levels. Constraints: value must be convertible to type 'int' or value must be NONE</dd> 
<dt><b>--contains</b> PATH</dt> 
<dd>limit to the subdatasets containing the given path. If a root path of a subdataset is given, the last considered dataset will be the subdataset itself. This option can be given multiple times, in which case datasets that contain any of the given paths will be considered. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--bottomup</b></dt> 
<dd>whether to report subdatasets in bottom-up order along each branch in the dataset tree, and not top-down.</dd> 
<dt><b>-s</b>, <b>--subdatasets-only</b></dt> 
<dd>whether to exclude top level dataset. It is implied if a non-empty CONTAINS is used.</dd> 
<dt><b>--output-streams</b> {capture|pass-through|relpath}, <b>--o-s</b> {capture|pass-through|relpath}</dt> 
<dd>ways to handle outputs. 'capture' and return outputs from 'cmd' in the record ('stdout', 'stderr'); 'pass-through' to the screen (and thus absent from returned record); prefix with 'relpath' captured output (similar to like grep does) and write to stdout and stderr. In 'relpath', relative path is relative to the top of the dataset if DATASET is specified, and if not - relative to current directory. Constraints: value must be one of ('capture', 'pass-through', 'relpath') [Default: 'pass-through']</dd> 
<dt><b>--chpwd</b> {ds|pwd}</dt> 
 
<dt><b>--safe-to-consume</b> {auto|all-subds-done|superds-done|always}</dt> 
<dd>Important only in the case of parallel (jobs greater than 1) execution. 'all-subds-done' instructs to not consider superdataset until command finished execution in all subdatasets (it is the value in case of 'auto' if traversal is bottomup). 'superds-done' instructs to not process subdatasets until command finished in the super-dataset (it is the value in case of 'auto' in traversal is not bottom up, which is the default). With 'always' there is no constraint on either to execute in sub or super dataset. Constraints: value must be one of ('auto', 'all-subds-done', 'superds-done', 'always') [Default: 'auto']</dd> 
<dt><b>-J</b> NJOBS, <b>--jobs</b> NJOBS</dt> 
<dd>how many parallel jobs (where possible) to use. &quot;auto&quot; corresponds to the number defined by 'datalad.runtime.max-annex-jobs' configuration item NOTE: This option can only parallelize input retrieval (get) and output recording (save). DataLad does NOT parallelize your scripts for you. Constraints: value must be convertible to type 'int' or value must be NONE or value must be one of ('auto',)</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
