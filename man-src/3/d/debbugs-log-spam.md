---
title: "Debbugs::Log::Spam(3)"
name: "debbugs-log-spam"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-log-spam/"
description: "Debbugs::Log::Spam – an interface to debbugs .log.spam files and .log.spam.d directories"
---

<p>Debbugs::Log::Spam -- an interface to debbugs .log.spam files and .log.spam.d directories</p> <h2>SYNOPSIS</h2>
<pre><code>use Debbugs::Log::Spam;
my $spam = Debbugs::Log::Spam-&gt;new(bug_num =&gt; '12345');</code></pre><h2>DESCRIPTION</h2>
<p>Spam in bugs can be excluded using a .log.spam file and a .log.spam.d directory. The file contains message ids, one per line, and the directory contains files named after message ids, one per file.</p> <h2>BUGS</h2>
<p>None known.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>new</dt> 
<dd>Creates a new log spam reader.  <pre>    my $spam_log = Debbugs::Log::Spam-&gt;new(log_spam_name =&gt; &quot;56/123456.log.spam&quot;);
    my $spam_log = Debbugs::Log::Spam-&gt;new(bug_num =&gt; $nnn);
    </pre> <p>Parameters</p> </dd>
</dl> <dl> 
<dt>bug_num -- bug number</dt> 
 
<dt>log_spam_name -- name of log</dt> 

</dl> <p>One of the above options must be passed.</p> <dl> 
<dt>save</dt> 
<dd>&quot;$spam_log-&quot;<b>save()</b>;&gt; <p>Saves changes to the bug log spam file.</p> </dd> 
<dt>is_spam</dt> 
<dd>&quot;next if ($spam_log-&quot;is_spam('12456@exmaple.com'));&gt; <p>Returns 1 if this message id confirms that the message is spam</p> <p>Returns 0 if this message is not known to be spam</p> </dd> 
<dt>is_ham</dt> 
<dd> <pre>    next if ($spam_log-&gt;is_ham('12456@exmaple.com'));
    </pre> <p>Returns 1 if this message id confirms that the message is ham</p> <p>Returns 0 if this message is not known to be ham</p> </dd> 
<dt>add_spam</dt> 
<dd> <pre>    $spam_log-&gt;add_spam('123456@example.com');
    </pre> <p>Add a message id to the spam listing.</p> <p>You must call &quot;$spam_log-&quot;<b>save()</b>&gt; if you wish the changes to be written out to disk.</p> </dd> 
<dt>add_ham</dt> 
<dd> <pre>    $spam_log-&gt;add_ham('123456@example.com');
    </pre> <p>Add a message id to the ham listing.</p> <p>You must call &quot;$spam_log-&quot;<b>save()</b>&gt; if you wish the changes to be written out to disk.</p> </dd> 
<dt>remove_message</dt> 
<dd> <pre>     $spam_log-&gt;remove_message('123456@example.com');
    </pre> <p>Remove a message from the spam/ham listing.</p> <p>You must call &quot;$spam_log-&quot;<b>save()</b>&gt; if you wish the changes to be written out to disk.</p> </dd>
</dl>
