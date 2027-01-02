---
title: "Sisimai::Mail::Memory(3)"
name: "sisimai-mail-memory"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-mail-memory/"
description: "Sisimai::Mail::Memory – Mailbox reader"
---

<p>Sisimai::Mail::Memory – Mailbox reader</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Mail::Memory;
    my $mailtxt = 'From Mailer-Daemon ...';
    my $mailobj = Sisimai::Mail::Memory-&gt;new(\$mailtxt);
    while( my $r = $mailobj-&gt;read ) {
        print $r;   # print contents of each mail in the mailbox or Maildir/
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Mail::Memory&quot; is a class for reading a mailbox, files in Maildir/ from the value of the specified variable.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>new(\$scalar)</b>&quot;</h3>
<p>new() method is a constructor of &quot;Sisimai::Mail::Memory&quot;</p>

<pre>    my $mailtxt = 'From Mailer-Daemon ...';
    my $mailobj = Sisimai::Mail::Memory-&gt;new(\$mailtxt);
</pre> <h2>INSTANCE METHODS</h2> <h3>&quot;<b>path()</b>&quot;</h3>
<p>path() method returns a fixed string &quot;&quot;&lt;MEMORY&quot;&quot;&gt;</p>

<pre>    print $mailbox-&gt;path;   # &quot;&lt;MEMORY&gt;&quot;
</pre> <h3>&quot;<b>size()</b>&quot;</h3>
<p>size() method returns a memory size of the mailbox</p>

<pre>    print $mailobj-&gt;size;   # 94515
</pre> <h3>&quot;<b>payload()</b>&quot;</h3>
<p>payload() method returns an array reference to each email message</p>

<pre>    print scalar $mailobj-&gt;payload-&gt;@*; # 17
</pre> <h3>&quot;<b>offset()</b>&quot;</h3>
<p>offset() method returns the offset position for seeking &quot;payload&quot; list. The value of &quot;offset&quot; is an index number which have already read.</p>

<pre>    print $mailobj-&gt;offset;   # 0
</pre> <h3>&quot;<b>read()</b>&quot;</h3>
<p>read() method works as an iterator for reading each email in the mailbox.</p>

<pre>    my $mailtxt = 'From Mailer-Daemon ...';
    my $mailobj = Sisimai::Mail-&gt;new(\$mailtxt);
    while( my $r = $mailobj-&gt;read ) {
        print $r;   # print each email in the first argument of new().
    }
</pre> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2018-2022,2024,2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
