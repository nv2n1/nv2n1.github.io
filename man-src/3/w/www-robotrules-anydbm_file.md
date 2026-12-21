---
title: "WWW::RobotRules::AnyDBM_File(3)"
name: "www-robotrules-anydbm_file"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-robotrules-anydbm_file/"
description: "WWW::RobotRules::AnyDBM_File – Persistent RobotRules"
---

<p>WWW::RobotRules::AnyDBM_File – Persistent RobotRules</p> <h2>SYNOPSIS</h2>
<pre><code>    require WWW::RobotRules::AnyDBM_File;
    require LWP::RobotUA;
    # Create a robot useragent that uses a diskcaching RobotRules
    my $rules = WWW::RobotRules::AnyDBM_File-&gt;new( 'my-robot/1.0', 'cachefile' );
    my $ua = WWW::RobotUA-&gt;new( 'my-robot/1.0', 'me@foo.com', $rules );
    # Then just use $ua as usual
    $res = $ua-&gt;request($req);</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of <i>WWW::RobotRules</i> that uses the AnyDBM_File package to implement persistent diskcaching of <i>robots.txt</i> and host visit information.</p>
<p>The constructor (the <b>new()</b> method) takes an extra argument specifying the name of the DBM file to use. If the DBM file already exists, then you can specify undef as agent name as the name can be obtained from the DBM database.</p> <h2>SECURITY CONSIDERATIONS</h2>
<p>The caller-supplied DBM filename must reside in a directory writable only by the same user that runs this code. The underlying &quot;AnyDBM_File&quot; backends open the file via the C <a href="/docs/linux/man/2-open/">open</a>(2) syscall without &quot;O_NOFOLLOW&quot;, so a symlink at the cache path (or at its &quot;.dir&quot;/&quot;.pag&quot;/&quot;.db&quot; siblings) will be followed and the linked target may be overwritten with DBM page data. The cache file is created with mode 0600; callers that need different permissions can &quot;chmod&quot; after construction.</p> <h2>SEE ALSO</h2>
<p>WWW::RobotRules, LWP::RobotUA</p> <h2>AUTHORS</h2>
<p>Hakan Ardo &lt;hakan@munin.ub2.lu.se&gt;, Gisle Aas &lt;aas@sn.no&gt;</p>
