---
title: "datalad-remove(1)"
name: "datalad-remove"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-remove/"
description: "datalad remove – remove components from datasets"
---

<p><b>datalad remove</b> - remove components from datasets</p> <h2>SYNOPSIS</h2>
<pre><code>datalad remove [-h] [-d DATASET] [--drop {datasets|all}] [--reckless {modification|availability|undead|kill}] [-m MESSAGE] [-J NJOBS] [--recursive] [--nocheck] [--nosave] [--if-dirty IF_DIRTY] [--version] [PATH ...]</code></pre><h2>DESCRIPTION</h2>
<p>Removing &quot;unlinks&quot; a dataset component, such as a file or subdataset, from a dataset. Such a removal advances the state of a dataset, just like adding new content. A remove operation can be undone, by restoring a previous dataset state, but might require re-obtaining file content and subdatasets from remote locations.</p>
<p>This command relies on the 'drop' command for safe operation. By default, only file content from datasets which will be uninstalled as part of a removal will be dropped. Otherwise file content is retained, such that restoring a previous version also immediately restores file content access, just as it is the case for files directly committed to Git. This default behavior can be changed to always drop content prior removal, for cases where a minimal storage footprint for local datasets installations is desirable.</p>
<p>Removing a dataset component is always a recursive operation. Removing a directory, removes all content underneath the directory too. If subdatasets are located under a to-be-removed path, they will be uninstalled entirely, and all their content dropped. If any subdataset can not be uninstalled safely, the remove operation will fail and halt.</p>
<p>Changed in version 0.16 <br/> More in-depth and comprehensive safety-checks are now performed by <br/> default. <br/> The ``--if-dirty`` argument is ignored, will be removed in <br/> a future release, and can be removed for a safe-by-default behavior. For <br/> other cases consider the ``--reckless`` argument. <br/> The ``--save`` argument is ignored and will be removed in a future <br/> release, a dataset modification is now always saved. Consider save's <br/> ``--amend`` argument for post-remove fix-ups. <br/> The ``--recursive`` argument is ignored, and will be removed <br/> in a future release. Removal operations are always recursive, and the <br/> parameter can be stripped from calls for a safe-by-default behavior.</p>
<p>Deprecated in version 0.16 <br/> The ``--check`` argument will be removed in a future release. <br/> It needs to be replaced with ``--reckless``.</p> <h3>Examples</h3>
<p>Permanently remove a subdataset (and all further subdatasets contained in it) from a dataset::</p>
<p> <br/> % datalad remove -d &lt;path/to/dataset&gt; &lt;path/to/subds&gt;</p>
<p>Permanently remove a superdataset (with all subdatasets) from the filesystem::</p>
<p> <br/> % datalad remove -d &lt;path/to/dataset&gt;</p>
<p>DANGER-ZONE: Fast wipe-out a dataset and all its subdataset, bypassing all safety checks::</p>
<p> <br/> % datalad remove -d &lt;path/to/dataset&gt; --reckless kill</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>PATH</dt> 
<dd>path of a dataset or dataset component to be removed. Constraints: value must be a string or value must be NONE  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-d</b> DATASET, <b>--dataset</b> DATASET</dt> 
<dd>specify the dataset to perform remove from. If no dataset is given, the current working directory is used as operation context. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>--drop</b> {datasets|all}</dt> 
<dd>which dataset components to drop prior removal. This parameter is passed on to the underlying drop operation as its 'what' argument. Constraints: value must be one of ('datasets', 'all') [Default: 'datasets']</dd> 
<dt><b>--reckless</b> {modification|availability|undead|kill}</dt> 
<dd>disable individual or all data safety measures that would normally prevent potentially irreversible data-loss. With 'modification', unsaved modifications in a dataset will not be detected. This improves performance at the cost of permitting potential loss of unsaved or untracked dataset components. With 'availability', detection of dataset/branch-states that are only available in the local dataset, and detection of an insufficient number of file-content copies will be disabled. Especially the latter is a potentially expensive check which might involve numerous network transactions. With 'undead', detection of whether a to-be-removed local annex is still known to exist in the network of dataset-clones is disabled. This could cause zombie-records of invalid file availability. With 'kill', all safety-checks are disabled. Constraints: value must be one of ('modification', 'availability', 'undead', 'kill')</dd> 
<dt><b>-m</b> MESSAGE, <b>--message</b> MESSAGE</dt> 
<dd>a description of the state or the changes made to a dataset. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>-J</b> NJOBS, <b>--jobs</b> NJOBS</dt> 
<dd>how many parallel jobs (where possible) to use. &quot;auto&quot; corresponds to the number defined by 'datalad.runtime.max-annex-jobs' configuration item. Constraints: value must be convertible to type 'int' or value must be NONE or value must be one of ('auto',)</dd> 
<dt><b>--recursive</b>, <b>-r</b></dt> 
<dd>DEPRECATED and IGNORED: removal is always a recursive operation.</dd> 
<dt><b>--nocheck</b></dt> 
<dd>DEPRECATED: use '--reckless availability'.</dd> 
<dt><b>--nosave</b></dt> 
<dd>DEPRECATED and IGNORED; use `save --amend` instead.</dd> 
<dt><b>--if-dirty</b> <i>IF_DIRTY</i></dt> 
<dd>DEPRECATED and IGNORED: use --reckless instead.</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
