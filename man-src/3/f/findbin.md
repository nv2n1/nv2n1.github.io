---
title: "FindBin(3)"
name: "findbin"
section: "3"
letter: "f"
url: "/docs/linux/man/3-findbin/"
description: "FindBin – Locate directory of original Perl script"
---

<p>FindBin – Locate directory of original Perl script</p> <h2>SYNOPSIS</h2>
<pre><code> use FindBin;
 use lib "$FindBin::Bin/../lib";
 use FindBin qw($Bin);
 use lib "$Bin/../lib";</code></pre><h2>DESCRIPTION</h2>
<p>Locates the full path to the script bin directory to allow the use of paths relative to the bin directory.</p>
<p>This allows a user to setup a directory tree for some software with directories &quot;&lt;root&gt;/bin&quot; and &quot;&lt;root&gt;/lib&quot;, and then the above example will allow the use of modules in the lib directory without knowing where the software tree is installed.</p>
<p>If &quot;perl&quot; is invoked using the &quot;-e&quot; option or the Perl script is read from &quot;STDIN&quot;, then &quot;FindBin&quot; sets both $Bin and $RealBin to the current directory.</p> <h2>EXPORTABLE VARIABLES</h2>
<dl> 
<dt>$Bin or $Dir</dt> 
<dd>Path to the bin <b>directory</b> from where script was invoked</dd> 
<dt>$Script</dt> 
<dd><b>Basename</b> of the script from which &quot;perl&quot; was invoked</dd> 
<dt>$RealBin or $RealDir</dt> 
<dd>$Bin with all links resolved</dd> 
<dt>$RealScript</dt> 
<dd>$Script with all links resolved</dd>
</dl>
<p>You can also use the &quot;ALL&quot; tag to export all of the above variables together:</p>

<pre>  use FindBin ':ALL';
</pre> <h2>KNOWN ISSUES</h2>
<p>If there are two modules using &quot;FindBin&quot; from different directories under the same interpreter, this won't work. Since &quot;FindBin&quot; uses a &quot;BEGIN&quot; block, it'll be executed only once, and only the first caller will get it right. This is a problem under &quot;mod_perl&quot; and other persistent Perl environments, where you shouldn't use this module. Which also means that you should avoid using &quot;FindBin&quot; in modules that you plan to put on CPAN. Call the &quot;again&quot; function to make sure that &quot;FindBin&quot; will work:</p>

<pre>  use FindBin;
  FindBin::again(); # or FindBin-&gt;again;
</pre>
<p>In former versions of &quot;FindBin&quot; there was no &quot;again&quot; function. The workaround was to force the &quot;BEGIN&quot; block to be executed again:</p>

<pre>  delete $INC{'FindBin.pm'};
  require FindBin;
</pre> <h2>AUTHORS</h2>
<p>&quot;FindBin&quot; is supported as part of the core perl distribution. Please submit bug reports at &lt;https://github.com/Perl/perl5/issues&gt;.</p>
<p>Graham Barr &lt;<i>gbarr@pobox.com</i>&gt; Nick Ing-Simmons &lt;<i>nik@tiuk.ti.com</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1995 Graham Barr &amp; Nick Ing-Simmons. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
