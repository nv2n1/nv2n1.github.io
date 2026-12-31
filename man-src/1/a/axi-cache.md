---

title: "axi-cache(1)"
name: "axi-cache"
section: "1"
letter: "a"
url: "/docs/linux/man/1-axi-cache/"
description: "axi-cache – query the Apt Xapian Index"
---

<p>axi-cache – query the Apt Xapian Index</p> <h2>SYNOPSIS</h2>
<pre><code>axi-cache [options] command [args]</code></pre><h2>DESCRIPTION</h2>
<p>Query the Apt Xapian index.</p> <h3>Commands:</h3>
<dl> 
 
<dd>search commands:</dd>
</dl>
<dl> 
<dt>axi-cache again [query]</dt> 
<dd>repeat the last search, possibly adding query terms</dd> 
<dt>axi-cache help</dt> 
<dd>show a summary of commands</dd> 
<dt>axi-cache info</dt> 
<dd>print information about the apt-xapian-index environment</dd> 
<dt>axi-cache last [count]</dt> 
<dd>show the last results again</dd> 
<dt>axi-cache more [count]</dt> 
<dd>show more terms from the last search</dd> 
<dt>axi-cache rdetails pkgname[s]</dt> 
<dd>show details of reverse relationships for the given packages</dd> 
<dt>axi-cache search [terms]</dt> 
<dd>start a new search</dd>
<dd>apt-cache front-ends:</dd></dl>
<dl> 
<dt>axi-cache depends pkgname[s]</dt> 
<dd>run apt-cache depends pkgname[s]</dd> 
<dt>axi-cache madison pkgname[s]</dt> 
<dd>run apt-cache madison pkgname[s]</dd> 
<dt>axi-cache policy pkgname[s]</dt> 
<dd>run apt-cache policy pkgname[s]</dd> 
<dt>axi-cache rdepends pkgname[s]</dt> 
<dd>run apt-cache rdepends pkgname[s]</dd> 
<dt>axi-cache show pkgname[s]</dt> 
<dd>run apt-cache show pkgname[s]</dd> 
<dt>axi-cache showpkg pkgname[s]</dt> 
<dd>run apt-cache showpkg pkgname[s]</dd> 
<dt>axi-cache showsrc pkgname[s]</dt> 
<dd>run apt-cache showsrc pkgname[s]</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-s</b> SORT, <b>--sort</b>=<i>SORT</i></dt> 
<dd>sort by the given value, as listed in <i>/var/lib/apt-xapian-index/values</i>. Add a '-' to reverse sort order</dd> 
<dt><b>--tags</b></dt> 
<dd>show matching tags, rather than packages</dd> 
<dt><b>--tabcomplete</b>=<i>TYPE</i></dt> 
<dd>suggest words for tab completion of the current command line (type is 'plain' or 'partial')</dd> 
<dt><b>--last</b></dt> 
<dd>use 'show <b>--last</b>' to limit tab completion to only the packages from the last search results</dd> 
<dt><b>--all</b></dt> 
<dd>disable pagination and always show all results. Note that search results are normally sorted by relevance, so you may find meaningless results at the end of the output</dd>
</dl>
