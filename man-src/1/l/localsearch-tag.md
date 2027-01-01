---
title: "localsearch-tag(1)"
name: "localsearch-tag"
section: "1"
letter: "l"
url: "/docs/linux/man/1-localsearch-tag/"
description: "localsearch-tag – Add, remove and list tags."
---

<p>localsearch-tag – Add, remove and list tags.</p> <h2>SYNOPSIS</h2>
<pre><code>localsearch tag FILE [-l &lt;limit&gt;] [-o &lt;offset&gt;] [-r]
localsearch tag -t [-s] [-r] FILE
localsearch tag -a &lt;TAG&gt; [-e &lt;description&gt;]
localsearch tag -d &lt;TAG&gt;</code></pre><h2>DESCRIPTION</h2>
<p>List tags for local files or by the tag labels themselves if -t is used.</p>
<p>It’s also possible to manage tags with the -a and and -d options.</p>
<p>The <i>FILE</i> argument can be either a local path or a URI. It also does not have to be an absolute path.</p> <h2>OPTIONS</h2>
<p><b>-t, --list</b></p>
<p>List all tags. Results include the number of files associated with that tag and the tag’s unique identifier. You can show the files associated with each tag by using --show-files.</p>
<p><b>-s, --show-files</b></p>
<p>Show the files associated with each tag. This option is ONLY available WITH the <b>--list</b> option.</p>
<p><b>-a, --add=TAG</b></p>
<p>Add a tag with the name <i>TAG</i>. If no <i>FILE</i> argument is specified, the tag is simply created (if it didn’talready exist) and no files are associated with it.</p>
<p><b>-d, --delete=TAG</b></p>
<p>Delete a tag with the name <i>TAG</i>. If no <i>FILE</i> argument is specified, the tag is deleted for ALL files.</p>
<p><b>-e, --description=STRING</b></p>
<p>This option ONLY applies when using <b>--add</b> and provides a description to go with the tag label according to <i>STRING</i>.</p>
<p><b>-l, --limit=N</b></p>
<p>Limit search to N results. The default is 512.</p>
<p><b>-o, --offset=N</b></p>
<p>Offset the search results by N. For example, start at item number 10 in the results. The default is 0.</p>
 <pre>$ localsearch tag -s -t banana</pre> <p>Should show files in the database that have both the <i>banana</i> tag.</p> <h2>SEE ALSO</h2>
<p><b>localsearch search</b>(1), <b>localsearch info</b>(1).</p>
