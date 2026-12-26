---

title: "git-ignore(1)"
name: "git-ignore"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-ignore/"
description: "git-ignore – Add .gitignore patterns"
---

<p><b>git-ignore</b> - Add .gitignore patterns</p> <h2>SYNOPSIS</h2>
<pre><code>git-ignore [&lt;context&gt;] [&lt;pattern&gt; [&lt;pattern&gt;]...]</code></pre><h2>DESCRIPTION</h2>
<p>Adds the given _pattern_s to a .gitignore file if it doesn't already exist.</p> <h2>OPTIONS</h2>
<p>&lt;context&gt;</p>
<p>-l, --local</p>
<p>Sets the context to the .gitignore file in the current working directory. (default)</p>
<p>-g, --global</p>
<p>Sets the context to the global gitignore file for the current user.</p>
<p>-p, --private</p>
<p>Sets the context to the private exclude file for the repository (<b>.git/info/exclude</b>).</p>
<p>&lt;pattern&gt;</p>
<p>A space delimited list of patterns to append to the file in context.</p> <h3>PATTERN FORMAT</h3>
<p>Pattern format as described in the git manual</p>
<ul> <li>A blank line matches no files, so it can serve as a separator for readability. To append a blank line use empty quotes &quot;&quot;.</li> <li>A line starting with # serves as a comment. For example, &quot;# This is a comment&quot;</li> <li>An optional prefix ! which negates the pattern; any matching file excluded by a previous pattern will become included again. If a negated pattern matches, this will override lower precedence patterns sources. To use an exclamation ! as command line argument it is best placed between single quotes ''. For example, '!src'</li> <li>If the pattern ends with a slash, it is removed for the purpose of the following description, but it would only find a match with a directory. In other words, foo/ will match a directory foo and paths underneath it, but will not match a regular file or a symbolic link foo (this is consistent with the way how pathspec works in general in git).</li> <li>If the pattern does not contain a slash /, git treats it as a shell glob pattern and checks for a match against the pathname relative to the location of the .gitignore file (relative to the top level of the work tree if not from a .gitignore file).</li> <li>Otherwise, git treats the pattern as a shell glob suitable for consumption by <a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3) with the FNM_PATHNAME flag: wildcards in the pattern will not match a / in the pathname. For example, &quot;Documentation/*.html&quot; matches &quot;Documentation/git.html&quot; but not &quot;Documentation/ppc/ppc.html&quot; or &quot;tools/perf/Documentation/perf.html&quot;.</li> <li>A leading slash matches the beginning of the pathname. For example, &quot;/*.c&quot; matches &quot;cat-file.c&quot; but not &quot;mozilla-sha1/sha1.c&quot;.</li>
</ul>
<dl> 
 

</dl> <h2>EXAMPLES</h2>
<p>All arguments are optional so calling git-ignore alone will display first the global then the local gitignore files:</p>
<dl> 
 
<dd> <pre>$ git ignore
Global gitignore: /home/alice/.gitignore
# Numerous always-ignore extensions
*.diff
*.err
*.orig
*.rej
*.swo
*.swp
*.vi
*~
*.sass-cache
# OS or Editor folders
.DS_Store
.Trashes
._*
Thumbs.db
---------------------------------
Local gitignore: .gitignore
.cache
.project
.settings
.tmproj
nbproject</pre> </dd> 
 

</dl>
<p>If you only want to see the global context use the --global argument (for local use --local):</p>
<dl> 
 
<dd> <pre>$ git ignore
Global gitignore: /home/alice/.gitignore
.DS_Store
.Trashes
._*
Thumbs.db</pre> </dd> 
 

</dl>
<p>To quickly append a new pattern to the default/local context simply:</p>
<dl> 
 
<dd> <pre>$ git ignore *.log
Adding pattern(s) to: .gitignore
... adding '*.log'</pre> </dd> 
 

</dl>
<p>You can now configure any patterns without ever using an editor, with a context and pattern arguments: The resulting configuration is also returned for your convenience.</p>
<dl> 
 
<dd> <pre>$ git ignore --local &quot;&quot; &quot;# Temporary files&quot; *.tmp &quot;*.log&quot; tmp/*  &quot;&quot; &quot;# Files I'd like to keep&quot; '!work'  &quot;&quot;
Adding pattern(s) to: .gitignore
... adding ''
... adding '# Temporary files'
... adding 'index.tmp'
... adding '*.log'
... adding 'tmp/*'
... adding ''
... adding '# Files I'd like to keep'
... adding '!work'
... adding ''
Local gitignore: .gitignore
# Temporary files
index.tmp
*.log
# Files I'd like to keep
!work</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Tj Holowaychuk &lt;<i>tj@vision-media.ca</i>&gt; and Tema Bolshakov &lt;<i>tweekane@gmail.com</i>&gt; and Nick Lombard &lt;<i>github@jigsoft.co.za</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
