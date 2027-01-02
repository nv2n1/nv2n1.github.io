---
title: "Config::Find::Any(3)"
name: "config-find-any"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-find-any/"
description: "Config::Find::Any – Perl base class for Config::Find"
---

<p>Config::Find::Any – Perl base class for Config::Find</p> <h2>SYNOPSIS</h2>
<pre><code>  # don't use Config::Find::Any;
  use Config::Find;</code></pre><h2>ABSTRACT</h2>
<p>This module implements basic methods for Config::Find.</p> <h2>DESCRIPTION</h2>
<p>Every Config::Find class has to be derived from this one and two methods have to be redefined, while the remainder can be utilized by the class as required.</p> <h3>OVERRIDE METHODS</h3>
<dl> 
<dt>$class-&gt;look_for_file($name, $write, $global)</dt> 
 
<dt>$class-&gt;look_for_dir_file($dir, $name, $write, $global)</dt> 

</dl> <h3>CLASS METHODS</h3>
<dl> 
<dt>$class-&gt;guess_full_script_name($file)</dt> 
 
<dt>$class-&gt;guess_script_name($file)</dt> 
 
<dt>$class-&gt;guess_script_dir($file)</dt> 
 
<dt>$class-&gt;is_one_liner($file)</dt> 
 
<dt>$class-&gt;add_extension($name, $extension)</dt> 
 
<dt>$class-&gt;create_parent_dir($file)</dt> 
 
<dt>$class-&gt;parent_dir($dir)</dt> 
 
<dt>$class-&gt;create_dir($dir)</dt> 
 
<dt>$class-&gt;my_catfile($path,$to,$file,...)</dt> 
 
<dt>$class-&gt;my_catdir($path,$to,$dir,...)</dt> 
 
<dt>$class-&gt;<b>my_getlogin()</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p>Config::Find, Config::Find::Unix, Config::Find::Win32.</p> <h2>AUTHOR</h2>
<p>Salvador Fandiño García, &lt;sfandino@yahoo.com&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Barbie, &lt;barbie@missbarbell.co.uk&gt; (some bug fixes and documentation)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003-2015 by Salvador Fandiño García (sfandino@yahoo.com) Copyright 2015 by Barbie (barbie@missbarbell.co.uk)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
