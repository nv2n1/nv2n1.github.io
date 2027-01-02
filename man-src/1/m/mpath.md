---
title: "mpath(1)"
name: "mpath"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpath/"
description: "mpath – display the full path to a perl module (installed locally)"
---

<p>mpath – display the full path to a perl module (installed locally)</p> <h2>USAGE</h2>
<pre>  mpath [OPTIONS] MODULE [MODULE ...]
</pre> <h2>EXAMPLE</h2>
<pre>  % mpath Module::Path
  /usr/local/lib/perl5/site_perl/5.16.0/Module/Path.pm
  % mpath --full Module::Path
  Module::Path /usr/local/lib/perl5/site_perl/5.16.0/Module/Path.pm
  % mpath Moose Moo
  /usr/local/lib/perl5/site_perl/5.16.0/darwin-2level/Moose.pm
  /usr/local/lib/perl5/site_perl/5.16.0/Moo.pm
</pre> <h2>DESCRIPTION</h2>
<p>mpath displays the full path to a perl module on the local system. It uses the &quot;module_path()&quot; function from Module::Path to get the path.</p>
<p>If one of the module wasn't found, mpath will exit with the exit code 1 and print the following message (you can silence it with the option <b>--quiet</b>):</p>

<pre>  % mpath Foo::Bar
  Foo::Bar not found
</pre>
<p>or:</p>

<pre>  % mpath Moose Foo::Bar
  /usr/local/lib/perl5/site_perl/5.16.0/darwin-2level/Moose.pm
  Foo::Bar not found
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>-?</b>, <b>--help</b></dt> 
<dd>Print this help message and exit.</dd> 
<dt><b>-f</b>, <b>--full</b></dt> 
<dd>Print module name.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't print any error when one of the module requested could not be found.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Module::Path</p> <h2>AUTHOR</h2>
<p>Neil Bowers &lt;neilb@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Neil Bowers &lt;neilb@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
