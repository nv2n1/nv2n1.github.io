---
title: "Sisimai::Mail::Maildir(3)"
name: "sisimai-mail-maildir"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-mail-maildir/"
description: "Sisimai::Mail::Maildir – Mailbox reader"
---

<p>Sisimai::Mail::Maildir – Mailbox reader</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Mail::Maildir;
    my $maildir = Sisimai::Mail::Maildir-&gt;new('/home/neko/Maildir/new');
    while( my $r = $maildir-&gt;read ) {
        print $r;   # print contents of the mail in the Maildir/
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Mail::Maildir&quot; is a reader for getting contents of each email in the Maildir/ directory.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>new(path to Maildir/)</b>&quot;</h3>
<p>new() method is a constructor of &quot;Sisimai::Mail::Maildir&quot;</p>

<pre>    my $maildir = Sisimai::Mail::Maildir-&gt;new('/home/neko/Maildir/new');
</pre> <h2>INSTANCE METHODS</h2> <h3>&quot;<b>dir()</b>&quot;</h3>
<p>dir() method returns the path to Maildir/</p>

<pre>    print $maildir-&gt;dir;   # /home/neko/Maildir/new/
</pre> <h3>&quot;<b>path()</b>&quot;</h3>
<p>path() method returns the path to each email in Maildir/</p>

<pre>    print $maildir-&gt;path;   # /home/neko/Maildir/new/1.eml
</pre> <h3>&quot;<b>file()</b>&quot;</h3>
<p>file() method returns the current file name of the Maildir.</p>

<pre>    print $maildir-&gt;file;
</pre> <h3>&quot;<b>size()</b>&quot;</h3>
<p>size() method returns the amount of email size which has been read</p>

<pre>    print $maildir-&gt;size;
</pre> <h3>&quot;<b>offset()</b>&quot;</h3>
<p>offset() method returns the number of emails which have been read in the Maildir/</p>

<pre>    $maildir-&gt;offset;   # 2
</pre> <h3>&quot;<b>handle()</b>&quot;</h3>
<p>handle() meethod returns file handle object &quot;IO::Dir&quot; of the Maildir.</p>

<pre>    $maildir-&gt;handle-&gt;close;
</pre> <h3>&quot;<b>read()</b>&quot;</h3>
<p>read() method works as an iterator for reading each email in the Maildir.</p>

<pre>    my $maildir = Sisimai::Mail-&gt;new('/home/neko/Maildir/new');
    while( my $r = $mailbox-&gt;read ) {
        print $r;   # print each email in /home/neko/Maildir/new
    }
</pre> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2016,2018-2021,2024,2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
