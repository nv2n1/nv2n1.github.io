---
title: "Sisimai::String(3)"
name: "sisimai-string"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-string/"
description: "Sisimai::String – String related class"
---

<p>Sisimai::String – String related class</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::String;
    my $s = 'envelope-sender@example.jp';
    my $r = 'envelope-recipient@example.org';
    my $t = time();
    print Sisimai::String-&gt;is_8bit(\'猫');     # 1
    print Sisimai::String-&gt;sweep(' neko cat ');# 'neko cat'
    print Sisimai::String-&gt;to_utf8('^[$BG-^[(B', 'iso-2022-jp');  # 猫
    print Sisimai::String-&gt;to_plain('&lt;html&gt;neko&lt;/html&gt;');   # neko</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::String&quot; provide utilities for dealing various strings</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>is_8bit(Reference to String)</b>&quot;</h3>
<p>is_8bit() method checks the argument include any 8bit character or not.</p>

<pre>    print Sisimai::String-&gt;is_8bit(\'cat');  # 0;
    print Sisimai::String-&gt;is_8bit(\'ねこ'); # 1;
</pre> <h3>&quot;<b>sweep(String)</b>&quot;</h3>
<p>sweep() method clean the argument string up: remove trailing spaces, squeeze spaces.</p>

<pre>    print Sisimai::String-&gt;sweep(' cat neko ');  # 'cat neko';
    print Sisimai::String-&gt;sweep(' nyaa   !!');  # 'nyaa !!';
</pre>
<p>&quot;aligned&quot; method checks if each element of the 2nd argument is aligned in the 1st argument or not.</p>

<pre>    my $v = 'Final-Recipient: rfc822; &lt;nekochan@example.jp&gt;';
    print Sisimai::String-&gt;aligned(\$v, ['rfc822', '&lt;', '@', '&gt;']);  # 1
    print Sisimai::String-&gt;aligned(\$v, [' &lt;', '@', 'rfc822']);      # 0
    print Sisimai::String-&gt;aligned(\$v, ['example', '@', 'neko']);   # 0
</pre> <h3>&quot;<b>to_plain(Reference to String, [Loose Check])</b>&quot;</h3>
<p>&quot;to_plain&quot; method converts given string as an HTML to the plain text.</p>

<pre>    my $v = '&lt;html&gt;neko&lt;/html&gt;';
    print Sisimai::String-&gt;to_plain($v);    # neko
</pre> <h3>&quot;<b>to_utf8(Reference to String, [Encoding])</b>&quot;</h3>
<p>&quot;to_utf8&quot; method converts given string to UTF-8.</p>

<pre>    my $v = '^[$BG-^[(B';   # ISO-2022-JP
    print Sisimai::String-&gt;to_utf8($v, 'iso-2022-jp');  # 猫
</pre> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2016,2018,2019,2021-2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
