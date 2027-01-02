---
title: "datalad-drop(1)"
name: "datalad-drop"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-drop/"
description: "datalad drop – drop content of individual files or entire (sub)datasets"
---

<p><b>datalad drop</b> - drop content of individual files or entire (sub)datasets</p> <h2>SYNOPSIS</h2>
<pre><code>datalad drop [-h] [--what {filecontent|allkeys|datasets|all}] [--reckless {modification|availability|undead|kill}] [-d DATASET] [-r] [-R LEVELS] [-J NJOBS] [--nocheck] [--if-dirty IF_DIRTY] [--version] [PATH ...]</code></pre><h2>DESCRIPTION</h2>
<p>This command is the antagonist of 'get'. It can undo the retrieval of file content, and the installation of subdatasets.</p>
<p>Dropping is a safe-by-default operation. Before dropping any information, the command confirms the continued availability of file-content (see e.g., configuration 'annex.numcopies'), and the state of all dataset branches from at least one known dataset sibling. Moreover, prior removal of an entire dataset annex, that it is confirmed that it is no longer marked as existing in the network of dataset siblings.</p>
<p>Importantly, all checks regarding version history availability and local annex availability are performed using the current state of remote siblings as known to the local dataset. This is done for performance reasons and for resilience in case of absent network connectivity. To ensure decision making based on up-to-date information, it is advised to execute a dataset update before dropping dataset components.</p> <h3>Examples</h3>
<p>Drop single file content::</p>
<p> <br/> % datalad drop &lt;path/to/file&gt;</p>
<p>Drop all file content in the current dataset::</p>
<p> <br/> % datalad drop</p>
<p>Drop all file content in a dataset and all its subdatasets::</p>
<p> <br/> % datalad drop -d &lt;path/to/dataset&gt; -r</p>
<p>Disable check to ensure the configured minimum number of remote sources for dropped data::</p>
<p> <br/> % datalad drop &lt;path/to/content&gt; --reckless availability</p>
<p>Drop (uninstall) an entire dataset (will fail with subdatasets present)::</p>
<p> <br/> % datalad drop --what all</p>
<p>Kill a dataset recklessly with any existing subdatasets too(this will be fast, but will disable any and all safety checks)::</p>
<p> <br/> % datalad drop --what all, --reckless kill --recursive</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>PATH</dt> 
<dd>path of a dataset or dataset component to be dropped. Constraints: value must be a string or value must be NONE  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>--what</b> {filecontent|allkeys|datasets|all}</dt> 
<dd>select what type of items shall be dropped. With 'filecontent', only the file content (git-annex keys) of files in a dataset's worktree will be dropped. With 'allkeys', content of any version of any file in any branch (including, but not limited to the worktree) will be dropped. This effectively empties the annex of a local dataset. With 'datasets', only complete datasets will be dropped (implies 'allkeys' mode for each such dataset), but no filecontent will be dropped for any files in datasets that are not dropped entirely. With 'all', content for any matching file or dataset will be dropped entirely. Constraints: value must be one of ('filecontent', 'allkeys', 'datasets', 'all') [Default: 'filecontent']</dd> 
<dt><b>--reckless</b> {modification|availability|undead|kill}</dt> 
<dd>disable individual or all data safety measures that would normally prevent potentially irreversible data-loss. With 'modification', unsaved modifications in a dataset will not be detected. This improves performance at the cost of permitting potential loss of unsaved or untracked dataset components. With 'availability', detection of dataset/branch-states that are only available in the local dataset, and detection of an insufficient number of file-content copies will be disabled. Especially the latter is a potentially expensive check which might involve numerous network transactions. With 'undead', detection of whether a to-be-removed local annex is still known to exist in the network of dataset-clones is disabled. This could cause zombie-records of invalid file availability. With 'kill', all safety-checks are disabled. Constraints: value must be one of ('modification', 'availability', 'undead', 'kill')</dd> 
<dt><b>-d</b> DATASET, <b>--dataset</b> DATASET</dt> 
<dd>specify the dataset to perform drop from. If no dataset is given, the current working directory is used as operation context. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>if set, recurse into potential subdatasets.</dd> 
<dt><b>-R</b> LEVELS, <b>--recursion-limit</b> LEVELS</dt> 
<dd>limit recursion into subdatasets to the given number of levels. Constraints: value must be convertible to type 'int' or value must be NONE</dd> 
<dt><b>-J</b> NJOBS, <b>--jobs</b> NJOBS</dt> 
<dd>how many parallel jobs (where possible) to use. &quot;auto&quot; corresponds to the number defined by 'datalad.runtime.max-annex-jobs' configuration item. Constraints: value must be convertible to type 'int' or value must be NONE or value must be one of ('auto',)</dd> 
<dt><b>--nocheck</b></dt> 
<dd>DEPRECATED: use '--reckless availability'.</dd> 
<dt><b>--if-dirty</b> <i>IF_DIRTY</i></dt> 
<dd>DEPRECATED and IGNORED: use --reckless instead.</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
