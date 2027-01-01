---
title: "git-annex-metadata(1)"
name: "git-annex-metadata"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-metadata/"
description: "git-annex-metadata – sets or gets metadata of a file"
---

<p>git-annex-metadata – sets or gets metadata of a file</p> <h2>SYNOPSIS</h2>
<pre><code>git annex metadata [path ...]</code></pre><h2>DESCRIPTION</h2>
<p>The content of an annexed file can have any number of metadata fields attached to it to describe it. Each metadata field can in turn have any number of values.</p>
<p>This command can be used to set metadata, or show the currently set metadata.</p>
<p>When run without any -s or -t parameters, displays the current metadata.</p>
<p>Each metadata field has its own &quot;field-lastchanged&quot; metadata, which contains the date the field was last changed. Unlike other metadata, this cannot be directly modified by this command. It is updated automatically.</p>
<p>Note that the metadata is attached to git-annex key corresponding to the content of a file, not to a particular filename on a particular git branch. All files with the same key share the same metadata, which is stored in the git-annex branch. If a file is modified, the metadata of the previous version will be copied to the new key when git-annex adds the modified file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-g field</b> / <b>--get field</b></dt> 
 
 
<dd>Get the value(s) of a single field.</dd> 
 
<dd>The values will be output one per line, with no other output, so this is suitable for use in a script.</dd> 
<dt><b>-s field=value</b> / <b>--set field=value</b></dt> 
<dd>Set a field's value, removing any old values.</dd> 
<dt><b>-s field+=value</b> / <b>--set field+=value</b></dt> 
<dd>Add an additional value, preserving any old values.</dd> 
<dt><b>-s field?=value</b> / <b>--set field?=value</b></dt> 
<dd>Set a value, but only if the field does not already have a value set.</dd> 
<dt><b>-s field-=value</b> / <b>--set field-=value</b></dt> 
<dd>Remove a value from a field, leaving any other values that the field has set.</dd> 
<dt><b>-r field</b> / <b>--remove field</b></dt> 
<dd>Remove all current values of the field.</dd> 
<dt><b>-t tag</b> / <b>--tag tag</b></dt> 
<dd>Set a tag. Note that a tag is just a value of the &quot;tag&quot; field.</dd> 
<dt><b>-u tag</b> / <b>--unset tag</b></dt> 
<dd>Unset a tag.</dd> 
<dt><b>--remove-all</b></dt> 
<dd>Remove all metadata from the specified files.</dd> 
 
<dd>When a file is modified and the new version added, git-annex will copy over the metadata from the old version of the file. In situations where you don't want that copied metadata, you can use this option to remove it.</dd> 
<dt><b>--force</b></dt> 
<dd>By default, <b>git annex metadata</b> refuses to recursively set metadata throughout the files in a directory. This option enables such recursive setting.</dd> 
<dt>matching options</dt> 
<dd>The git-annex-matching-options(1) can be used to control what to act on.</dd> 
<dt><b>--all</b> <b>-A</b></dt> 
<dd>Specify instead of a file to get/set metadata on all known keys.</dd> 
<dt><b>--branch=ref</b></dt> 
<dd>Specify instead of a file to get/set metadata on all files in the specified branch or treeish.</dd> 
<dt><b>--unused</b></dt> 
<dd>Specify instead of a file to get/set metadata on files found by last run of git-annex unused.</dd> 
<dt><b>--key=keyname</b></dt> 
<dd>Specify instead of a file to get/set metadata of the specified key.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output (and input). Each line is a JSON object.</dd> 
 
<dd>The format of the JSON objects changed in git-annex version 6.20160726.</dd> 
 
<dd>Example of the new format:</dd> 
 
<dd>{&quot;command&quot;:&quot;metadata&quot;,&quot;file&quot;:&quot;foo&quot;,&quot;key&quot;:&quot;...&quot;,&quot;fields&quot;:{&quot;author&quot;:[&quot;bar&quot;],...},&quot;note&quot;:&quot;...&quot;,&quot;success&quot;:true}</dd> 
 
<dd>Example of the old format, which lacks the inner fields object:</dd> 
 
<dd>{&quot;command&quot;:&quot;metadata&quot;,&quot;file&quot;:&quot;foo&quot;,&quot;key&quot;:&quot;...&quot;,&quot;author&quot;:[&quot;bar&quot;],...,&quot;note&quot;:&quot;...&quot;,&quot;success&quot;:true}</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt><b>--batch</b></dt> 
<dd>Enables batch mode, which can be used to both get, store, and unset metadata for multiple files or keys.</dd> 
 
<dd>Batch currently only supports JSON input. So, you must enable <b>--json</b> along with <b>--batch</b>.</dd> 
 
<dd>In batch mode, git-annex reads lines from stdin, which contain JSON objects. It replies to each input annexed file with an output JSON object. (But if the file is not an annexed file, an empty line will be output.)</dd> 
 
<dd>The format of the JSON sent to git-annex can be the same as the JSON that it outputs. Or, a simplified version. Only the &quot;file&quot; (or &quot;key&quot;) field is actually necessary.</dd> 
 
<dd>For example, to get the current metadata of file foo:</dd> 
 
<dd>{&quot;file&quot;:&quot;foo&quot;}</dd> 
 
<dd>To get the current metadata of the key k: <p> <br/> {&quot;key&quot;:&quot;k&quot;}</p> </dd> 
 
<dd>Any metadata fields included in the JSON object will be stored, replacing whatever values the fields had before. To unset a field, include it with an empty list of values.</dd> 
 
<dd>To change the author of file foo to bar:</dd> 
 
<dd>{&quot;file&quot;:&quot;foo&quot;,&quot;fields&quot;:{&quot;author&quot;:[&quot;bar&quot;]}}</dd> 
 
<dd>To remove the author of file foo:</dd> 
 
<dd>{&quot;file&quot;:&quot;foo&quot;,&quot;fields&quot;:{&quot;author&quot;:[]}}</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>EXAMPLES</h2>
<p>To set some tags on a file and also its author:</p>
<p> <br/> git annex metadata annexscreencast.ogv -t video -t screencast -s author+=Alice</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-view(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
