---
title: "git-annex-info(1)"
name: "git-annex-info"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-info/"
description: "git-annex-info – information about an item or the repository"
---

<p>git-annex-info – information about an item or the repository</p> <h2>SYNOPSIS</h2>
<pre><code>git annex info [directory|file|treeish|remote|description|uuid ...]</code></pre><h2>DESCRIPTION</h2>
<p>Displays statistics and other information for the specified item.</p>
<p>When no item is specified, displays overall information. This includes a list of all known repositories, how much annexed data is present in the local repository, the total size of all annexed data in the working tree, the combined size of annexed data in all repositories, and the annex sizes of each repository.</p>
<p>When a directory is specified, displays information about the annexed files in that directory (and subdirectories). This includes how much annexed data is present in the local repository, the total size of all annexed data in the directory, how many files have the specified numcopies or more (+1, +2 etc) or less (-1, -2 etc), and information about how much of the annexed data is stored in known repositories.</p>
<p>When a treeish is specified, displays similar information as when a directory is specified, but about the annexed files in that treeish.</p>
<p>When a remote, or description of a repository, or uuid is specified, displays information about the specified repository, including the total amount of annexed data stored in it, and a variety of configuration information.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--show=name</b></dt> 
 
 
<dd>Avoid info doing work to calculate things you don't need by specifying what to show. This option can be specified more than once.</dd> 
 
<dd>The name is the text before the &quot;:&quot; in the info output, eg &quot;local annex size&quot; and &quot;annex sizes of repositories&quot;.</dd> 
<dt><b>--fast</b></dt> 
<dd>Only show the information that can be gathered quickly.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt><b>--bytes</b></dt> 
<dd>Show file sizes in bytes, disabling the default nicer units.</dd> 
<dt><b>--batch</b></dt> 
<dd>Enable batch mode, in which a line containing an item is read from stdin, the information about it is output to stdout, and repeat.</dd> 
<dt><b>-z</b></dt> 
<dd>Makes the <b>--batch</b> input be delimited by nulls instead of the usual newlines.</dd> 
<dt><b>--autoenable</b></dt> 
<dd>Display a list of special remotes that have been configured to autoenable.</dd> 
<dt><b>--dead-repositories</b></dt> 
<dd>Display a list of repositories that have been marked as dead. Such repositories are not displayed in other info displays.</dd> 
<dt>matching options</dt> 
<dd>The git-annex-matching-options(1) can be used to select what files to consider when operating on a directory. These options are ignored when operating on other items.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>EXAMPLES</h2>
<p>Suppose you want to run &quot;git annex get .&quot;, but would first like to see how much disk space that will use. Then run:</p>
<p> <br/> git annex info --fast . --not --in here</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
