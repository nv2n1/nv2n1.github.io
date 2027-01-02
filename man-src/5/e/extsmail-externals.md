---
title: "extsmail.externals(5)"
name: "extsmail-externals"
section: "5"
letter: "e"
url: "/docs/linux/man/5-extsmail-externals/"
description: "extsmail.externals – configure which external commands to robustly send e-mail via"
---

<p><code>extsmail.externals</code> – configure which external commands to robustly send e-mail via</p> <h2>DESCRIPTION</h2>
<p><code>extsmail.externals</code> is used to configure extsmaild(1). It consists of one or more <i>group</i> declarations. Each group consists of zero or more <i>match</i> / <i>reject</i> clauses followed by one or more <i>external</i> declarations. An external consists of one or more assignments of <i>key = value</i> pairs.</p>
<p>When sending messages extsmaild(1) first searches through the externals file, in order, for a group whose match / reject clauses match the message in question. If a group does not contain any such clauses it automatically matches all messages. Match / reject clauses currently match only against headers, and use standard POSiX extended regular expressions (see <a href="/docs/linux/man/7-re_format/">re_format</a>(7) for more details). extsmaild(1) then tries each external in the group, in order, to send the message successfully.</p>
<p>The grammar for this file is as follows:</p> <pre>group    ::= { matches* external+ }

matches  ::= match
           | reject
match    ::= MATCH HEADER string
reject   ::= REJECT HEADER string

external ::= EXTERNAL ID { defn+ }

defn     ::= ID = STRING
           | ID = TIME

TIME     ::= [0-9]+[dhms]</pre> <p>Valid assignments within an external are:</p>
<dl> 
<dt>sendmail</dt> 
<dd>Defines the external shell command used to send e-mail.</dd> 
<dt>timeout</dt> 
<dd>If extsmaild(1) is executed in daemon mode, this value defines the length of time that extsmaild(1) will retry this external before giving up and trying the next external in the group. Times are specified as a number followed by <i>d</i> (days), <i>h</i> (hours), <i>m</i> (minutes), or <i>s</i> (seconds). If extsmaild(1) is executed in batch mode, the <i>timeout</i> value is ignored.</dd>
</dl> <h2>FILES</h2>
<p>The <i>extsmail</i> configuration file is searched for, in order, in the following locations:</p>

<dl> 
<dt>~/.extsmail/externals</dt> 
<dd>Per-user configuration.  </dd> 
<dt>/etc/extsmail/externals</dt> 
<dd>System-wide configuration.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The simplest externals file sending e-mail via <a href="/docs/linux/man/1-ssh/">ssh</a>(1) looks as follows:</p> <pre>group {
    external mymachine {
        sendmail = &quot;/usr/bin/ssh -q -C -l user mymachine.net /usr/sbin/sendmail -t&quot;
    }
}</pre><p>where <i>mymachine</i> is a human-friendly name given to an external (it does not effect processing), and <i>user</i> is the username on the remote machine <i>mymachine.net</i>.</p><p>A more complex example using multiple groups, message matching, and multiple external commands looks as follows:</p> <pre>group {
    match header &quot;^To:.*@foo.com&quot;

    external foo {
        sendmail = &quot;/usr/bin/ssh -q -C -l user shell.foo.com /usr/sbin/sendmail -t&quot;
    }
}

group {
    external mymachine {
        sendmail = &quot;/usr/bin/ssh -q -C -l user mymachine.net /usr/sbin/sendmail -t&quot;
    }

    external bk {
        sendmail = &quot;/usr/bin/ssh -q -C -l user bk.mymachine.net /usr/sbin/sendmail -t&quot;
    }
}</pre> <h2>SEE ALSO</h2>
<p>extsmail(1), extsmail.conf(5), extsmaild(1)</p> <h2>AUTHORS</h2>
<p>Laurence Tratt ⟨http://tratt.net/laurie/⟩</p>
