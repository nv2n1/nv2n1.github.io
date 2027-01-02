---
title: "datalad-siblings(1)"
name: "datalad-siblings"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-siblings/"
description: "datalad siblings – manage sibling configuration"
---

<p><b>datalad siblings</b> - manage sibling configuration</p> <h2>SYNOPSIS</h2>
<pre><code>datalad siblings [-h] [-d DATASET] [-s NAME] [--url [URL]] [--pushurl PUSHURL] [-D DESCRIPTION] [--fetch] [--as-common-datasrc NAME] [--publish-depends SIBLINGNAME] [--publish-by-default REFSPEC] [--annex-wanted EXPR] [--annex-required EXPR] [--annex-group EXPR] [--annex-groupwanted EXPR] [--inherit] [--no-annex-info] [-r] [-R LEVELS] [--version] [{query|add|remove|configure|enable}]</code></pre><h2>DESCRIPTION</h2>
<p>This command offers four different actions: 'query', 'add', 'remove', information about (all) known siblings. 'add' and 'configure' are highly similar actions, the only difference being that adding a sibling with a name that is already registered will fail, whereas re-configuring a (different) sibling under a known name will not be considered an error. 'enable' can be used to complete access configuration for non-Git sibling (aka git-annex special remotes). Lastly, the 'remove' action allows for the removal (or de-configuration) of a registered sibling.</p>
<p>For each sibling (added, configured, or queried) all known sibling properties are reported. This includes:</p>
<p>&quot;name&quot; <br/> Name of the sibling</p>
<p>&quot;path&quot; <br/> Absolute path of the dataset</p>
<p>&quot;url&quot; <br/> For regular siblings at minimum a &quot;fetch&quot; URL, possibly also a <br/> &quot;pushurl&quot;</p>
<p>Additionally, any further configuration will also be reported using a key that matches that in the Git configuration.</p>
<p>By default, sibling information is rendered as one line per sibling following this scheme::</p>
<p>&lt;dataset_path&gt;: &lt;sibling_name&gt;(&lt;+|-&gt;) [&lt;access_specification]</p>
<p>where the `+` and `-` labels indicate the presence or absence of a remote data annex at a particular remote, and ACCESS_SPECIFICATION contains either a URL and/or a type label for the sibling.</p> <h2>OPTIONS</h2>
<dl> 
<dt>{query|add|remove|configure|enable}</dt> 
<dd>command action selection (see general documentation). Constraints: value must be one of ('query', 'add', 'remove', 'configure', 'enable') [Default: 'query']  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-d</b> <i>DATASET</i>, <b>--dataset</b> <i>DATASET</i></dt> 
<dd>specify the dataset to configure. If no dataset is given, an attempt is made to identify the dataset based on the input and/or the current working directory. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>-s</b> NAME, <b>--name</b> NAME</dt> 
<dd>name of the sibling. For addition with path &quot;URLs&quot; and sibling removal this option is mandatory, otherwise the hostname part of a given URL is used as a default. This option can be used to limit 'query' to a specific sibling. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--url</b> [<i>URL</i>]</dt> 
<dd>the URL of or path to the dataset sibling named by NAME. For recursive operation it is required that a template string for building subdataset sibling URLs is given. List of currently available placeholders: %NAME the name of the dataset, where slashes are replaced by dashes. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--pushurl</b> <i>PUSHURL</i></dt> 
<dd>in case the URL cannot be used to publish to the dataset sibling, this option specifies a URL to be used instead. If no `url` is given, PUSHURL serves as `url` as well. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>-D</b> <i>DESCRIPTION</i>, <b>--description</b> <i>DESCRIPTION</i></dt> 
<dd>short description to use for a dataset location. Its primary purpose is to help humans to identify a dataset copy (e.g., &quot;mike's dataset on lab server&quot;). Note that when a dataset is published, this information becomes available on the remote side. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--fetch</b></dt> 
<dd>fetch the sibling after configuration.</dd> 
<dt><b>--as-common-datasrc</b> NAME</dt> 
<dd>configure a sibling as a common data source of the dataset that can be automatically used by all consumers of the dataset. The sibling must be a regular Git remote with a configured HTTP(S) URL.</dd> 
<dt><b>--publish-depends</b> SIBLINGNAME</dt> 
<dd>add a dependency such that the given existing sibling is always published prior to the new sibling. This equals setting a configuration item 'remote.SIBLINGNAME.datalad-publish-depends'. This option can be given more than once to configure multiple dependencies. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--publish-by-default</b> REFSPEC</dt> 
<dd>add a refspec to be published to this sibling by default if nothing specified. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--annex-wanted</b> EXPR</dt> 
<dd>expression to specify 'wanted' content for the repository/sibling. See https://git-annex.branchable.com/git-annex-wanted/ for more information. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--annex-required</b> EXPR</dt> 
<dd>expression to specify 'required' content for the repository/sibling. See https://git-annex.branchable.com/git-annex-required/ for more information. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--annex-group</b> EXPR</dt> 
<dd>expression to specify a group for the repository. See https://git-annex.branchable.com/git-annex-group/ for more information. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--annex-groupwanted</b> EXPR</dt> 
<dd>expression for the groupwanted. Makes sense only if --annex-wanted=&quot;groupwanted&quot; and annex-group is given too. See https://git-annex.branchable.com/git-annex-groupwanted/ for more information. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--inherit</b></dt> 
<dd>if sibling is missing, inherit settings (git config, git annex wanted/group/groupwanted) from its super-dataset.</dd> 
<dt><b>--no-annex-info</b></dt> 
<dd>Whether to query all information about the annex configurations of siblings. Can be disabled if speed is a concern.</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>if set, recurse into potential subdatasets.</dd> 
<dt><b>-R</b> LEVELS, <b>--recursion-limit</b> LEVELS</dt> 
<dd>limit recursion into subdatasets to the given number of levels. Constraints: value must be convertible to type 'int' or value must be NONE</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
