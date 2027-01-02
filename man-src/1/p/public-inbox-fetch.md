---
title: "public-inbox-fetch(1)"
name: "public-inbox-fetch"
section: "1"
letter: "p"
url: "/docs/linux/man/1-public-inbox-fetch/"
description: "public-inbox-fetch – \"git fetch\" wrapper for v2 inbox mirrors"
---

<p>public-inbox-fetch – &quot;git fetch&quot; wrapper for v2 inbox mirrors</p> <h2>SYNOPSIS</h2>
<pre><code>public-inbox-fetch [--exit-code] -C INBOX_DIR</code></pre><h2>DESCRIPTION</h2>
<p>public-inbox-fetch updates git storage of public-inbox mirrors. With v2 inboxes, it allows detection of new epochs and avoids unnecessary traffic on old epochs.</p>
<p>public-inbox-fetch does not use nor require any configuration files of its own.</p>
<p>It does not run <b>public-inbox-index</b>(1), making it suitable for maintaining git-only backups.</p>
<p>For v2 inboxes, it will maintain &quot;$INBOX_DIR/manifest.js.gz&quot; file to speed up future invocations. It always safe to remove manifest.js.gz, it is merely an optimization and will be restored on the next invocation.</p>
<p>To prevent fetches on any v2 epoch, use <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1) to remove write permissions to the top-level of the epoch. For example, to disable fetches on epoch 4:</p>

<pre>        chmod a-w $INBOX_DIR/git/4.git
</pre>
<p>If you wish to re-enable fetches to the epoch:</p>

<pre>        chmod u+w $INBOX_DIR/git/4.git
</pre> <h2>OPTIONS</h2>
<dl> 
<dt>-q</dt> 
 
<dt>--quiet</dt> 
<dd>Quiets down progress messages, also passed to <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1).</dd> 
<dt>-T REMOTE</dt> 
 
<dt>--try-remote REMOTE</dt> 
<dd>Try a given remote name instead of &quot;origin&quot; or &quot;_grokmirror&quot;. May be specified more than once. <p>Default: &quot;origin&quot;, &quot;_grokmirror&quot;</p> </dd> 
<dt>--exit-code</dt> 
<dd>Exit with 127 if no updates are done. This can be used in shell scripts to avoid invoking <b>public-inbox-index</b>(1) when there are no updates:  <pre>        public-inbox-fetch -q --exit-code &amp;&amp; public-inbox-index
        test $? -eq 0 || exit $?
    </pre> </dd> 
<dt>-v</dt> 
 
<dt>--verbose</dt> 
<dd>Increases verbosity, also passed to <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1).</dd> 
<dt>--torsocks=auto|no|yes</dt> 
 
<dt>--no-torsocks</dt> 
<dd>Whether to wrap <b><a href="/docs/linux/man/1-git/">git</a></b>(1) and <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) commands with <b><a href="/docs/linux/man/1-torsocks/">torsocks</a></b>(1). <p>Default: &quot;auto&quot;</p> </dd>
</dl> <h2>EXIT CODES</h2>
<dl> 
<dt>127</dt> 
<dd>no updates when &quot;--exit-code&quot; is used above</dd>
</dl>
<p>public-inbox-fetch will also exit with curl &quot;EXIT CODES&quot; in <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) as documented in the <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) manpage (e.g. 7 when curl cannot reach a host). Likewise, <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1) failures are also propagated to the user.</p> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>public-inbox-index</b>(1), <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1)</p>
