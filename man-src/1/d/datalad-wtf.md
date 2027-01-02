---
title: "datalad-wtf(1)"
name: "datalad-wtf"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-wtf/"
description: "datalad wtf – generate a report about the DataLad installation and configuration"
---

<p><b>datalad wtf</b> - generate a report about the DataLad installation and configuration</p> <h2>SYNOPSIS</h2>
<pre><code>datalad wtf [-h] [-d DATASET] [-s {some|all}] [-S SECTION] [--flavor {full|short}] [-D {html_details}] [-c] [--version]</code></pre><h2>DESCRIPTION</h2>
<p>IMPORTANT: Sharing this report with untrusted parties (e.g. on the web) should be done with care, as it may include identifying information, and/or credentials or access tokens.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>-d</b> <i>DATASET</i>, <b>--dataset</b> <i>DATASET</i></dt> 
<dd>&quot;specify the dataset to report on. no dataset is given, an attempt is made to identify the dataset based on the current working directory. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>-s</b> {some|all}, <b>--sensitive</b> {some|all}</dt> 
<dd>if set to 'some' or 'all', it will display sections such as config and metadata which could potentially contain sensitive information (credentials, names, etc.). If 'some', the fields which are known to be sensitive will still be masked out. Constraints: value must be one of ('some', 'all')</dd> 
<dt><b>-S</b> SECTION, <b>--section</b> SECTION</dt> 
<dd>section to include. If not set - depends on flavor. '*' could be used to force all sections. If there are subsections like section.subsection available, then specifying just 'section' would select all subsections for that section. This option can be given multiple times. Constraints: value must be one of ('configuration', 'credentials', 'datalad', 'dataset', 'dependencies', 'environment', 'extensions', 'git-annex', 'location', 'metadata', 'metadata.extractors', 'metadata.filters', 'metadata.indexers', 'python', 'system', '*')</dd> 
<dt><b>--flavor</b> {full|short}</dt> 
<dd>Flavor of WTF. 'full' would produce markdown with exhaustive list of sections. 'short' will provide a condensed summary only of datalad and dependencies by default. Use --section to list other sections. Constraints: value must be one of ('full', 'short') [Default: 'full']</dd> 
<dt><b>-D</b> {html_details}, <b>--decor</b> {html_details}</dt> 
<dd>decoration around the rendering to facilitate embedding into issues etc, e.g. use 'html_details' for posting collapsible entry to GitHub issues. Constraints: value must be one of ('html_details',)</dd> 
<dt><b>-c</b>, <b>--clipboard</b></dt> 
<dd>if set, do not print but copy to clipboard (requires pyperclip module).</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
