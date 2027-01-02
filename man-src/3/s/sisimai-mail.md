---
title: "Sisimai::Mail(3)"
name: "sisimai-mail"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-mail/"
description: "Sisimai::Mail – Handler of Mbox/Maildir for reading each mail."
---

<p>Sisimai::Mail – Handler of Mbox/Maildir for reading each mail.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Mail;
    my $mailbox = Sisimai::Mail-&gt;new('/var/mail/root');
    while( my $r = $mailbox-&gt;read ) {
        print $r;
    }
    my $maildir = Sisimai::Mail-&gt;new('/home/neko/Maildir/cur');
    while( my $r = $maildir-&gt;read ) {
        print $r;
    }
    my $mailtxt = 'From Mailer-Daemon ...';
    my $mailobj = Sisimai::Mail-&gt;new(\$mailtxt);
    while( my $r = $mailobj-&gt;read ) {
        print $r;
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Mail&quot; is a handler for reading a UNIX mbox, a Maildir, or any email message input from &quot;STDIN&quot; variable. It is a wrapper class of the following child classes:</p>

<pre>    * Sisimai::Mail::Mbox
    * Sisimai::Mail::Maildir
    * Sisimai::Mail::STDIN
    * Sisimai::Mail::Memory
</pre> <h2>CLASS METHODS</h2> <h3>&quot;<b>new(path to mbox|Maildir/)</b>&quot;</h3>
<p>new() method is a constructor of &quot;Sisimai::Mail&quot;</p>

<pre>    my $mailbox = Sisimai::Mail-&gt;new('/var/mail/root');
    my $maildir = Sisimai::Mail-&gt;new('/home/nyaa/Maildir/cur');
    my $mailtxt = 'From Mailer-Daemon ...';
    my $mailobj = Sisimai::Mail-&gt;new(\$mailtxt);
</pre> <h2>INSTANCE METHODS</h2> <h3>&quot;<b>path()</b>&quot;</h3>
<p>path() method returns the path to the mbox or the Maildir.</p>

<pre>    print $mailbox-&gt;path;   # /var/mail/root
</pre> <h3>&quot;<b>kind()</b>&quot;</h3>
<p>kind() method returns the name of the data type</p>

<pre>    print $mailbox-&gt;kind;   # mailbox or maildir, stdin, or memory.
</pre> <h3>&quot;<b>mail()</b>&quot;</h3>
<p>mail() method returns the &quot;Sisimai::Mail::Mbox&quot; object or the &quot;Sisimai::Mail::Maildir&quot; object.</p>

<pre>    my $o = $mailbox-&gt;mail;
    print ref $o;   # Sisimai::Mail::Mbox
</pre> <h3>&quot;<b>read()</b>&quot;</h3>
<p>read() method works as an iterator for reading each email in the mbox or the Maildir. It calls &quot;Sisimai::Mail::Mbox-&quot;<b>read()</b>&gt; or &quot;Sisimai::Mail::Maildir-&quot;read&gt; methods.</p>

<pre>    my $mailbox = Sisimai::Mail-&gt;new('/var/mail/neko');
    while( my $r = $mailbox-&gt;read ) {
        print $r;   # print each email in /var/mail/neko
    }
</pre> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2016,2018-2021,2024,2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
