---
title: "Sisimai::Mail::Mbox(3)"
name: "sisimai-mail-mbox"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-mail-mbox/"
description: "Sisimai::Mail::Mbox – Mailbox reader"
---

<p>Sisimai::Mail::Mbox – Mailbox reader</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Mail::Mbox;
    my $mailbox = Sisimai::Mail::Mbox-&gt;new('/var/spool/mail/root');
    while( my $r = $mailbox-&gt;read ) {
        print $r;   # print contents of each mail in mbox
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Mail::Mbox&quot; is a mailbox file (UNIX mbox) reader.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>new(path to mbox)</b>&quot;</h3>
<p>new() method is a constructor of &quot;Sisimai::Mail::Mbox&quot;</p>

<pre>    my $mailbox = Sisimai::Mail::Mbox-&gt;new('/var/mail/root');
</pre> <h2>INSTANCE METHODS</h2> <h3>&quot;<b>dir()</b>&quot;</h3>
<p>dir() method returns the directory name of the UNIX mbox</p>

<pre>    print $mailbox-&gt;dir;   # /var/mail
</pre> <h3>&quot;<b>path()</b>&quot;</h3>
<p>path() meethod returns the path to the mbox.</p>

<pre>    print $mailbox-&gt;path;   # /var/mail/root
</pre> <h3>&quot;<b>file()</b>&quot;</h3>
<p>file() method returns the file name of the mbox.</p>

<pre>    print $mailbox-&gt;file;   # root
</pre> <h3>&quot;<b>size()</b>&quot;</h3>
<p>size() method returns the file size of the mbox.</p>

<pre>    print $mailbox-&gt;size;   # 94515
</pre> <h3>&quot;<b>offset()</b>&quot;</h3>
<p>offset() method returns the offset position for seeking the mbox. The value of &quot;offset&quot; is a bytes which have already read.</p>

<pre>    print $mailbox-&gt;offset;   # 0
</pre> <h3>&quot;<b>handle()</b>&quot;</h3>
<p>handle() method returns file handle object &quot;IO::File&quot; of the mbox.</p>

<pre>    $mailbox-&gt;handle-&gt;close;
</pre> <h3>&quot;<b>read()</b>&quot;</h3>
<p>read() method works as an iterator for reading each email in the mbox.</p>

<pre>    my $mailbox = Sisimai::Mail-&gt;new('/var/mail/neko');
    while( my $r = $mailbox-&gt;read ) {
        print $r;   # print each email in /var/mail/neko
    }
</pre> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2016,2018,2019,2021,2024,2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
