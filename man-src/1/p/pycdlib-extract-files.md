---
title: "pycdlib-extract-files(1)"
name: "pycdlib-extract-files"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pycdlib-extract-files/"
description: "pycdlib-extract-files – tool to extract files from an ISO using pycdlib"
---

<p>pycdlib-extract-files – tool to extract files from an ISO using pycdlib</p>
 <h2>SYNOPSIS</h2>
<pre><code>pycdlib-extract-files [OPTIONS] &lt;iso-file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This is a tool to extract files from an existing ISO file. Using this tool, the files and directories on an ISO can be extracted to the local filesystem.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-path-type</b><i> [auto,iso9660,rockridge,joliet,udf]</i></dt> 
<dd>Specifies the path name convention to use while extracting the files. If the ISO to be extracted doesn't contain the path type specified, an error is thrown. If not specified, defaults to auto, which first tries to extract files via the UDF path, then the Rock Ridge path, then the Joliet path, and finally falls back to the ISO9660 path if all else fails. Once one path type succeeds, all files will be extracted as that path type.</dd> 
<dt><b>-start-path</b><i> &lt;pathname&gt;</i></dt> 
<dd>The ISO path to start extracting from, specified in a Unix like path (something like &quot;/foo/bar&quot;). If not specified, extraction starts from the root of the ISO (equivalent to specifying &quot;/&quot;). The starting path must be a directory on the ISO. If -path-type is not specified, the path is an ISO9660 style path. If -path-type is specified, the start path specified here must be of that particular type.</dd> 
<dt><b>-extract-to</b><i> &lt;destpath&gt;</i></dt> 
<dd>The local directory to extract the data to. The &quot;destpath&quot; must exist and must be a directory, or an error will be thrown. If not specified, pycdlib-extract-files will extract the files to the current directory.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>pycdlib-explorer(1), pycdlib-genisoimage(1)</p>
 <h2>AUTHOR</h2>
<p>Chris Lalancette &lt;clalancette@gmail.com&gt;</p>
