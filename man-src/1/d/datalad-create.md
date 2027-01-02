---
title: "datalad-create(1)"
name: "datalad-create"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-create/"
description: "datalad create – create a new dataset from scratch."
---

<p><b>datalad create</b> - create a new dataset from scratch.</p> <h2>SYNOPSIS</h2>
<pre><code>datalad create [-h] [-f] [-D DESCRIPTION] [-d DATASET] [--no-annex] [--fake-dates] [-c PROC] [--version] [PATH] ...</code></pre><h2>DESCRIPTION</h2>
<p>This command initializes a new dataset at a given location, or the current directory. The new dataset can optionally be registered in an existing superdataset (the new dataset's path needs to be located within the superdataset for that, and the superdataset needs to be given explicitly via --dataset). It is recommended to provide a brief description to label the dataset's nature *and* location, e.g. &quot;Michael's music on black laptop&quot;. This helps humans to identify data locations in distributed scenarios. By default an identifier comprised of user and machine name, plus path will be generated.</p>
<p>This command only creates a new dataset, it does not add existing content to it, even if the target directory already contains additional files or directories.</p>
<p>Plain Git repositories can be created via --no-annex. However, the result will not be a full dataset, and, consequently, not all features are supported (e.g. a description).</p>
<p>To create a local version of a remote dataset use the `install` command instead.</p>
<dl> 
<dt>NOTE</dt> 
<dd>Power-user info: This command uses git init and git annex init to prepare the new dataset. Registering to a superdataset is performed via a git submodule add operation in the discovered superdataset.</dd>
</dl> <h3>Examples</h3>
<p>Create a dataset 'mydataset' in the current directory::</p>
<p> <br/> % datalad create mydataset</p>
<p>Apply the text2git procedure upon creation of a dataset::</p>
<p> <br/> % datalad create -c text2git mydataset</p>
<p>Create a subdataset in the root of an existing dataset::</p>
<p> <br/> % datalad create -d . mysubdataset</p>
<p>Create a dataset in an existing, non-empty directory::</p>
<p> <br/> % datalad create --force</p>
<p>Create a plain Git repository::</p>
<p> <br/> % datalad create --no-annex mydataset</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>PATH</dt> 
<dd>path where the dataset shall be created, directories will be created as necessary. If no location is provided, a dataset will be created in the location specified by --dataset (if given) or the current working directory. Either way the command will error if the target directory is not empty. Use --force to create a dataset in a non-empty directory. Constraints: value must be a string or Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt>INIT OPTIONS</dt> 
<dd>options to pass to git init. Any argument specified after the destination path of the repository will be passed to git-init as-is. Note that not all options will lead to viable results. For example '--bare' will not yield a repository where DataLad can adjust files in its working tree.  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>enforce creation of a dataset in a non-empty directory.</dd> 
<dt><b>-D</b> <i>DESCRIPTION</i>, <b>--description</b> <i>DESCRIPTION</i></dt> 
<dd>short description to use for a dataset location. Its primary purpose is to help humans to identify a dataset copy (e.g., &quot;mike's dataset on lab server&quot;). Note that when a dataset is published, this information becomes available on the remote side. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>-d</b> DATASET, <b>--dataset</b> DATASET</dt> 
<dd>specify the dataset to perform the create operation on. If a dataset is given along with PATH, a new subdataset will be created in it at the `path` provided to the create command. If a dataset is given but PATH is unspecified, a new dataset will be created at the location specified by this option. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>--no-annex</b></dt> 
<dd>if set, a plain Git repository will be created without any annex.</dd> 
<dt><b>--fake-dates</b></dt> 
<dd>Configure the repository to use fake dates. The date for a new commit will be set to one second later than the latest commit in the repository. This can be used to anonymize dates.</dd> 
<dt><b>-c</b> PROC, <b>--cfg-proc</b> PROC</dt> 
<dd>Run cfg_PROC procedure(s) (can be specified multiple times) on the created dataset. Use run-procedure --discover to get a list of available procedures, such as cfg_text2git.</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
