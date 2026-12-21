---
title: "WWW::RobotRules::DB_File(3)"
name: "www-robotrules-db_file"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-robotrules-db_file/"
description: "WWW::RobotRules::DB_File – Parse robots.txt files using a disk cache"
---

<p>WWW::RobotRules::DB_File – Parse robots.txt files using a disk cache</p> <h2>SYNOPSIS</h2>
<pre><code>    require WWW::RobotRules::DB_File;
    require LWP::RobotUA;
    #Create a robot useragent that uses a disk caching RobotRules
    $ua = WWW::RobotUA-&gt;new( 'my-robot/1.0', 'me@foo.com' ,
          WWW::RobotRules::DB_File-&gt;new( 'my-robot/1.0', '/path/cachefile' ));
    #The just use $ua as usual
    $res=$ua-&gt;request($req);</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of WWW::RobotRules that uses the DB_File package to implement disk caching of robots.txt.</p> <h2>METHODS</h2>
<p>This is a subclass of WWW::RobotRules, so it implements the same methods</p>
<dl> 
<dt>$rules = WWW::RobotRules::DB_File-&gt;new('my-robot/1.0', /path/cachefile)</dt> 
<dd>This is the constructor. The only difference from the original constructor from WWW::RobotRules is that you here has to specify a cache file as well.</dd>
</dl> <h2>SEE ALSO</h2>
<p>WWW::RobotRules</p> <h2>AUTHOR</h2>
<p>Hakan Ardo &lt;hakan@munin.ub2.lu.se&gt;</p>
