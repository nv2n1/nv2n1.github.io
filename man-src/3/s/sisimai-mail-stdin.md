---
title: "Sisimai::Mail::STDIN(3)"
name: "sisimai-mail-stdin"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-mail-stdin/"
description: "Sisimai::Mail::STDIN – Mailbox reader"
---

<p>Sisimai::Mail::STDIN – Mailbox reader</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Mail::STDIN;
    my $mailbox = Sisimai::Mail::STDIN-&gt;new();
    while( my $r = $mailbox-&gt;read ) {
        print $r;   # print data read from STDIN
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Mail::STDIN&quot; read email data from Standard-In</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>new()</b>&quot;</h3>
<p>new() method is a constructor of &quot;Sisimai::Mail::STDIN&quot;</p>

<pre>    my $mailbox = Sisimai::Mail::STDIN-&gt;new();
</pre> <h2>INSTANCE METHODS</h2> <h3>&quot;<b>path()</b>&quot;</h3>
<p>path() metehod returns a fixed string &quot;&quot;&lt;STDIN&quot;&quot;&gt;</p>

<pre>    print $mailbox-&gt;path;   # &quot;&lt;STDIN&gt;&quot;
</pre> <h3>&quot;<b>size()</b>&quot;</h3>
<p>size() method returns the data size which has been read</p>

<pre>    print $mailbox-&gt;size;   # 2202
</pre> <h3>&quot;<b>offset()</b>&quot;</h3>
<p>offset() method returns the offset position for seeking the mbox. The value of &quot;offset&quot; is a bytes which have already read.</p>

<pre>    print $mailbox-&gt;offset;   # 0
</pre> <h3>&quot;<b>handle()</b>&quot;</h3>
<p>handle() method returns file handle object &quot;IO::Handle&quot; of the mbox.</p>

<pre>    $mailbox-&gt;handle;
</pre> <h3>&quot;<b>read()</b>&quot;</h3>
<p>read() method works as an iterator for reading each email in the mbox.</p>

<pre>    my $mailbox = Sisimai::Mail-&gt;new();
    while( my $r = $mailbox-&gt;read ) {
        print $r;   # print data read from STDIN
    }
</pre> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2016,2018-2021,2024,2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
