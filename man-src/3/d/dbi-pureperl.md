---
title: "DBI::PurePerl(3)"
name: "dbi-pureperl"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbi-pureperl/"
description: "DBI::PurePerl – a DBI emulation using pure perl (no C/XS compilation required)"
---

<p>DBI::PurePerl -- a DBI emulation using pure perl (no C/XS compilation required)</p> <h2>SYNOPSIS</h2>
<pre><code> BEGIN { $ENV{DBI_PUREPERL} = 2 }
 use DBI;</code></pre><h2>DESCRIPTION</h2>
<p>This is a pure perl emulation of the DBI internals. In almost all cases you will be better off using standard DBI since the portions of the standard version written in C make it *much* faster.</p>
<p>However, if you are in a situation where it isn't possible to install a compiled version of standard DBI, and you're using pure-perl DBD drivers, then this module allows you to use most common features of DBI without needing any changes in your scripts.</p> <h2>EXPERIMENTAL STATUS</h2>
<p>DBI::PurePerl is new so please treat it as experimental pending more extensive testing. So far it has passed all tests with DBD::CSV, DBD::AnyData, DBD::XBase, DBD::Sprite, DBD::mysqlPP. Please send bug reports to Jeff Zucker at &lt;jeff@vpservices.com&gt; with a cc to &lt;dbi-dev@perl.org&gt;.</p> <h2>USAGE</h2>
<p>The usage is the same as for standard DBI with the exception that you need to set the environment variable DBI_PUREPERL if you want to use the PurePerl version.</p>

<pre> DBI_PUREPERL == 0 (the default) Always use compiled DBI, die
                   if it isn't properly compiled &amp; installed
 DBI_PUREPERL == 1 Use compiled DBI if it is properly compiled
                   &amp; installed, otherwise use PurePerl
 DBI_PUREPERL == 2 Always use PurePerl
</pre>
<p>You may set the environment variable in your shell (e.g. with set or setenv or export, etc) or else set it in your script like this:</p>

<pre> BEGIN { $ENV{DBI_PUREPERL}=2 }
</pre>
<p>before you &quot;use DBI;&quot;.</p> <h2>INSTALLATION</h2>
<p>In most situations simply install DBI (see the DBI pod for details).</p>
<p>In the situation in which you can not install DBI itself, you may manually copy DBI.pm and PurePerl.pm into the appropriate directories.</p>
<p>For example:</p>

<pre> cp DBI.pm      /usr/jdoe/mylibs/.
 cp PurePerl.pm /usr/jdoe/mylibs/DBI/.
</pre>
<p>Then add this to the top of scripts:</p>

<pre> BEGIN {
   $ENV{DBI_PUREPERL} = 1;      # or =2
   unshift @INC, '/usr/jdoe/mylibs';
 }
</pre>
<p>(Or should we perhaps patch Makefile.PL so that if DBI_PUREPERL is set to 2 prior to make, the normal compile process is skipped and the files are installed automatically?)</p> <h2>DIFFERENCES BETWEEN DBI AND DBI::PurePerl</h2> <h3>Attributes</h3>
<p>Boolean attributes still return boolean values but the actual values used may be different, i.e., 0 or undef instead of an empty string.</p>
<p>Some handle attributes are either not supported or have very limited functionality:</p>

<pre>  ActiveKids
  InactiveDestroy
  AutoInactiveDestroy
  Kids
  Taint
  TaintIn
  TaintOut
</pre>
<p>(and probably others)</p> <h3>Tracing</h3>
<p>Trace functionality is more limited and the code to handle tracing is only embedded into DBI:PurePerl if the DBI_TRACE environment variable is defined. To enable total tracing you can set the DBI_TRACE environment variable as usual. But to enable individual handle tracing using the <b>trace()</b> method you also need to set the DBI_TRACE environment variable, but set it to 0.</p> <h3>Parameter Usage Checking</h3>
<p>The DBI does some basic parameter count checking on method calls. DBI::PurePerl doesn't.</p> <h3>Speed</h3>
<p>DBI::PurePerl is slower. Although, with some drivers in some contexts this may not be very significant for you.</p>
<p>By way of example... the test.pl script in the DBI source distribution has a simple benchmark that just does:</p>

<pre>    my $null_dbh = DBI-&gt;connect('dbi:NullP:','','');
    my $i = 10_000;
    $null_dbh-&gt;prepare('') while $i--;
</pre>
<p>In other words just prepares a statement, creating and destroying a statement handle, over and over again. Using the real DBI this runs at ~4550 handles per second whereas DBI::PurePerl manages ~2800 per second on the same machine (not too bad really).</p> <h3>May not fully support <b>hash()</b></h3>
<p>If you want to use type 1 hash, i.e., &quot;hash($string,1)&quot; with DBI::PurePerl, you'll need version 1.56 or higher of Math::BigInt (available on CPAN).</p> <h3>Doesn't support <b>preparse()</b></h3>
<p>The DBI-&gt;<b>preparse()</b> method isn't supported in DBI::PurePerl.</p> <h3>Doesn't support DBD::Proxy</h3>
<p>There's a subtle problem somewhere I've not been able to identify. DBI::ProxyServer seem to work fine with DBI::PurePerl but DBD::Proxy does not work 100% (which is sad because that would be far more useful :) Try re-enabling t/80proxy.t for DBI::PurePerl to see if the problem that remains will affect you're usage.</p> <h3>Others</h3>
<pre>  can() - doesn't have any special behaviour
</pre>
<p>Please let us know if you find any other differences between DBI and DBI::PurePerl.</p> <h2>AUTHORS</h2>
<p>Tim Bunce and Jeff Zucker.</p>
<p>Tim provided the direction and basis for the code. The original idea for the module and most of the brute force porting from C to Perl was by Jeff. Tim then reworked some core parts to boost the performance and accuracy of the emulation. Thanks also to Randal Schwartz and John Tobey for patches.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002 Tim Bunce Ireland.</p>
<p>See COPYRIGHT section in DBI.pm for usage and distribution rights.</p>
