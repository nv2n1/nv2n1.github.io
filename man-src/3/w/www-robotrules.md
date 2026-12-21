---
title: "WWW::RobotRules(3)"
name: "www-robotrules"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-robotrules/"
description: "WWW::RobotRules – database of robots.txt-derived permissions"
---

<p>WWW::RobotRules – database of robots.txt-derived permissions</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::RobotRules;
    my $rules = WWW::RobotRules-&gt;new('MOMspider/1.0');
    use LWP::Simple qw(get);
    {
        my $url = "http://some.place/robots.txt";
        my $robots_txt = get $url;
        $rules-&gt;parse($url, $robots_txt) if defined $robots_txt;
    }
    {
        my $url = "http://some.other.place/robots.txt";
        my $robots_txt = get $url;
        $rules-&gt;parse($url, $robots_txt) if defined $robots_txt;
    }
    # Now we can check if a URL is valid for those servers
    # whose "robots.txt" files we've gotten and parsed:
    if($rules-&gt;allowed($url)) {
        $c = get $url;
        ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module parses <i>/robots.txt</i> files as specified in at &lt;https://www.robotstxt.org/robotstxt.html&gt;. Webmasters can use the <i>/robots.txt</i> file to forbid conforming robots from accessing parts of their web site.</p>
<p>The parsed files are kept in a &quot;WWW::RobotRules&quot; object, and this object provides methods to check if access to a given URL is prohibited. The same &quot;WWW::RobotRules&quot; object can be used for one or more parsed <i>/robots.txt</i> files on any number of hosts.</p>
<p>The following methods are provided:</p>
<dl> 
<dt>$rules = WWW::RobotRules-&gt;new($robot_name)</dt> 
<dd>This is the constructor for WWW::RobotRules objects. The first argument given to <b>new()</b> is the name of the robot.</dd> 
<dt>$rules-&gt;parse($robot_txt_url, $content, $fresh_until)</dt> 
<dd>The <b>parse()</b> method takes as arguments the URL that was used to retrieve the <i>/robots.txt</i> file, and the contents of the file.</dd> 
<dt>$rules-&gt;allowed($uri)</dt> 
<dd>Returns TRUE if this robot is allowed to retrieve this URL.</dd> 
<dt>$rules-&gt;agent([$name])</dt> 
<dd>Get/set the agent name. NOTE: Changing the agent name will clear the <i>robots.txt</i> rules and expire times out of the cache.</dd>
</dl> <h2>ROBOTS.TXT</h2>
<p>The format and semantics of the &quot;/robots.txt&quot; file are as follows:</p>
<p>The file consists of one or more records separated by one or more blank lines. Each record contains lines of the form</p>

<pre>    &lt;field-name&gt;: &lt;value&gt;
</pre>
<p>The field name is case insensitive. Text after the '#' character on a line is ignored during parsing. This is used for comments. The following &lt;field-names&gt; can be used:</p>
<dl> 
<dt>User-Agent</dt> 
<dd>The value of this field is the name of the robot the record is describing access policy for. If more than one <i>User-Agent</i> field is present the record describes an identical access policy for more than one robot. At least one field needs to be present per record. If the value is '*', the record describes the default access policy for any robot that has not matched any of the other records. <p>The <i>User-Agent</i> fields must occur before the <i>Disallow</i> fields. If a record contains a <i>User-Agent</i> field after a <i>Disallow</i> field, that constitutes a malformed record. This parser will assume that a blank line should have been placed before that <i>User-Agent</i> field, and will break the record into two. All the fields before the <i>User-Agent</i> field will constitute a record, and the <i>User-Agent</i> field will be the first field in a new record.</p> </dd> 
<dt>Disallow</dt> 
<dd>The value of this field specifies a partial URL that is not to be visited. This can be a full path, or a partial path; any URL that starts with this value will not be retrieved</dd>
</dl>
<p>Unrecognized records are ignored.</p> <h2>ROBOTS.TXT EXAMPLES</h2>
<p>The following example &quot;/robots.txt&quot; file specifies that no robots should visit any URL starting with &quot;/cyberworld/map/&quot; or &quot;/tmp/&quot;:</p>

<pre>    User-agent: *
    Disallow: /cyberworld/map/ # This is an infinite virtual URL space
    Disallow: /tmp/ # these will soon disappear
</pre>
<p>This example &quot;/robots.txt&quot; file specifies that no robots should visit any URL starting with &quot;/cyberworld/map/&quot;, except the robot called &quot;cybermapper&quot;:</p>

<pre>    User-agent: *
    Disallow: /cyberworld/map/ # This is an infinite virtual URL space
    # Cybermapper knows where to go.
    User-agent: cybermapper
    Disallow:
</pre>
<p>This example indicates that no robots should visit this site further:</p>

<pre>    # go away
    User-agent: *
    Disallow: /
</pre>
<p>This is an example of a malformed robots.txt file.</p>

<pre>    # robots.txt for ancientcastle.example.com
    # I've locked myself away.
    User-agent: *
    Disallow: /
    # The castle is your home now, so you can go anywhere you like.
    User-agent: Belle
    Disallow: /west-wing/ # except the west wing!
    # It's good to be the Prince...
    User-agent: Beast
    Disallow:
</pre>
<p>This file is missing the required blank lines between records. However, the intention is clear.</p> <h2>SEE ALSO</h2>
<p>LWP::RobotUA, WWW::RobotRules::AnyDBM_File</p> <h2>COPYRIGHT</h2>
<pre>    Copyright 1995-2009, Gisle Aas
    Copyright 1995, Martijn Koster
</pre>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
