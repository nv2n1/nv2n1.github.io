---
title: "datalad-addurls(1)"
name: "datalad-addurls"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-addurls/"
description: "datalad addurls – create and update a dataset from a list of URLs."
---

<p><b>datalad addurls</b> - create and update a dataset from a list of URLs.</p> <h2>SYNOPSIS</h2>
<pre><code>datalad addurls [-h] [-d DATASET] [-t TYPE] [-x REGEXP] [-m FORMAT] [--key FORMAT] [--message MESSAGE] [-n] [--fast] [--ifexists {overwrite|skip}] [--missing-value VALUE] [--nosave] [--version-urls] [-c PROC] [-J NJOBS] [--drop-after] [--on-collision {error|error-if-different|take-first|take-last}] [--version] URL-FILE URL-FORMAT FILENAME-FORMAT</code></pre><h2>DESCRIPTION</h2> <h3>Format specification</h3>
<p>Several arguments take format strings. These are similar to normal Python format strings where the names from `URL-FILE` (column names for a comma- or tab-separated file or properties for JSON) are available as placeholders. If `URL-FILE` is a CSV or TSV file, a positional index can also be used (i.e., &quot;{0}&quot; for the first column). Note that a placeholder cannot contain a ':' or '!'.</p>
<p>In addition, the `FILENAME-FORMAT` arguments has a few special placeholders.</p>
<p>- _repindex</p>
<p> <br/> The constructed file names must be unique across all fields rows. To <br/> avoid collisions, the special placeholder &quot;_repindex&quot; can be added to <br/> the formatter. Its value will start at 0 and increment every time a <br/> file name repeats.</p>
<p>- _url_hostname, _urlN, _url_basename*</p>
<p> <br/> Various parts of the formatted URL are available. Take <br/> &quot;http://datalad.org/asciicast/seamless_nested_repos.sh&quot; as an example.</p>
<p> <br/> &quot;datalad.org&quot; is stored as &quot;_url_hostname&quot;. Components of the URL's <br/> path can be referenced as &quot;_urlN&quot;. &quot;_url0&quot; and &quot;_url1&quot; would map to <br/> &quot;asciicast&quot; and &quot;seamless_nested_repos.sh&quot;, respectively. The final <br/> part of the path is also available as &quot;_url_basename&quot;.</p>
<p> <br/> This name is broken down further. &quot;_url_basename_root&quot; and <br/> &quot;_url_basename_ext&quot; provide access to the root name and extension. <br/> These values are similar to the result of os.path.splitext, but, in the <br/> case of multiple periods, the extension is identified using the same <br/> length heuristic that git-annex uses. As a result, the extension of <br/> &quot;file.tar.gz&quot; would be &quot;.tar.gz&quot;, not &quot;.gz&quot;. In addition, the fields <br/> &quot;_url_basename_root_py&quot; and &quot;_url_basename_ext_py&quot; provide access to <br/> the result of os.path.splitext.</p>
<p>- _url_filename*</p>
<p> <br/> These are similar to _url_basename* fields, but they are obtained with <br/> a server request. This is useful if the file name is set in the <br/> Content-Disposition header.</p> <h3>Examples</h3>
<p>Consider a file &quot;avatars.csv&quot; that contains::</p>
<p> <br/> who,ext,link <br/> neurodebian,png,https://avatars3.githubusercontent.com/u/260793 <br/> datalad,png,https://avatars1.githubusercontent.com/u/8927200</p>
<p>To download each link into a file name composed of the 'who' and 'ext' fields, we could run::</p>
<p>$ datalad addurls -d avatar_ds avatars.csv '{link}' '{who}.{ext}'</p>
<p>The `-d avatar_ds` is used to create a new dataset in &quot;$PWD/avatar_ds&quot;.</p>
<p>If we were already in a dataset and wanted to create a new subdataset in an &quot;avatars&quot; subdirectory, we could use &quot;//&quot; in the `FILENAME-FORMAT` argument::</p>
<p>$ datalad addurls avatars.csv '{link}' 'avatars//{who}.{ext}'</p>
<p>If the information is represented as JSON lines instead of comma separated values or a JSON array, you can use a utility like jq to transform the JSON lines into an array that addurls accepts::</p>
<p>$ ... | jq --slurp . | datalad addurls - '{link}' '{who}.{ext}'</p>
<dl> 
<dt>NOTE</dt> 

</dl>
<p> <br/> For users familiar with 'git annex addurl': A large part of this <br/> plugin's functionality can be viewed as transforming data from <br/> `URL-FILE` into a &quot;url filename&quot; format that fed to 'git annex addurl <br/> --batch --with-files'.</p> <h2>OPTIONS</h2>
<dl> 
<dt>URL-FILE</dt> 
<dd>A file that contains URLs or information that can be used to construct URLs. Depending on the value of --input-type, this should be a comma- or tab-separated file (with a header as the first row) or a JSON file (structured as a list of objects with string values). If '-', read from standard input, taking the content as JSON when --input-type is at its default value of 'ext'.</dd> 
<dt>URL-FORMAT</dt> 
<dd>A format string that specifies the URL for each entry. See the 'Format Specification' section above.</dd> 
<dt>FILENAME-FORMAT</dt> 
<dd>Like `URL-FORMAT`, but this format string specifies the file to which the URL's content will be downloaded. The name should be a relative path and will be taken as relative to the top-level dataset, regardless of whether it is specified via --dataset or inferred. The file name may contain directories. The separator &quot;//&quot; can be used to indicate that the left-side directory should be created as a new subdataset. See the 'Format Specification' section above.  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-d</b> <i>DATASET</i>, <b>--dataset</b> <i>DATASET</i></dt> 
<dd>Add the URLs to this dataset (or possibly subdatasets of this dataset). An empty or non-existent directory is passed to create a new dataset. New subdatasets can be specified with `FILENAME-FORMAT`. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>-t</b> TYPE, <b>--input-type</b> TYPE</dt> 
<dd>Whether `URL-FILE` should be considered a CSV file, TSV file, or JSON file. The default value, &quot;ext&quot;, means to consider `URL-FILE` as a JSON file if it ends with &quot;.json&quot; or a TSV file if it ends with &quot;.tsv&quot;. Otherwise, treat it as a CSV file. Constraints: value must be one of ('ext', 'csv', 'tsv', 'json') [Default: 'ext']</dd> 
<dt><b>-x</b> REGEXP, <b>--exclude-autometa</b> REGEXP</dt> 
<dd>By default, metadata field=value pairs are constructed with each column in `URL-FILE`, excluding any single column that is specified via `URL-FORMAT`. This argument can be used to exclude columns that match a regular expression. If set to '*' or an empty string, automatic metadata extraction is disabled completely. This argument does not affect metadata set explicitly with --meta.</dd> 
<dt><b>-m</b> FORMAT, <b>--meta</b> FORMAT</dt> 
<dd>A format string that specifies metadata. It should be structured as &quot;&lt;field&gt;=&lt;value&gt;&quot;. As an example, &quot;location={3}&quot; would mean that the value for the &quot;location&quot; metadata field should be set the value of the fourth column. This option can be given multiple times.</dd> 
<dt><b>--key</b> FORMAT</dt> 
<dd>A format string that specifies an annex key for the file content. In this case, the file is not downloaded; instead the key is used to create the file without content. The value should be structured as &quot;[et:]&lt;input backend&gt;[-s&lt;bytes&gt;]--&lt;hash&gt;&quot;. The optional &quot;et:&quot; prefix, which requires git-annex 8.20201116 or later, signals to toggle extension state of the input backend (i.e., MD5 vs MD5E). As an example, &quot;et:MD5-s{size}--{md5sum}&quot; would use the 'md5sum' and 'size' columns to construct the key, migrating the key from MD5 to MD5E, with an extension based on the file name. Note: If the *input* backend itself is an annex extension backend (i.e., a backend with a trailing &quot;E&quot;), the key's extension will not be updated to match the extension of the corresponding file name. Thus, unless the input keys and file names are generated from git-annex, it is recommended to avoid using extension backends as input. If an extension is desired, use the plain variant as input and prepend &quot;et:&quot; so that git-annex will migrate from the plain backend to the extension variant.</dd> 
<dt><b>--message</b> MESSAGE</dt> 
<dd>Use this message when committing the URL additions. Constraints: value must be NONE or value must be a string</dd> 
<dt><b>-n</b>, <b>--dry-run</b></dt> 
<dd>Report which URLs would be downloaded to which files and then exit.</dd> 
<dt><b>--fast</b></dt> 
<dd>If True, add the URLs, but don't download their content. WARNING: ONLY USE THIS OPTION IF YOU UNDERSTAND THE CONSEQUENCES. If the content of the URLs is not downloaded, then datalad will refuse to retrieve the contents with `datalad get &lt;file&gt;` by default because the content of the URLs is not verified. Add `annex.security.allow-unverified-downloads = ACKTHPPT` to your git config to bypass the safety check. Underneath, this passes the `--fast` flag to `git annex addurl`.</dd> 
<dt><b>--ifexists</b> {overwrite|skip}</dt> 
<dd>What to do if a constructed file name already exists. The default behavior is to proceed with the `git annex addurl`, which will fail if the file size has changed. If set to 'overwrite', remove the old file before adding the new one. If set to 'skip', do not add the new file. Constraints: value must be one of ('overwrite', 'skip')</dd> 
<dt><b>--missing-value</b> VALUE</dt> 
<dd>When an empty string is encountered, use this value instead. Constraints: value must be NONE or value must be a string</dd> 
<dt><b>--nosave</b></dt> 
<dd>by default all modifications to a dataset are immediately saved. Giving this option will disable this behavior.</dd> 
<dt><b>--version-urls</b></dt> 
<dd>Try to add a version ID to the URL. This currently only has an effect on HTTP URLs for AWS S3 buckets. s3:// URL versioning is not yet supported, but any URL that already contains a &quot;versionId=&quot; parameter will be used as is.</dd> 
<dt><b>-c</b> PROC, <b>--cfg-proc</b> PROC</dt> 
<dd>Pass this --cfg_proc value when calling CREATE to make datasets.</dd> 
<dt><b>-J</b> NJOBS, <b>--jobs</b> NJOBS</dt> 
<dd>how many parallel jobs (where possible) to use. &quot;auto&quot; corresponds to the number defined by 'datalad.runtime.max-annex-jobs' configuration item. Constraints: value must be convertible to type 'int' or value must be NONE or value must be one of ('auto',)</dd> 
<dt><b>--drop-after</b></dt> 
<dd>drop files after adding to annex.</dd> 
<dt><b>--on-collision</b> {error|error-if-different|take-first|take-last}</dt> 
<dd>What to do when more than one row produces the same file name. By default an error is triggered. &quot;error-if-different&quot; suppresses that error if rows for a given file name collision have the same URL and metadata. &quot;take-first&quot; or &quot;take-last&quot; indicate to instead take the first row or last row from each set of colliding rows. Constraints: value must be one of ('error', 'error-if-different', 'take-first', 'take-last') [Default: 'error']</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
