---
title: "codequery(1)"
name: "codequery"
section: "1"
letter: "c"
url: "/docs/linux/man/1-codequery/"
description: "codequery – create codequery database"
---

<p>codequery – create codequery database</p> <h2>SYNOPSIS</h2>
<pre><code>codequery</code></pre><h2>EXAMPLE</h2>
<p>1.Change directory to the base folder of your source code like this:</p> <pre>cd ~/projects/myproject/src</pre> 
<p>2.Create a cscope.files file with all the source files listed in it (Use java as example here).</p> <pre>find . -iname &quot;*.java&quot; &gt; ./cscope.files</pre> 
<p>3.Create a cscope database like this:</p> <pre>cscope -cbR</pre> 
<p>4.Create a ctags database like this:</p> <pre>ctags --fields=+i -n -R -L ./cscope.files</pre> 
<p>5.Run cqmakedb to create a CodeQuery database out of the cscope and ctags databases, like this:</p> <pre>cqmakedb -s ./myproject.db -c ./cscope.out -t ./tags -p</pre> 
<p>6.Open myproject.db using the CodeQuery GUI tool by running the following. Wild card search (* and ?) supported if Exact Match is switched off. Or use cqsearch, the CLI-version of CodeQuery (type cqsearch -h for more info).</p> <pre>codequery</pre> <h2>COPYRIGHT</h2>
<p>Copyright 2013-2015 ruben2020 <i>https://github.com/ruben2020/</i></p>
<p>Website: <i>https://github.com/ruben2020/codequery</i></p> <h2>AUTHOR</h2>
<p>This manual page was written by ChangZhuo Chen <i>&lt;</i><i>czchen@debian.org</i><i>&gt;</i> for the <b>Debian GNU/Linux system</b> (but may be used by others).</p>
