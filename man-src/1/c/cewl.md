---
title: "cewl(1)"
name: "cewl"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cewl/"
description: "cewl – custom word list generator"
---

<p><b>cewl </b>- custom word list generator</p> <h2>SYNOPSIS</h2>
<pre><code>cewl [OPTION] ... URL</code></pre><h2>DESCRIPTION</h2>
<p>CeWL (Custom Word List generator) is a ruby app which spiders a given <i>URL</i>, up to a specified depth, and returns a list of words which can then be used for password crackers such as John the Ripper. Optionally, CeWL can follow external links.</p>
<p>CeWL can also create a list of email addresses found in mailto links. These email addresses can be used as usernames in brute force actions.</p>
<p>CeWL is pronounced &quot;cool&quot;.</p> <h2>OPTIONS</h2>
<p>General options</p> <dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Show help.</dd> 
<dt><b><b>-k</b>, <b>--keep</b></b></dt> 
<dd>Keep the downloaded file.</dd> 
<dt><b><b>-d</b> &lt;x&gt;, <b>--depth</b> &lt;x&gt;</b></dt> 
<dd>Depth to spider to, default 2.</dd> 
<dt><b><b>-m</b>, <b>--min_word_length</b></b></dt> 
<dd>Minimum word length, default 3.</dd> 
<dt><b><b>-o</b>, <b>--offsite</b></b></dt> 
<dd>Let the spider visit other sites.</dd> 
<dt><b><b>--exclude</b></b></dt> 
<dd>A file containing a list of paths to exclude.</dd> 
<dt><b><b>--allowed</b></b></dt> 
<dd>A regex pattern that path must match to be followed.</dd> 
<dt><b><b>-w</b>, <b>--write</b></b></dt> 
<dd>Write the output to the file.</dd> 
<dt><b><b>-u</b>, <b>--ua</b> &lt;agent&gt;</b></dt> 
<dd>User agent to send.</dd> 
<dt><b><b>-n</b>, <b>--no-words</b></b></dt> 
<dd>Don't output the wordlist.</dd> 
<dt><b><b>-g</b> &lt;x&gt;, <b>--groups</b> &lt;x&gt;</b></dt> 
<dd>Return groups of words as well.</dd> 
<dt><b><b>--lowercase</b></b></dt> 
<dd>Lowercase all parsed words.</dd> 
<dt><b><b>--with-numbers</b></b></dt> 
<dd>Accept words with numbers in as well as just letters.</dd> 
<dt><b><b>--convert-umlauts</b></b></dt> 
<dd>Convert common ISO-8859-1 (Latin-1) umlauts (ä-ae, ö-oe, ü-ue, ß-ss).</dd> 
<dt><b><b>-a</b>, <b>--meta</b></b></dt> 
<dd>Include meta data.</dd> 
<dt><b><b>--meta_file</b> file</b></dt> 
<dd>Output file for meta data.</dd> 
<dt><b><b>-e</b>, <b>--email</b></b></dt> 
<dd>Include email addresses.</dd> 
<dt><b><b>--email_file</b> &lt;file&gt;</b></dt> 
<dd>Output file for email addresses.</dd> 
<dt><b><b>--meta-temp-dir</b> &lt;dir&gt;</b></dt> 
<dd>The temporary directory used by exiftool when parsing files, default /tmp.</dd> 
<dt><b><b>-c</b>, <b>--count</b></b></dt> 
<dd>Show the count for each word found.</dd> 
<dt><b><b>-v</b>, <b>--verbose</b></b></dt> 
<dd>Verbose.</dd> 
<dt><b><b>--debug</b></b></dt> 
<dd>Extra debug information.</dd>
</dl> <p>Authentication</p> <dl> 
<dt><b><b>--auth_type</b></b></dt> 
<dd>Digest or basic.</dd> 
<dt><b><b>--auth_user</b></b></dt> 
<dd>Authentication username.</dd> 
<dt><b><b>--auth_pass</b></b></dt> 
<dd>Authentication password.</dd>
</dl> <p>Proxy Support</p> <dl> 
<dt><b><b>--proxy_host</b></b></dt> 
<dd>Proxy host.</dd> 
<dt><b><b>--proxy_port</b></b></dt> 
<dd>Proxy port, default 8080.</dd> 
<dt><b><b>--proxy_username</b></b></dt> 
<dd>Username for proxy, if required.</dd> 
<dt><b><b>--proxy_password</b></b></dt> 
<dd>Password for proxy, if required.</dd>
</dl> <p>Headers</p> <dl> 
<dt><b><b>--header</b>, <b>-H</b></b></dt> 
<dd>In format name:value - can pass multiple.</dd>
</dl> <dl> 
<dt><b>&lt;url&gt;</b></dt> 
<dd>The site to spider.</dd>
</dl> <h2>TIP</h2>
<p>Sometimes, CeWL will return nothing. Use <b>-v</b> option to see the issue causing no output. E.g.: if '$ <b>cewl</b> http://example.org' is redirected to https://example.org, <b>cewl</b> will keep a silent.</p> <h2>BUGS</h2>
<p>Someone has reported that the spider misses some pages which are have querystrings on them. This issue isn't confirmed.</p> <h2>SEE ALSO</h2>
<p>fab-<b>cewl</b>(1)</p> <h2>AUTHOR</h2>
<p>The CeWL was written by Robin Wood &lt;robin@digi.ninja&gt;.</p>
<p>This manual page was written by Joao Eriberto Mota Filho &lt;eriberto@debian.org&gt; for the Debian project (but may be used by others).</p>
