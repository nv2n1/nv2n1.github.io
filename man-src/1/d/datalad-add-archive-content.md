---
title: "datalad-add-archive-content(1)"
name: "datalad-add-archive-content"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-add-archive-content/"
description: "datalad add-archive-content – add content of an archive under git annex control."
---

<p><b>datalad add-archive-content</b> - add content of an archive under git annex control.</p> <h2>SYNOPSIS</h2>
<pre><code>datalad add-archive-content [-h] [-d DATASET] [--annex ANNEX] [--add-archive-leading-dir] [--strip-leading-dirs] [--leading-dirs-depth LEADING_DIRS_DEPTH] [--leading-dirs-consider LEADING_DIRS_CONSIDER] [--use-current-dir] [-D] [--key] [-e EXCLUDE] [-r RENAME] [--existing {fail,overwrite,archive-suffix,numeric-suffix}] [-o ANNEX_OPTIONS] [--copy] [--no-commit] [--allow-dirty] [--stats STATS] [--drop-after] [--delete-after] [--version] archive</code></pre><h2>DESCRIPTION</h2>
<p>Given an already annex'ed archive, extract and add its files to the dataset, and reference the original archive as a custom special remote.</p> <h3>Examples</h3>
<p>Add files from the archive 'big_tarball.tar.gz', but keep big_tarball.tar.gz in the index::</p>
<p> <br/> % datalad add-archive-content big_tarball.tar.gz</p>
<p>Add files from the archive 'tarball.tar.gz', and remove big_tarball.tar.gz from the index::</p>
<p> <br/> % datalad add-archive-content big_tarball.tar.gz --delete</p>
<p>Add files from the archive 's3.zip' but remove the leading directory::</p>
<p> <br/> % datalad add-archive-content s3.zip --strip-leading-dirs</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>archive</dt> 
<dd>archive file or a key (if --key specified). Constraints: value must be a string  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-d</b> <i>DATASET</i>, <b>--dataset</b> <i>DATASET</i></dt> 
<dd>&quot;specify the dataset to save. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>--annex</b> <i>ANNEX</i></dt> 
<dd>DEPRECATED. Use the 'dataset' parameter instead.</dd> 
<dt><b>--add-archive-leading-dir</b></dt> 
<dd>place extracted content under a directory which would correspond to the archive name with all suffixes stripped. E.g. the content of `archive.tar.gz` will be extracted under `archive/`.</dd> 
<dt><b>--strip-leading-dirs</b></dt> 
<dd>remove one or more leading directories from the archive layout on extraction.</dd> 
<dt><b>--leading-dirs-depth</b> <i>LEADING_DIRS_DEPTH</i></dt> 
<dd>maximum depth of leading directories to strip. If not specified (None), no limit.</dd> 
<dt><b>--leading-dirs-consider</b> <i>LEADING_DIRS_CONSIDER</i></dt> 
<dd>regular expression(s) for directories to consider to strip away. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--use-current-dir</b></dt> 
<dd>extract the archive under the current directory, not the directory where the archive is located. This parameter is applied automatically if --key was used.</dd> 
<dt><b>-D</b>, <b>--delete</b></dt> 
<dd>delete original archive from the filesystem/Git in current tree. Note that it will be of no effect if --key is given.</dd> 
<dt><b>--key</b></dt> 
<dd>signal if provided archive is not actually a filename on its own but an annex key. The archive will be extracted in the current directory.</dd> 
<dt><b>-e</b> <i>EXCLUDE</i>, <b>--exclude</b> <i>EXCLUDE</i></dt> 
<dd>regular expressions for filenames which to exclude from being added to annex. Applied after --rename if that one is specified. For exact matching, use anchoring. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>-r</b> <i>RENAME</i>, <b>--rename</b> <i>RENAME</i></dt> 
<dd>regular expressions to rename files before added them under to Git. The first defines how to split provided string into two parts: Python regular expression (with groups), and replacement string. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--existing</b> {fail, overwrite, archive-suffix, numeric-suffix}</dt> 
<dd>what operation to perform if a file from an archive tries to overwrite an existing file with the same name. 'fail' (default) leads to an error result, 'overwrite' silently replaces existing file, 'archive-suffix' instructs to add a suffix (prefixed with a '-') matching archive name from which file gets extracted, and if that one is present as well, 'numeric-suffix' is in effect in addition, when incremental numeric suffix (prefixed with a '.') is added until no name collision is longer detected. [Default: 'fail']</dd> 
<dt><b>-o</b> <i>ANNEX_OPTIONS</i>, <b>--annex-options</b> <i>ANNEX_OPTIONS</i></dt> 
<dd>additional options to pass to git-annex. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--copy</b></dt> 
<dd>copy the content of the archive instead of moving.</dd> 
<dt><b>--no-commit</b></dt> 
<dd>don't commit upon completion.</dd> 
<dt><b>--allow-dirty</b></dt> 
<dd>flag that operating on a dirty repository (uncommitted or untracked content) is ok.</dd> 
<dt><b>--stats</b> <i>STATS</i></dt> 
<dd>ActivityStats instance for global tracking.</dd> 
<dt><b>--drop-after</b></dt> 
<dd>drop extracted files after adding to annex.</dd> 
<dt><b>--delete-after</b></dt> 
<dd>extract under a temporary directory, git-annex add, and delete afterwards. To be used to &quot;index&quot; files within annex without actually creating corresponding files under git. Note that `annex dropunused` would later remove that load.</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
