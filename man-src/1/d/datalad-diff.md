---
title: "datalad-diff(1)"
name: "datalad-diff"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-diff/"
description: "datalad diff – report differences between two states of a dataset (hierarchy)"
---

<p><b>datalad diff</b> - report differences between two states of a dataset (hierarchy)</p> <h2>SYNOPSIS</h2>
<pre><code>datalad diff [-h] [-f REVISION] [-t REVISION] [-d DATASET] [--annex [{basic|availability|all}]] [--untracked {no|normal|all}] [-r] [-R LEVELS] [--version] [PATH ...]</code></pre><h2>DESCRIPTION</h2>
<p>The two to-be-compared states are given via the --from and --to options. These state identifiers are evaluated in the context of the (specified or detected) dataset. In the case of a recursive report on a dataset hierarchy, corresponding state pairs for any subdataset are determined from the subdataset record in the respective superdataset. Only changes recorded in a subdataset between these two states are reported, and so on.</p>
<p>Any paths given as additional arguments will be used to constrain the difference report. As with Git's diff, it will not result in an error when a path is specified that does not exist on the filesystem.</p>
<p>Reports are very similar to those of the STATUS command, with the distinguished content types and states being identical.</p> <h3>Examples</h3>
<p>Show unsaved changes in a dataset::</p>
<p> <br/> % datalad diff</p>
<p>Compare a previous dataset state identified by shasum against current worktree::</p>
<p> <br/> % datalad diff --from &lt;SHASUM&gt;</p>
<p>Compare two branches against each other::</p>
<p> <br/> % datalad diff --from branch1 --to branch2</p>
<p>Show unsaved changes in the dataset and potential subdatasets::</p>
<p> <br/> % datalad diff -r</p>
<p>Show unsaved changes made to a particular file::</p>
<p> <br/> % datalad diff &lt;path/to/file&gt;</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>PATH</dt> 
<dd>path to constrain the report to. Constraints: value must be a string or value must be NONE  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-f</b> REVISION, <b>--from</b> REVISION</dt> 
<dd>original state to compare to, as given by any identifier that Git understands. Constraints: value must be a string [Default: 'HEAD']</dd> 
<dt><b>-t</b> REVISION, <b>--to</b> REVISION</dt> 
<dd>state to compare against the original state, as given by any identifier that Git understands. If none is specified, the state of the working tree will be compared. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>-d</b> <i>DATASET</i>, <b>--dataset</b> <i>DATASET</i></dt> 
<dd>specify the dataset to query. If no dataset is given, an attempt is made to identify the dataset based on the current working directory. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>--annex</b> [{basic|availability|all}]</dt> 
<dd>Switch whether to include information on the annex content of individual files in the status report, such as recorded file size. By default no annex information is reported (faster). Three report modes are available: basic information like file size and key name ('basic'); additionally test whether file content is present in the local annex ('availability'; requires one or two additional file system stat calls, but does not call git-annex), this will add the result properties 'has_content' (boolean flag) and 'objloc' (absolute path to an existing annex object file); or 'all' which will report all available information (presently identical to 'availability'). The 'basic' mode will be assumed when this option is given, but no mode is specified. Constraints: value must be one of ('basic', 'availability', 'all')</dd> 
<dt><b>--untracked</b> {no|normal|all}</dt> 
<dd>If and how untracked content is reported when comparing a revision to the state of the working tree. 'no': no untracked content is reported; 'normal': untracked files and entire untracked directories are reported as such; 'all': report individual files even in fully untracked directories. Constraints: value must be one of ('no', 'normal', 'all') [Default: 'normal']</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>if set, recurse into potential subdatasets.</dd> 
<dt><b>-R</b> LEVELS, <b>--recursion-limit</b> LEVELS</dt> 
<dd>limit recursion into subdatasets to the given number of levels. Constraints: value must be convertible to type 'int' or value must be NONE</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
