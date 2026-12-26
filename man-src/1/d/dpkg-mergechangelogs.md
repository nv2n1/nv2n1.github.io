---

title: "dpkg-mergechangelogs(1)"
name: "dpkg-mergechangelogs"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-mergechangelogs/"
description: "dpkg-mergechangelogs – 3-way merge of debian/changelog files"
---

<p>dpkg-mergechangelogs – 3-way merge of debian/changelog files</p> <h2>SYNOPSIS</h2>
<pre><code>dpkg-mergechangelogs [option...] old new-a new-b [out]</code></pre><h2>DESCRIPTION</h2>
<p>This program will use the 3 provided versions of the Debian changelog to generate a merged changelog file. The resulting changelog is stored in the file <i>out</i> or output to the standard output if that parameter is not given.</p>
<p>Each entry is identified by its version number and they are assumed to be not conflicting, they are simply merged in the right order (by decreasing version number). When <b>--merge-prereleases</b> is used, the part of the version number after the last tilde is dropped so that 1.0-1~exp1 and 1.0-1~exp5 are considered to be the same entry. When the same version is available in both <i>new-a</i> and <i>new-b</i>, a standard line-based 3-way merge is attempted (provided that the module Algorithm::Merge is available — it's part of the package libalgorithm-merge-perl — otherwise you get a global conflict on the content of the entry).</p>
<p>This program was introduced in dpkg 1.15.7.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--merge-unreleased</b></dt> 
<dd>Ignore the version number when the entries are marked as <b>UNRELEASED</b> (since dpkg 1.21.0). <p>This is useful when you have diverging development for versions that have not yet been released. For instance 2.1-1 is released, then development happens for the new 2.2-1 and then for 2.3-1, where it makes sense to just end with a coalesced entry for 2.3-1 including all the development done in 2.2-1.</p> </dd> 
<dt><b>-m</b>, <b>--merge-prereleases</b></dt> 
<dd>Drop the part after the last tilde in the version number when doing version comparison to identify if two entries are supposed to be the same or not. <p>This is useful when you keep using the same changelog entry but you increase its version number regularly. For instance, you might have 2.3-1~exp1, 2.3-1~exp2, ... until the official release 2.3-1 and they are all the same changelog entry that has evolved over time.</p> </dd> 
<dt><b>--help</b></dt> 
<dd>Show the usage message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DPKG_COLORS</b></dt> 
<dd>Sets the color mode (since dpkg 1.18.5). The currently accepted values are: <b>auto</b> (default), <b>always</b> and <b>never</b>.</dd> 
<dt><b>DPKG_NLS</b></dt> 
<dd>If set, it will be used to decide whether to activate Native Language Support, also known as internationalization (or i18n) support (since dpkg 1.19.0). The accepted values are: <b>0</b> and <b>1</b> (default).</dd>
</dl> <h2>LIMITATIONS</h2>
<p>Anything that is not parsed by Dpkg::Changelog is lost during the merge. This might include stuff like comments which were not supposed to be there, etc.</p> <h2>INTEGRATION WITH GIT</h2>
<p>If you want to use this program to merge Debian changelog files in a git repository, you have first to register a new merge driver in <b>.git/config</b> or <b>~/.gitconfig</b>:</p>

<pre> [merge &quot;dpkg-mergechangelogs&quot;]
    name = debian/changelog merge driver
    driver = dpkg-mergechangelogs -m %O %A %B %A
</pre>
<p>Then you have to setup the merge attribute for the debian/changelog file either in <b>.gitattributes</b> in the repository itself, or in <b>.git/info/attributes</b>:</p>

<pre> debian/changelog merge=dpkg-mergechangelogs
</pre>
