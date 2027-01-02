---
title: "Badger::Hub::Badger(3)"
name: "badger-hub-badger"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-hub-badger/"
description: "Badger::Hub::Badger – central hub for accessing Badger components"
---

<p>Badger::Hub::Badger – central hub for accessing Badger components</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Hub::Badger;
    
    # do the happy badger dance!</code></pre><h2>DESCRIPTION</h2>
<p>The Badger::Hub module implements a generic object which provides access to other components in an application. The &quot;Badger::Hub::Badger&quot; module is an eating-your-own-dog-food subclass module for the &quot;Badger::*&quot; modules.</p> <h2>COMPONENT METHODS</h2> <h3><b>codecs()</b></h3>
<p>Loads, instantiates and returns a Badger::Codecs object.</p> <h3><b>filesystem()</b></h3>
<p>Loads, instantiates and returns a Badger::Filesystem object.</p> <h3><b>pod()</b></h3>
<p>Loads and returns a &quot;Badger::Pod&quot; object. This is a work in progress so it's almost certainly not installed on your machine. Sorry about that.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001-2009 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
