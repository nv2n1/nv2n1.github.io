---

title: "ftwhich(1)"
name: "ftwhich"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ftwhich/"
description: "ftwhich – fault tolerant search for a command name"
---

<p>ftwhich – fault tolerant search for a command name</p> <h2>SYNOPSIS</h2>
<pre><code>ftwhich [-#hIp][-t#] program_name</code></pre><h2>DESCRIPTION</h2>
<p><b>ftwhich</b> is a fault tolerant version of the <a href="/docs/linux/man/1-which/">which</a>(1) command. <b>ftwhich</b> searches for a given program in all directories included in your PATH environment variable and reports all files with a name that approximately matches the given <i>program_name.</i></p>
<p><b>ftwhich</b> achieves fault tolerance by calculating the so called Weighted Levenshtein Distance. The Levenshtein Distance is defined as the minimum number of character insertions, deletions and replacements that transform a string <i>A</i> into a string <i>B.</i></p>
<p><b>ftwhich</b> is similar to the <b>which</b> command with the following differences:</p>
<dl> 
<dt>-</dt> 
<dd>ftwhich is by default NOT case sensitive</dd> 
<dt>-</dt> 
<dd>ftwhich is fault tolerant</dd> 
<dt>-</dt> 
<dd>Some shells have a build in <b>which</b> command that will also search aliases. <b>ftwhich</b> can naturally not search for aliases as it does not know about alias definitions.</dd> 
<dt>-</dt> 
<dd><b>ftwhich</b> lists all files that approximately match. The files first shown take preference over files of the same name printed later as they are from directories listed earlier in the PATH.</dd> 
<dt>-</dt> 
<dd>The level of fault tolerance can be adjusted by specifying the optional parameter <b>tolerance.</b> A <b>tolerance</b> of 0 specifies exact match.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><i>-h</i></dt> 
<dd>Prints help/usage information.</dd> 
<dt><i>-I</i></dt> 
<dd>Do case sensitive search (default is case in-sensitive)</dd> 
<dt><i>-p</i></dt> 
<dd>print the actual distance value in front of the found filename. This value is equal to the number of insertions, deletions and replacements necessary to transform the name of the found program into the search key.</dd> 
<dt><i>-# or -t#</i></dt> 
<dd>Set the fault tolerance level to #. The fault tolerance level is an integer in the range 0-255. It specifies the maximum number of errors permitted in finding the approximate match. The default tolerance is (strlen(searchpattern) - number of wildcards)/6 + 1</dd> 
<dt><i>program_name</i></dt> 
<dd>The program file to search for. '*' and '?' can be used as wildcards. <br/> '?' denotes one single character. <br/> '*' denotes an arbitrary number of characters.</dd>
</dl>
<p>The last argument to ftwhich is not parsed for options as the program needs at least one program_name argument. This means that <i>ftwhich -x</i> will not complain about a wrong option but search for the program named -x.</p> <h2>EXAMPLE</h2>
<p>Search for all programs like gcc in your PATH: <br/> <i>ftwhich gcc</i> <br/> This will e.g. find gcc or cc or CC ...</p>
<p>To find all files that start with any prefix and end in <i>config</i> and differ in 2 letters from the word <i>config:</i> <br/> <i>ftwhich -2</i> '*config'</p>
<p>To find all files that exactly start with the prefix <i>if:</i> <br/> <i>ftwhich -0</i> 'if*'</p>
<p>To find all clock programs: <br/> <i>ftwhich -0 '*clock*'</i></p> <h2>BUGS</h2>
<p>The wildcards <b>'?'</b> and <b>'*'</b> can not be escaped. These characters function always as wildcards. This is however not a big problem since there is normally hardly any command that has these characters in its name.</p> <h2>AUTHOR</h2>
<p>Guido Socher (guido@linuxfocus.org)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-whichman/">whichman</a></b>(1), <b><a href="/docs/linux/man/1-ftff/">ftff</a></b>(1)</p>
