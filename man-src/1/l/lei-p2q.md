---
title: "lei-p2q(1)"
name: "lei-p2q"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-p2q/"
description: "lei-p2q – use a patch to generate a lei-q query"
---

<p>lei-p2q – use a patch to generate a lei-q query</p> <h2>SYNOPSIS</h2>
<pre><code>lei p2q [OPTIONS] (FILE|COMMIT)
lei p2q [OPTIONS] (--stdin|-)</code></pre><h2>DESCRIPTION</h2>
<p>Given a patch, create a query that can be fed on stdin to <b>lei-q</b>(1). This is useful for mapping the patch to associated messages of an inbox.</p>
<p>The patch can be provided on stdin or as a file. Alternatively, when an argument is given that does not point to an existing file, it is taken as a reference to a commit in the current git repository, and <b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1) is used to generate the patch.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-w PREFIX[,PREFIX]</dt> 
 
<dt>--want=PREFIX[,PREFIX]</dt> 
<dd>Search prefixes to use. &quot;dfpost&quot; (post-image git blob ID) and &quot;dfn&quot; (file names from the diff) are the most useful. Other available values are &quot;dfa&quot;, &quot;dfb&quot;, &quot;dfctx&quot;, &quot;dfhh&quot;, and &quot;dfpre&quot;. <p>Appending an integer to &quot;dfpost&quot; or &quot;dfpre&quot; indicates a minimum ID length, and the generated query will be for that value up through the default abbreviation length. For example, if the repository's &quot;core.abbrev&quot; is set to &quot;auto&quot; and git calculates the default abbreviation length as 7, &quot;dfpost6&quot; will expand a post-image blob ID of e7b4b32 (seven characters) into &quot;dfpost:e7b4b32 OR dfpost:e7b4b3&quot;.</p> <p>This option may be given multiple times.</p> <p>Default: &quot;dfpost7&quot;</p> </dd> 
<dt>--stdin</dt> 
<dd>Read message from stdin. This is implicit if no arguments are given and stdin is a pipe or regular file.</dd> 
<dt>--debug</dt> 
<dd>Dump output that shows the information collected for every prefix. This information can be useful for seeing how a patch is processed, but the format should not be considered stable.</dd> 
<dt>--uri</dt> 
<dd>URI escape output for interacting with HTTP(S) public-inbox instances.</dd> 
<dt>-q</dt> 
 
<dt>--quiet</dt> 
<dd>Suppress feedback messages.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>  # to search for all threads which touch a given thread:
  lei p2q $COMMIT_OID | lei q -t -o /tmp/results
  # to view results on a remote HTTP(S) public-inbox instance
  $BROWSER https://example.com/pub-inbox/?q=$(lei p2q --uri $COMMIT_OID)
  # to view unapplied patches for a given $FILE from the past year:
  echo \( rt:last.year.. AND dfn:$FILE \) AND NOT \( \
        $(git log -p --pretty=mboxrd --since=last.year $FILE |
                lei p2q -F mboxrd )
        \) | lei q -o /tmp/unapplied
</pre> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-q</b>(1)</p>
