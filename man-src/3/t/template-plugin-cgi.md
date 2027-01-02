---
title: "Template::Plugin::CGI(3)"
name: "template-plugin-cgi"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-cgi/"
description: "Template::Plugin::CGI – Interface to the CGI module"
---

<p>Template::Plugin::CGI – Simple Template Toolkit plugin interfacing to the CGI.pm module</p> <h2>VERSION</h2>
<p>version 3.101</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE CGI %]
    [% CGI.param('parameter') %]
    
    [% USE things = CGI %]
    [% things.param('name') %]
    
    # see CGI docs for other methods provided by the CGI object</code></pre><h2>DESCRIPTION</h2>
<p>This is a very simple Template Toolkit Plugin interface to the &quot;CGI&quot; module. A &quot;CGI&quot; object will be instantiated via the following directive:</p>

<pre>    [% USE CGI %]
</pre>
<p>&quot;CGI&quot; methods may then be called as follows:</p>

<pre>    [% CGI.header %]
    [% CGI.param('parameter') %]
</pre>
<p>An alias can be used to provide an alternate name by which the object should be identified.</p>

<pre>    [% USE mycgi = CGI %]
    [% mycgi.start_form %]
    [% mycgi.popup_menu({ Name   =&gt; 'Color'
                          Values =&gt; [ 'Green' 'Black' 'Brown' ] }) %]
</pre>
<p>Parenthesised parameters to the &quot;USE&quot; directive will be passed to the plugin constructor:</p>

<pre>    [% USE cgiprm = CGI('uid=abw&amp;name=Andy+Wardley') %]
    [% cgiprm.param('uid') %]
</pre> <h2>NAME</h2>
<p>Template::Plugin::CGI - Interface to the CGI module</p> <h2>METHODS</h2>
<p>In addition to all the methods supported by the &quot;CGI&quot; module, this plugin defines the following.</p> <h3><b>params()</b></h3>
<p>This method returns a reference to a hash of all the &quot;CGI&quot; parameters. Any parameters that have multiple values will be returned as lists.</p>

<pre>    [% USE CGI('user=abw&amp;item=foo&amp;item=bar') %]
    [% CGI.params.user %]            # abw
    [% CGI.params.item.join(', ') %] # foo, bar
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2007 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin, CGI</p> <h2>AUTHOR</h2>
<p>Andy Wardley</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2022 by Andy Wardley.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
