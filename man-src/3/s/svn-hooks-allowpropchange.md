---
title: "SVN::Hooks::AllowPropChange(3)"
name: "svn-hooks-allowpropchange"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-hooks-allowpropchange/"
description: "SVN::Hooks::AllowPropChange – Allow changes in revision properties."
---

<p>SVN::Hooks::AllowPropChange – Allow changes in revision properties.</p> <h2>VERSION</h2>
<p>version 1.36</p> <h2>SYNOPSIS</h2>
<p>This SVN::Hooks plugin is used to allow revision (or non-versioned) properties ("svn:author", "svn:date", and "svn:log") to be changed by a group of users.</p><p>It's active in the "pre-revprop-change" hook.</p><p>It's configured by the following directive.</p><h3>ALLOW_PROP_CHANGE(PROP =&gt; WHO, ...)</h3><p>This directive enables the change of revision properties.</p><p>By default any change is denied unless explicitly allowed by the directive. You can use the directive more than once.</p><p>The PROP argument specifies the propertie(s) that are to be configured depending on its type. If no argument is given, no user can change any property.</p><dl> 
<dt>STRING</dt> 
<dd>Specify a single property by name (&quot;author&quot;, &quot;date&quot;, or &quot;log&quot;).</dd> 
<dt>REGEXP</dt> 
<dd>Specify all properties that match the Regexp.</dd>
</dl><p>The optional WHO arguments specify the users that are allowed to make those changes. If absent, no user can change a log message. Otherwise, it specifies the allowed users depending on its type.</p><dl> 
<dt>STRING</dt> 
<dd>Specify a single user by name.</dd> 
<dt>REGEXP</dt> 
<dd>Specify the class of users whose names are matched by the Regexp.</dd>
</dl><pre><code>        ALLOW_PROP_CHANGE('svn:log' =&gt; 'jsilva'); # jsilva can change svn:log
        ALLOW_PROP_CHANGE(qr/./ =&gt; qr/silva$/); # any *silva can change any property</code></pre><h2>AUTHOR</h2>
<p>Gustavo L. de M. Chaves &lt;gnustavo@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by CPqD &lt;www.cpqd.com.br&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
