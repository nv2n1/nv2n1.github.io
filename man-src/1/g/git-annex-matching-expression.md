---
title: "git-annex-matching-expression(1)"
name: "git-annex-matching-expression"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-matching-expression/"
description: "git-annex-matching-expression – specifying a set of files"
---

<p>git-annex-matching-expression – specifying a set of files</p> <h2>DESCRIPTION</h2>
<p>The annex.largefiles and annex.addunlocked configurations both use expressions that match some files in the working tree.</p> <h2>SYNTAX</h2>
<p>The format of these expressions is similar to git-annex-preferred-content(1) expressions.</p>
<p>For example:</p>
<p> <br/> largerthan=100kb and not (include=*.c or include=*.h)</p>
<p>This matches large files, but excludes C source files.</p>
<p>The following terms can be used:</p>
<dl> 
<dt><b>include=glob</b> / <b>exclude=glob</b></dt> 
<dd>Specify files to include or exclude.</dd> 
 
<dd>The glob can contain <b>*</b> and <b>?</b> to match arbitrary characters.</dd> 
 
<dd>Note that this matches on the whole filename, relative to the top of the git directory. So, <b>include=foo</b> will include a file <b>foo</b> in the top, but not <b>subdir/foo</b>. To include both, use <b>include=foo or include=*/foo</b></dd> 
<dt><b>smallerthan=size</b> / <b>largerthan=size</b></dt> 
<dd>Matches only files smaller than, or larger than the specified size.</dd> 
 
<dd>The size can be specified with any commonly used units, for example, &quot;0.5 gb&quot; or &quot;100 KiloBytes&quot;</dd> 
<dt><b>mimetype=glob</b></dt> 
<dd>Looks up the MIME type of a file, and checks if the glob matches it.</dd> 
 
<dd>For example, <b>&quot;mimetype=text/*&quot;</b> will match many varieties of text files, including &quot;text/plain&quot;, but also &quot;text/x-shellscript&quot;, &quot;text/x-makefile&quot;, etc.</dd> 
 
<dd>The MIME types are the same that are displayed by running <b>file --mime-type</b></dd> 
 
<dd>This only matches when the content of the file is present in the local repository. Usually that is the case, but eg, when importing from a special remote with --no-content, the content is usually not present.</dd> 
 
<dd>This is only available to use when git-annex was built with the MagicMime build flag.</dd> 
<dt><b>mimeencoding=glob</b></dt> 
<dd>Looks up the MIME encoding of a file, and checks if the glob matches it.</dd> 
 
<dd>For example, <b>&quot;mimeencoding=binary&quot;</b> will match many kinds of binary files.</dd> 
 
<dd>The MIME encodings are the same that are displayed by running <b>file --mime-encoding</b></dd> 
 
<dd>This only matches when the content of the file is present in the local repository. Usually that is the case, but eg, when importing from a special remote with --no-content, the content is usually not present.</dd> 
 
<dd>This is only available to use when git-annex was built with the MagicMime build flag.</dd> 
<dt><b>anything</b></dt> 
<dd>Matches any file.</dd> 
<dt><b>nothing</b></dt> 
<dd>Matches no files. (Same as &quot;not anything&quot;)</dd> 
<dt><b>not expression</b></dt> 
<dd>Inverts what the expression matches.</dd> 
<dt><b>and</b> / <b>or</b> / <b>( expression )</b></dt> 
<dd>These can be used to build up more complicated expressions.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
<p>&lt;http://git-annex.branchable.com/&gt;</p>
