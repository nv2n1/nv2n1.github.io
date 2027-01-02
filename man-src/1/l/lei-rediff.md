---
title: "lei-rediff(1)"
name: "lei-rediff"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-rediff/"
description: "lei-rediff – regenerate a diff with different options"
---

<p>lei-rediff – regenerate a diff with different options</p> <h2>SYNOPSIS</h2>
<p>lei rediff [OPTIONS] LOCATION [LOCATION...]</p><pre><code>lei rediff [OPTIONS] (--stdin|-)</code></pre><h2>DESCRIPTION</h2>
<p>Read a message from &quot;LOCATION&quot; or stdin and regenerate its diff with the specified <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) options. This is useful if you want to change the display of the original patch (e.g., increasing context, coloring moved lines differently, or using an external diff viewer).</p>
<p>It relies on the contents of the .git directory of your current project working tree. In other words, it works anywhere <b><a href="/docs/linux/man/1-git-am/">git-am</a></b>(1) works. Otherwise, &quot;--git-dir=&quot; may be specified any number of times to add repositories to build blob data from.</p> <h2>OPTIONS</h2>
<p>In addition to many <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) options (e.g. &quot;-W&quot;, &quot;-w&quot;, &quot;-U $LINES&quot;) the following options are supported:</p>
<dl> 
<dt>--stdin</dt> 
<dd>Read message from stdin. This is implicit if no arguments are given and stdin is a pipe or regular file. <p>For users of text editors and pagers capable of piping its buffer to arbitrary commands, it is useful to pipe a patch email to &quot;lei rediff&quot; before piping it to <b><a href="/docs/linux/man/1-git-am/">git-am</a></b>(1). The output of &quot;lei rediff&quot; is compatible with &quot;git am&quot; if its input was a patch email.</p> </dd> 
<dt>--drq[=COUNT]</dt> 
<dd>De-Re-Quote. De-quotes the input and re-quotes (the output). Removes COUNT levels of &quot;&gt; &quot; email reply prefixes and re-adds them upon regenerating the diff. <p>This switch is intended as a convenience for running inside a pipe-capable text editor when writing replies to a patch email. Note: this may over-add &quot;&gt; &quot; prefixes if some input lines are missing &quot;&gt; &quot; prefixes.</p> <p>COUNT is 1 if unspecified; in other words, &quot;--drq=1&quot; and &quot;--drq&quot; are equivalent.</p> <p>It implies &quot;--quiet&quot; unless &quot;--verbose&quot; is specified since text editors tend to combine stderr with stdout.</p> </dd> 
<dt>--dequote-only[=COUNT]</dt> 
<dd>Like &quot;--drq&quot;, but does not re-add quote prefixes to the output. <p>This can be useful for feeding a hunk to <b><a href="/docs/linux/man/1-git-apply/">git-apply</a></b>(1) or <b><a href="/docs/linux/man/1-patch/">patch</a></b>(1) while writing a reply or further processing by another diff viewer.</p> <p>Unlike &quot;--drq&quot;, it does NOT imply &quot;--quiet&quot;.</p> </dd> 
<dt>--git-dir=DIR</dt> 
<dd>Specify an additional .git/ directory to scan. This option may be given multiple times. <p>Default: the output of &quot;git rev-parse --git-dir&quot;</p> </dd> 
<dt>--no-cwd</dt> 
<dd>Do not look in the git repository of the current working directory.</dd> 
<dt>-q</dt> 
 
<dt>--quiet</dt> 
<dd>Suppress progress output.</dd> 
<dt>-v</dt> 
 
<dt>--verbose</dt> 
<dd>Provide more feedback on stderr.</dd>
</dl>
<p>The options below, described in <b>lei-q</b>(1), are also supported.</p>
<dl> 
<dt>--[no-]remote</dt> 
 
<dt>--no-local</dt> 
 
<dt>--no-external</dt> 
 
<dt>--no-import-remote</dt> 
 
<dt>--torsocks=auto|no|yes, --no-torsocks</dt> 
 
<dt>--proxy=PROTOCOL://HOST[:PORT]</dt> 

</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-q</b>(1), <b>lei-blob</b>(1), <b>lei-p2q</b>(1)</p>
