---
title: "datalad-save(1)"
name: "datalad-save"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-save/"
description: "datalad save – save the current state of a dataset"
---

<p><b>datalad save</b> - save the current state of a dataset</p> <h2>SYNOPSIS</h2>
<pre><code>datalad save [-h] [-m MESSAGE] [-d DATASET] [-t ID] [-r] [-R LEVELS] [-u] [-F MESSAGE_FILE] [--to-git] [-J NJOBS] [--amend] [--version] [PATH ...]</code></pre><h2>DESCRIPTION</h2>
<p>Saving the state of a dataset records changes that have been made to it. This change record is annotated with a user-provided description. Optionally, an additional tag, such as a version, can be assigned to the saved state. Such tag enables straightforward retrieval of past versions at a later point in time.</p>
<dl> 
<dt>NOTE</dt> 
<dd>Before Git v2.22, any Git repository without an initial commit located inside a Dataset is ignored, and content underneath it will be saved to the respective superdataset. DataLad datasets always have an initial commit, hence are not affected by this behavior.</dd>
</dl> <h3>Examples</h3>
<p>Save any content underneath the current directory, without altering any potential subdataset::</p>
<p> <br/> % datalad save .</p>
<p>Save specific content in the dataset::</p>
<p> <br/> % datalad save myfile.txt</p>
<p>Attach a commit message to save::</p>
<p> <br/> % datalad save -m 'add file' myfile.txt</p>
<p>Save any content underneath the current directory, and recurse into any potential subdatasets::</p>
<p> <br/> % datalad save . -r</p>
<p>Save any modification of known dataset content in the current directory, but leave untracked files (e.g. temporary files) untouched::</p>
<p> <br/> % datalad save -u .</p>
<p>Tag the most recent saved state of a dataset::</p>
<p> <br/> % datalad save --version-tag 'bestyet'</p>
<p>Save a specific change but integrate into last commit keeping the already recorded commit message::</p>
<p> <br/> % datalad save myfile.txt --amend</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>PATH</dt> 
<dd>path/name of the dataset component to save. If given, only changes made to those components are recorded in the new state. Constraints: value must be a string or value must be NONE  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-m</b> MESSAGE, <b>--message</b> MESSAGE</dt> 
<dd>a description of the state or the changes made to a dataset. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>-d</b> <i>DATASET</i>, <b>--dataset</b> <i>DATASET</i></dt> 
<dd>&quot;specify the dataset to save. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>-t</b> ID, <b>--version-tag</b> ID</dt> 
<dd>an additional marker for that state. Every dataset that is touched will receive the tag. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>if set, recurse into potential subdatasets.</dd> 
<dt><b>-R</b> LEVELS, <b>--recursion-limit</b> LEVELS</dt> 
<dd>limit recursion into subdatasets to the given number of levels. Constraints: value must be convertible to type 'int' or value must be NONE</dd> 
<dt><b>-u</b>, <b>--updated</b></dt> 
<dd>if given, only saves previously tracked paths.</dd> 
<dt><b>-F</b> <i>MESSAGE_FILE</i>, <b>--message-file</b> <i>MESSAGE_FILE</i></dt> 
<dd>take the commit message from this file. This flag is mutually exclusive with -m. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--to-git</b></dt> 
<dd>flag whether to add data directly to Git, instead of tracking data identity only. Use with caution, there is no guarantee that a file put directly into Git like this will not be annexed in a subsequent save operation. If not specified, it will be up to git-annex to decide how a file is tracked, based on a dataset's configuration to track particular paths, file types, or file sizes with either Git or git-annex. (see https://git-annex.branchable.com/tips/largefiles).</dd> 
<dt><b>-J</b> NJOBS, <b>--jobs</b> NJOBS</dt> 
<dd>how many parallel jobs (where possible) to use. &quot;auto&quot; corresponds to the number defined by 'datalad.runtime.max-annex-jobs' configuration item NOTE: This option can only parallelize input retrieval (get) and output recording (save). DataLad does NOT parallelize your scripts for you. Constraints: value must be convertible to type 'int' or value must be NONE or value must be one of ('auto',)</dd> 
<dt><b>--amend</b></dt> 
<dd>if set, changes are not recorded in a new, separate commit, but are integrated with the changeset of the previous commit, and both together are recorded by replacing that previous commit. This is mutually exclusive with recursive operation.</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
