---

title: "git-ignore-io(1)"
name: "git-ignore-io"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-ignore-io/"
description: "git-ignore-io – Get sample gitignore file"
---

<p><b>git-ignore-io</b> - Get sample gitignore file</p> <h2>SYNOPSIS</h2>
<pre><code>git ignore-io [&lt;OPTIONS&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Get sample gitignore file from gitignore.io <i>https://www.toptal.com/developers/gitignore/</i></p> <h2>OPTIONS</h2>
<p>&lt;OPTIONS&gt;</p>
<p>-a, --append &lt;types&gt;... <br/> Append new .gitignore content to .gitignore under the current directory</p>
<p>-r, --replace &lt;types&gt;... <br/> Export new .gitignore to the current directory (The old one will be replaced)</p>
<p>-l, --list-in-table <br/> Print available types in table format</p>
<p>-L, --list-alphabetically <br/> Print available types in alphabetical order</p>
<p>-s, --search &lt;word&gt; <br/> Search word in available types</p>
<p>-t, --show-update-time <br/> Show the last modified time of ~/.gi_list (where the list of available types is stored)</p>
<p>-u, --update-list <br/> Update ~/.gi_list</p> <h2>EXAMPLES</h2>
<p>Show sample gitignore file for vim</p>
<dl> 
 
<dd> <pre>$ git ignore-io vim
    # Created by https://www.toptal.com/developers/gitignore/api/vim
    ### Vim ###
    [._]*.s[a-w][a-z]
    [._]s[a-w][a-z]
    *.un~
    Session.vim
    .netrwhist
    *~</pre> </dd> 
 

</dl>
<p>Append sample gitignore for Vim and Python to .gitignore in current directory.</p>
<dl> 
 
<dd> <pre>$ git ignore-io -a vim python</pre> </dd> 
 

</dl>
<p>Show all available types</p>
<dl> 
 
<dd> <pre>$ git ignore-io -l
    actionscript             ada                      agda                     android                  anjuta
    appceleratortitanium     appcode                  appengine                archives                 archlinuxpackages
    autotools                basercms                 bazel                    bluej                    bower
    bricxcc                  c                        c++                      cakephp                  carthage
    ......</pre> </dd> 
 

</dl>
<p>Search ja in all available types</p>
<dl> 
 
<dd> <pre>$ git ignore-io -s ja
    django
    jabref
    java
    ninja</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Lee-W <i>weilee.rx@gmail.com</i></p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
