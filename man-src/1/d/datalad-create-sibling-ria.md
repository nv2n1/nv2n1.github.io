---
title: "datalad-create-sibling-ria(1)"
name: "datalad-create-sibling-ria"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-create-sibling-ria/"
description: "datalad create-sibling-ria – creates a sibling to a dataset in a RIA store"
---

<p><b>datalad create-sibling-ria</b> - creates a sibling to a dataset in a RIA store</p> <h2>SYNOPSIS</h2>
<pre><code>datalad create-sibling-ria [-h] -s NAME [-d DATASET] [--storage-name NAME] [--alias ALIAS] [--post-update-hook] [--shared {false|true|umask|group|all|world|everybody|0xxx}] [--group GROUP] [--storage-sibling MODE] [--existing MODE] [--new-store-ok] [--trust-level TRUST-LEVEL] [-r] [-R LEVELS] [--no-storage-sibling] [--push-url ria+&lt;ssh|file&gt;://&lt;host&gt;[/path]] [--version] ria+&lt;ssh|file|http(s)&gt;://&lt;host&gt;[/path]</code></pre><h2>DESCRIPTION</h2>
<p>Communication with a dataset in a RIA store is implemented via two siblings. A regular Git remote (repository sibling) and a git-annex special remote for data transfer (storage sibling) -- with the former having a publication dependency on the latter. By default, the name of the storage sibling is derived from the repository sibling's name by appending &quot;-storage&quot;.</p>
<p>The store's base path is expected to not exist, be an empty directory, or a valid RIA store.</p>
<p>Notes -----</p> <h3>*RIA URL format*</h3>
<p>Interactions with new or existing RIA stores require RIA URLs to identify the store or specific datasets inside of it.</p>
<p>The general structure of a RIA URL pointing to a store takes the form ``ria+[scheme]://&lt;storelocation&gt;`` (e.g., ``ria+ssh://[user@]hostname:/absolute/path/to/ria-store``, or ``ria+file:///absolute/path/to/ria-store``)</p>
<p>The general structure of a RIA URL pointing to a dataset in a store (for example for cloning) takes a similar form, but appends either the datasets UUID or a &quot;~&quot; symbol followed by the dataset's alias name: ``ria+[scheme]://&lt;storelocation&gt;#&lt;dataset-UUID&gt;`` or ``ria+[scheme]://&lt;storelocation&gt;#~&lt;aliasname&gt;``. In addition, specific version identifiers can be appended to the URL with an additional &quot;@&quot; symbol: ``ria+[scheme]://&lt;storelocation&gt;#&lt;dataset-UUID&gt;@&lt;dataset-version&gt;``, where ``dataset-version`` refers to a branch or tag.</p> <h3>*RIA store layout*</h3>
<p>A RIA store is a directory tree with a dedicated subdirectory for each dataset in the store. The subdirectory name is constructed from the DataLad dataset ID, e.g. ``124/68afe-59ec-11ea-93d7-f0d5bf7b5561``, where the first three characters of the ID are used for an intermediate subdirectory in order to mitigate files system limitations for stores containing a large number of datasets.</p>
<p>By default, a dataset in a RIA store consists of two components: A Git repository (for all dataset contents stored in Git) and a storage sibling (for dataset content stored in git-annex).</p>
<p>It is possible to selectively disable either component using ``storage-sibling 'off'`` or ``storage-sibling 'only'``, respectively. If neither component is disabled, a dataset's subdirectory layout in a RIA store contains a standard bare Git repository and an ``annex/`` subdirectory inside of it. The latter holds a Git-annex object store and comprises the storage sibling. Disabling the standard git-remote (``storage-sibling='only'``) will result in not having the bare git repository, disabling the storage sibling (``storage-sibling='off'``) will result in not having the ``annex/`` subdirectory.</p>
<p>Optionally, there can be a further subdirectory ``archives`` with (compressed) 7z archives of annex objects. The storage remote is able to pull annex objects from these archives, if it cannot find in the regular annex object store. This feature can be useful for storing large collections of rarely changing data on systems that limit the number of files that can be stored.</p>
<p>Each dataset directory also contains a ``ria-layout-version`` file that identifies the data organization (as, for example, described above).</p>
<p>Lastly, there is a global ``ria-layout-version`` file at the store's base path that identifies where dataset subdirectories themselves are located. At present, this file must contain a single line stating the version (currently &quot;1&quot;). This line MUST end with a newline character.</p>
<p>It is possible to define an alias for an individual dataset in a store by placing a symlink to the dataset location into an ``alias/`` directory in the root of the store. This enables dataset access via URLs of format: ``ria+&lt;protocol&gt;://&lt;storelocation&gt;#~&lt;aliasname&gt;``.</p>
<p>Compared to standard git-annex object stores, the ``annex/`` subdirectories used as storage siblings follow a different layout naming scheme ('dirhashmixed' instead of 'dirhashlower'). This is mostly noted as a technical detail, but also serves to remind git-annex powerusers to refrain from running git-annex commands directly in-store as it can cause severe damage due to the layout difference. Interactions should be handled via the ORA special remote instead.</p> <h3>*Error logging*</h3>
<p>To enable error logging at the remote end, append a pipe symbol and an &quot;l&quot; to the version number in ria-layout-version (like so: ``1|l0`).</p>
<p>Error logging will create files in an &quot;error_log&quot; directory whenever the git-annex special remote (storage sibling) raises an exception, storing the Python traceback of it. The logfiles are named according to the scheme ``&lt;dataset id&gt;.&lt;annex uuid of the remote&gt;.log`` showing &quot;who&quot; ran into this issue with which dataset. Because logging can potentially leak personal data (like local file paths for example), it can be disabled client-side by setting the configuration variable ``annex.ora-remote.&lt;storage-sibling-name&gt;.ignore-remote-config``.</p> <h2>OPTIONS</h2>
<dl> 
<dt>ria+&lt;ssh|file|http(s)&gt;://&lt;host&gt;[/path]</dt> 
<dd>URL identifying the target RIA store and access protocol. If ``--push-url`` is given in addition, this is used for read access only. Otherwise it will be used for write access too and to create the repository sibling in the RIA store. Note, that HTTP(S) currently is valid for consumption only thus requiring to provide ``--push-url``. Constraints: value must be a string or value must be NONE  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-s</b> NAME, <b>--name</b> NAME</dt> 
<dd>Name of the sibling. With RECURSIVE, the same name will be used to label all the subdatasets' siblings. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>-d</b> <i>DATASET</i>, <b>--dataset</b> <i>DATASET</i></dt> 
<dd>specify the dataset to process. If no dataset is given, an attempt is made to identify the dataset based on the current working directory. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>--storage-name</b> NAME</dt> 
<dd>Name of the storage sibling (git-annex special remote). Must not be identical to the sibling name. If not specified, defaults to the sibling name plus '-storage' suffix. If only a storage sibling is created, this setting is ignored, and the primary sibling name is used. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--alias</b> ALIAS</dt> 
<dd>Alias for the dataset in the RIA store. Add the necessary symlink so that this dataset can be cloned from the RIA store using the given ALIAS instead of its ID. With `recursive=True`, only the top dataset will be aliased. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--post-update-hook</b></dt> 
<dd>Enable Git's default post-update-hook for the created sibling. This is useful when the sibling is made accessible via a &quot;dumb server&quot; that requires running 'git update-server-info' to let Git interact properly with it.</dd> 
<dt><b>--shared</b> {false|true|umask|group|all|world|everybody|0xxx}</dt> 
<dd>If given, configures the permissions in the RIA store for multi-users access. Possible values for this option are identical to those of `git init --shared` and are described in its documentation. Constraints: value must be a string or value must be convertible to type bool or value must be NONE</dd> 
<dt><b>--group</b> GROUP</dt> 
<dd>Filesystem group for the repository. Specifying the group is crucial when --shared=group. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--storage-sibling</b> MODE</dt> 
<dd>By default, an ORA storage sibling and a Git repository sibling are created (on). Alternatively, creation of the storage sibling can be disabled (off), or a storage sibling created only and no Git sibling (only). In the latter mode, no Git installation is required on the target host. Constraints: value must be one of ('only',) or value must be convertible to type bool or value must be NONE [Default: True]</dd> 
<dt><b>--existing</b> MODE</dt> 
<dd>Action to perform, if a (storage) sibling is already configured under the given name and/or a target already exists. In this case, a dataset can be skipped ('skip'), an existing target repository be forcefully re-initialized, and the sibling (re-)configured ('reconfigure'), or the command be instructed to fail ('error'). Constraints: value must be one of ('skip', 'error', 'reconfigure') [Default: 'error']</dd> 
<dt><b>--new-store-ok</b></dt> 
<dd>When set, a new store will be created, if necessary. Otherwise, a sibling will only be created if the url points to an existing RIA store.</dd> 
<dt><b>--trust-level</b> TRUST-LEVEL</dt> 
<dd>specify a trust level for the storage sibling. If not specified, the default git-annex trust level is used. 'trust' should be used with care (see the git-annex-trust man page). Constraints: value must be one of ('trust', 'semitrust', 'untrust')</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>if set, recurse into potential subdatasets.</dd> 
<dt><b>-R</b> LEVELS, <b>--recursion-limit</b> LEVELS</dt> 
<dd>limit recursion into subdatasets to the given number of levels. Constraints: value must be convertible to type 'int' or value must be NONE</dd> 
<dt><b>--no-storage-sibling</b></dt> 
<dd>This option is deprecated. Use '--storage-sibling off' instead.</dd> 
<dt><b>--push-url</b> ria+&lt;ssh|file&gt;://&lt;host&gt;[/path]</dt> 
<dd>URL identifying the target RIA store and access protocol for write access to the storage sibling. If given this will also be used for creation of the repository sibling in the RIA store. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
