---
title: "Sisimai::Address(3)"
name: "sisimai-address"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-address/"
description: "Sisimai::Address – Email address object"
---

<p>Sisimai::Address – Email address object</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Address;
    my $v = Sisimai::Address-&gt;new({ 'address' =&gt; 'neko@example.org' });
    print $v-&gt;user;     # neko
    print $v-&gt;host;     # example.org
    print $v-&gt;address;  # neko@example.org
    print Sisimai::Address-&gt;is_emailaddress('neko@example.jp');    # 1
    print Sisimai::Address-&gt;is_domainpart('example.jp');           # 1
    print Sisimai::Address-&gt;is_mailerdaemon('neko@example.jp');    # 0</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Address&quot; provide methods for dealing email address.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>is_emailaddress(email address)</b>&quot;</h3>
<p>is_emailaddress() method checks the argument is valid email address or not.</p>

<pre>    print Sisimai::Address-&gt;is_emailaddress('neko@example.jp');  # 1
    print Sisimai::Address-&gt;is_emailaddress('neko%example.jp');  # 0
    my $addr_with_name = [
        'Stray cat &lt;neko@example.jp',
        '=?UTF-8?B?55m954yr?= &lt;shironeko@example.co.jp&gt;',
    ];
    for my $e ( @$addr_with_name ) {
        print Sisimai::Address-&gt;is_emailaddress($e); # 1
    }
</pre> <h3>&quot;<b>is_quotedaddress(email address)</b>&quot;</h3>
<p>is_quotedaddress() method returns 1 if an argument is like &quot;neko@nyaan&quot;@example.jp</p>

<pre>    print Sisimai::Address-&gt;is_quotedaddress('&quot;neko@nyaan&quot;@example.jp'); # 1
    print Sisimai::Address-&gt;is_quotedaddress('neko-nyaan@example.org');  # 0
</pre> <h3>&quot;<b>is_mailerdaemon(email address)</b>&quot;</h3>
<p>is_mailerdaemon() method checks the argument is <b>mailer-daemon</b> or not.</p>

<pre>    print Sisimai::Address-&gt;is_mailerdaemon('neko@example.jp');          # 0
    print Sisimai::Address-&gt;is_mailerdaemon('mailer-daemon@example.jp'); # 1
</pre> <h3>&quot;<b>find(String)</b>&quot;</h3>
<p>find() method is a new parser for getting only the email address from the given string including an email addresses.</p>

<pre>    my $r = 'Stray cat &lt;cat@example.org&gt;, nyaa@example.org (White Cat)',
    my $v = Sisimai::Address-&gt;find($r);
    warn Dumper $v;
    $VAR1 = [
              {
                'name' =&gt; 'Stray cat',
                'address' =&gt; 'cat@example.org',
                'comment' =&gt; ''
              },
              {
                'name' =&gt; '',
                'address' =&gt; 'nyaa@example.jp',
                'comment' =&gt; '(White Cat)'
              }
    ];
</pre> <h3>&quot;<b>s3s4(email address)</b>&quot;</h3>
<p>s3s4() method works Ruleset 3, and 4 of <i>sendmail.cf</i>.</p>

<pre>    my $r = [
        'Stray cat &lt;cat@example.org&gt;',
        'nyaa@example.org (White Cat)',
    ];
    for my $e ( @$r ) {
        print Sisimai::Address-&gt;s3s4($e);   # cat@example.org
                                            # nyaa@example.org
    }
</pre> <h3>&quot;<b>expand_verp(email address)</b>&quot;</h3>
<p>expand_verp() method gets the original email address from &quot;VERP&quot;</p>

<pre>    my $r = 'nyaa+neko=example.org@example.org';
    print Sisimai::Address-&gt;expand_verp($r); # neko@example.org
</pre> <h3>&quot;<b>expand_alias(email address)</b>&quot;</h3>
<p>expand_alias() method gets the original email address from the alias address</p>

<pre>    my $r = 'nyaa+neko@example.org';
    print Sisimai::Address-&gt;expand_alias($r); # nyaa@example.org
</pre> <h2>INSTANCE METHODS</h2> <h3>&quot;<b>user()</b>&quot;</h3>
<p>user() method returns a local part of the email address.</p>

<pre>    my $v = Sisimai::Address-&gt;new({ 'address' =&gt; 'neko@example.org' });
    print $v-&gt;user;     # neko
</pre> <h3>&quot;<b>host()</b>&quot;</h3>
<p>host() method returns a domain part of the email address.</p>

<pre>    my $v = Sisimai::Address-&gt;new({ 'address' =&gt; 'neko@example.org' });
    print $v-&gt;host;     # example.org
</pre> <h3>&quot;<b>address()</b>&quot;</h3>
<p>address() method returns an email address</p>

<pre>    my $v = Sisimai::Address-&gt;new({ 'address' =&gt; 'neko@example.org' });
    print $v-&gt;address;     # neko@example.org
</pre> <h3>&quot;<b>verp()</b>&quot;</h3>
<p>verp() method returns a VERP email address</p>

<pre>    my $v = Sisimai::Address-&gt;new({ 'address' =&gt; 'neko+nyaan=example.org@example.org' });
    print $v-&gt;verp;     # neko+nyaan=example.org@example.org
    print $v-&gt;address;  # nyaan@example.org
</pre> <h3>&quot;<b>alias()</b>&quot;</h3>
<p>alias() method returns an email address (alias)</p>

<pre>    my $v = Sisimai::Address-&gt;new({ 'address' =&gt; 'neko+nyaan@example.org' });
    print $v-&gt;alias;    # neko+nyaan@example.org
    print $v-&gt;address;  # neko@example.org
</pre> <h3>&quot;<b>name()</b>&quot;</h3>
<p>name() method returns a display name</p>

<pre>    my $e = '&quot;Neko, Nyaan&quot; &lt;neko@example.org&gt;';
    my $r = Sisimai::Address-&gt;find($e);
    my $v = Sisimai::Address-&gt;new($r-&gt;[0]);
    print $v-&gt;address;  # neko@example.org
    print $v-&gt;name;     # Neko, Nyaan
</pre> <h3>&quot;<b>comment()</b>&quot;</h3>
<p>comment() method returns a comment</p>

<pre>    my $e = '&quot;Neko, Nyaan&quot; &lt;neko(nyaan)@example.org&gt;';
    my $v = Sisimai::Address-&gt;new(shift Sisimai::Address-&gt;find($e)-&gt;@*);
    print $v-&gt;address;  # neko@example.org
    print $v-&gt;comment;  # nyaan
</pre> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
