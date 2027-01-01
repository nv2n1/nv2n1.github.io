---
title: "git-annex-inprogress(1)"
name: "git-annex-inprogress"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-inprogress/"
description: "git-annex-inprogress – access files while they're being downloaded"
---

<p>git-annex-inprogress – access files while they're being downloaded</p> <h2>SYNOPSIS</h2>
<pre><code>git annex inprogress [path ...]</code></pre><h2>DESCRIPTION</h2>
<p>This command allows accessing the content of an annexed file while it is still being downloaded. It outputs to standard output the name of the temporary file that is being used to download the specified annexed file.</p>
<p>Nothing will be output when the download is from an encrypted or chunked special remote.</p>
<p>This can sometimes be used to stream a file before it's been fully downloaded, for example:</p>
<p> <br/> git annex get video.mpeg &amp; <br/> vlc $(git annex inprogress video.mpeg)</p>
<p>Of course if the file is downloading too slowly, the media player will reach the end too soon and not show the whole thing. And of course, only some file formats can be usefully streamed in this way.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>[path ..]</b></dt> 
 
 
<dd>The files or directories whose partially downloaded content you want to access.</dd> 
 
<dd>Note that, when no path is specified, it defaults to all files in the current working directory, and subdirectories, which can take a while to traverse. It's most efficient to specify a the file you are interested in, or to use <b>--all</b></dd> 
<dt><b>--all</b> <b>-A</b></dt> 
<dd>Rather than specifying a filename or path, this option can be used to access all files that are currently being downloaded.</dd> 
<dt><b>--key=keyname</b></dt> 
<dd>Access the file that is currently being downloaded for the specified key.</dd> 
<dt>file matching options</dt> 
<dd>The git-annex-matching-options(1) can be used to specify files to access.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>EXIT STATUS</h2>
<p>If any of the requested items are not currently being downloaded, the exit status will be 1.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-get(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
