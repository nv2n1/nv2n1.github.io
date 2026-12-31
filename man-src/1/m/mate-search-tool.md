---

title: "mate-search-tool(1)"
name: "mate-search-tool"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mate-search-tool/"
description: "mate-search-tool – the MATE Search Tool"
---

<p>mate-search-tool – the MATE Search Tool</p> <h2>SYNOPSIS</h2>
<p>mate-search-tool [options]</p><p>or select Search for Files... from a Main Menu or from the Places menu in a Menu Bar</p><h2>DESCRIPTION</h2>
<p><b>MATE Search Tool</b> is a utility for finding files on your system. To perform a basic search, you can type a filename or a partial filename, with or without wildcards. To refine your search, you can apply additional search options.</p>
<p><b>MATE Search Tool</b> uses the find, grep, and locate UNIX commands. The case sensitivity of the search depends on your operating system. For example, on Linux, the find, grep, and locate commands support the -i option, so all searches are case-insensitive.</p>
<p>For full documentation see the <b>MATE Search Tool</b> online help.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show help message</dd> 
<dt><b>--named=</b><i>STRING</i></dt> 
<dd>Set the text of &quot;Name contains&quot; search option</dd> 
<dt><b>--path=</b><i>PATH</i></dt> 
<dd>Set the text of &quot;Look in folder&quot; search option</dd> 
<dt><b>--sortby=</b><i>VALUE</i></dt> 
<dd>Sort files by one of the following: name, folder, size, type, or date</dd> 
<dt><b>--descending</b></dt> 
<dd>Set sort order to descending, the default is ascending</dd> 
<dt><b>--start</b></dt> 
<dd>Automatically start a search</dd> 
<dt><b>--contains=</b><i>STRING</i></dt> 
<dd>Select and set the &quot;Contains the text&quot; search option</dd> 
<dt><b>--mtimeless=</b><i>DAYS</i></dt> 
<dd>Select and set the &quot;Date modified less than&quot; search option</dd> 
<dt><b>--mtimemore=</b><i>DAYS</i></dt> 
<dd>Select and set the &quot;Date modified more than&quot; search option</dd> 
<dt><b>--sizemore=</b><i>KILOBYTES</i></dt> 
<dd>Select and set the &quot;Size at least&quot; search option</dd> 
<dt><b>--sizeless=</b><i>KILOBYTES</i></dt> 
<dd>Select and set the &quot;Size at most&quot; search option</dd> 
<dt><b>--empty</b></dt> 
<dd>Select the &quot;File is empty&quot; search option</dd> 
<dt><b>--user=</b><i>USER</i></dt> 
<dd>Select and set the &quot;Owned by user&quot; search option</dd> 
<dt><b>--group=</b><i>GROUP</i></dt> 
<dd>Select and set the &quot;Owned by group&quot; search option</dd> 
<dt><b>--nouser</b></dt> 
<dd>Select the &quot;Owner is unrecognized&quot; search option</dd> 
<dt><b>--notnamed=</b><i>STRING</i></dt> 
<dd>Select and set the &quot;Name does not contain&quot; search option</dd> 
<dt><b>--regex=</b><i>PATTERN</i></dt> 
<dd>Select and set the &quot;Name matches regular expression&quot; search option</dd> 
<dt><b>--hidden</b></dt> 
<dd>Select the &quot;Show hidden and backup files&quot; search option</dd> 
<dt><b>--follow</b></dt> 
<dd>Select the &quot;Follow symbolic links&quot; search option</dd> 
<dt><b>--mounts</b></dt> 
<dd>Select the &quot;Exclude other filesystems&quot; search option</dd>
</dl> <h2>AUTHOR</h2>
<p><b>MATE Search Tool</b> was originally written by George Lebl (&lt;jirka@5z.com&gt;). Version 2 was written by Dennis M. Cranston (&lt;dennis_cranston@yahoo.com&gt;).</p>
<p>This manual page was originally written by Jochen Voss &lt;voss@mathematik.uni-kl.de&gt;. Version 2 was written by Dennis M. Cranston (&lt;dennis_cranston@yahoo.com&gt;).</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-find/">find</a></b>(1), <b><a href="/docs/linux/man/1-locate/">locate</a></b>(1), <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1)</p>
