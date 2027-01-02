---
title: "session-token(1)"
name: "session-token"
section: "1"
letter: "s"
url: "/docs/linux/man/1-session-token/"
description: "session-token – command-line script for generating session tokens"
---

<p>session-token – command-line script for generating session tokens</p> <h2>USAGE</h2>
<pre>    $ session-token
    ATXOpAxCu57sVZvoBiWgHg
    $ session-token --entropy 256
    hk0No9bjuknBxmpIujW3bZvnFmryTvEbTPNitd8L9kC
    $ session-token --length 5 --alphabet ACGT --num 3
    GAATT
    ACCAT
    AATTG
    ## If you don't know how many tokens you need at the start of the pipeline...
    $ session-token --infinity | ... | head
</pre> <h2>DESCRIPTION</h2>
<p>This module came about because I found myself frequently running the following command:</p>

<pre>    $ perl -MSession::Token -E 'say Session::Token-&gt;new-&gt;get'
    YwXYXGLMMnudk33MbClseQ
</pre>
<p>Before I wrote Session::Token I used to run the following command:</p>

<pre>    $ openssl rand -base64 16
    fjxhL/LmZEUQ+NCldQbHgA==
</pre>
<p>They both perform essentially the same task however &quot;session-token&quot; has various advantages:</p>
<p>It is more flexible regarding the alphabet used since it supports any alphabet that Session::Token does via the &quot;--alphabet&quot; switch. Its default alphabet is the (IMO) nice base-62 versus &quot;openssl rand&quot;'s base-64.</p>
<p>It can efficiently generate a large number of random tokens with the &quot;--num&quot; switch. Calling &quot;openssl rand&quot; for each token would fork a lot of processes and open and read from &quot;/dev/urandom&quot; in each one.</p>
<p>If cross-platform determinism is required, the &quot;--seed&quot; or &quot;--null-seed&quot; switches are available and they don't require seed files or anything. Note that you should only use these switches for benchmarks or simulations and never for applications requiring secure randomness since the generated sequence of tokens will be the same for each run.</p>
<p>&quot;openssl rand&quot; does some weirdness with reading from/writing to the &quot;~/.rnd&quot; file in your home directory as a potential entropy source/store. &quot;session-token&quot; will always fail noisily if it can't read from &quot;/dev/urandom&quot;.</p>
<p>Finally, &quot;session-token&quot; is easier to remember and type don't you think?</p> <h2>SEE ALSO</h2>
<p>App-Session-Token github repo &lt;https://github.com/hoytech/App-Session-Token&gt;</p>
<p>Session::Token</p> <h2>AUTHOR</h2>
<p>Doug Hoyte, &quot;&lt;doug@hcsw.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2014-2016 Doug Hoyte.</p>
<p>This module is licensed under the same terms as perl itself.</p>
