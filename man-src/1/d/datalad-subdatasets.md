---
title: "datalad-subdatasets(1)"
name: "datalad-subdatasets"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-subdatasets/"
description: "datalad subdatasets – report subdatasets and their properties."
---

<p><b>datalad subdatasets</b> - report subdatasets and their properties.</p> <h2>SYNOPSIS</h2>
<pre><code>datalad subdatasets [-h] [-d DATASET] [--state {present|absent|any}] [--fulfilled FULFILLED] [-r] [-R LEVELS] [--contains PATH] [--bottomup] [--set-property NAME VALUE] [--delete-property NAME] [--version] [PATH ...]</code></pre><h2>DESCRIPTION</h2>
<p>The following properties are reported (if possible) for each matching subdataset record.</p>
<p>&quot;name&quot; <br/> Name of the subdataset in the parent (often identical with the <br/> relative path in the parent dataset)</p>
<p>&quot;path&quot; <br/> Absolute path to the subdataset</p>
<p>&quot;parentds&quot; <br/> Absolute path to the parent dataset</p>
<p>&quot;gitshasum&quot; <br/> SHA1 of the subdataset commit recorded in the parent dataset</p>
<p>&quot;state&quot; <br/> Condition of the subdataset: 'absent', 'present'</p>
<p>&quot;gitmodule_url&quot; <br/> URL of the subdataset recorded in the parent</p>
<p>&quot;gitmodule_name&quot; <br/> Name of the subdataset recorded in the parent</p>
<p>&quot;gitmodule_&lt;label&gt;&quot; <br/> Any additional configuration property on record.</p>
<p>Performance note: Property modification, requesting BOTTOMUP reporting order, or a particular numerical `recursion_limit` implies an internal switch to an alternative query implementation for recursive query that is more flexible, but also notably slower (performs one call to Git per dataset versus a single call for all combined).</p>
<p>The following properties for subdatasets are recognized by DataLad (without the 'gitmodule_' prefix that is used in the query results):</p>
<p>&quot;datalad-recursiveinstall&quot; <br/> If set to 'skip', the respective subdataset is skipped when DataLad <br/> is recursively installing its superdataset. However, the subdataset <br/> remains installable when explicitly requested, and no other features <br/> are impaired.</p>
<p>&quot;datalad-url&quot; <br/> If a subdataset was originally established by cloning, 'datalad-url' <br/> records the URL that was used to do so. This might be different from <br/> 'url' if the URL contains datalad specific pieces like any URL of the <br/> form &quot;ria+&lt;some protocol&gt;...&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt>PATH</dt> 
<dd>path/name to query for subdatasets. Defaults to the current directory. Constraints: value must be a string or value must be NONE  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-d</b> <i>DATASET</i>, <b>--dataset</b> <i>DATASET</i></dt> 
<dd>specify the dataset to query. If no dataset is given, an attempt is made to identify the dataset based on the input and/or the current working directory. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>--state</b> {present|absent|any}</dt> 
<dd>indicate which (sub)datasets to consider: either only locally present, absent, or any of those two kinds. Constraints: value must be one of ('present', 'absent', 'any') [Default: 'any']</dd> 
<dt><b>--fulfilled</b> <i>FULFILLED</i></dt> 
<dd>DEPRECATED: use --state instead. If given, must be a boolean flag indicating whether to consider either only locally present or absent datasets. By default all subdatasets are considered regardless of their status. Constraints: value must be convertible to type bool or value must be NONE [Default: None(DEPRECATED)]</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>if set, recurse into potential subdatasets.</dd> 
<dt><b>-R</b> LEVELS, <b>--recursion-limit</b> LEVELS</dt> 
<dd>limit recursion into subdatasets to the given number of levels. Constraints: value must be convertible to type 'int' or value must be NONE</dd> 
<dt><b>--contains</b> PATH</dt> 
<dd>limit to the subdatasets containing the given path. If a root path of a subdataset is given, the last considered dataset will be the subdataset itself. This option can be given multiple times, in which case datasets that contain any of the given paths will be considered. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--bottomup</b></dt> 
<dd>whether to report subdatasets in bottom-up order along each branch in the dataset tree, and not top-down.</dd> 
<dt><b>--set-property</b> NAME VALUE</dt> 
<dd>Name and value of one or more subdataset properties to be set in the parent dataset's .gitmodules file. The property name is case-insensitive, must start with a letter, and consist only of alphanumeric characters. The value can be a Python format() template string wrapped in '&lt;&gt;' (e.g. '&lt;{gitmodule_name}&gt;'). Supported keywords are any item reported in the result properties of this command, plus 'refds_relpath' and 'refds_relname': the relative path of a subdataset with respect to the base dataset of the command call, and, in the latter case, the same string with all directory separators replaced by dashes. This option can be given multiple times. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--delete-property</b> NAME</dt> 
<dd>Name of one or more subdataset properties to be removed from the parent dataset's .gitmodules file. This option can be given multiple times. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
