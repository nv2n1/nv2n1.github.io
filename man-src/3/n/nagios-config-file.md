---
title: "Nagios::Config::File(3)"
name: "nagios-config-file"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nagios-config-file/"
description: "Nagios::Config::File – Base class for Nagios configuration files"
---

<p>Nagios::Config::File – Base class for Nagios configuration files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Nagios::Config ;
  my $nc = new Nagios::Config("/usr/local/nagios/etc/nagios.cfg") ;
  my $resource = $nc-&gt;get_resource_cfg() ; 
  print $resource-&gt;get_attr('$USER1$') . "\n" ;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Nagios::Config::File&quot; is the base class for all Nagios configuration files. You should not need to create these yourself.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ([FILE])</dt> 
<dd>Creates a &quot;Nagios::Config::File&quot;.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>get ([NAME], [SPLIT])</dt> 
<dd>Returns the value of the attribute &quot;NAME&quot; for the current file. If &quot;SPLIT&quot; is true, returns a list of all the values split on /\s*,\s*/. This is useful for attributes that can have more that one value.</dd> 
<dt><b>filename()</b></dt> 
<dd>Returns the filename for the current object.</dd> 
<dt>dump ()</dt> 
<dd>Returns a scalar with the full configuration text ready to parse again.</dd>
</dl> <h2>AUTHOR</h2>
<p>Patrick LeBoutillier, patl@cpan.org</p>
<p>Al Tobey, tobeya@cpan.org</p> <h2>SEE ALSO</h2>
<p>Nagios::Config, Nagios::Config::Object</p>
