---
title: "CPAN::SQLite::Info(3)"
name: "cpan-sqlite-info"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-sqlite-info/"
description: "CPAN::SQLite::Info – extract information from CPAN indices"
---

<p>CPAN::SQLite::Info – extract information from CPAN indices</p> <h2>VERSION</h2>
<p>version 0.220</p> <h2>DESCRIPTION</h2>
<p>This module extracts information from the CPAN indices <i></i><i>$CPAN</i><i>/modules/02packages.details.txt.gz</i> and <i></i><i>$CPAN</i><i>/authors/01mailrc.txt.gz</i>.</p>
<p>A &quot;CPAN::SQLite::Info&quot; object is created with</p>

<pre>    my $info = CPAN::SQLite::Info-&gt;new(CPAN =&gt; $cpan);
</pre>
<p>where $cpan specifies the top-level CPAN directory underneath which the index files are found. Calling</p>

<pre>    $info-&gt;fetch_info();
</pre>
<p>will result in the object being populated with 3 hash references:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;$info-&gt;{dists}&quot; <p>This contains information on distributions. Keys of this hash reference are the distribution names, with the associated value being a hash reference with keys of</p> </dd>
</dl> <dl> 
<dt>&quot;dist_vers&quot; - the version of the CPAN file</dt> 
 
<dt>&quot;dist_file&quot; - the CPAN filename</dt> 
 
<dt>&quot;cpanid&quot; - the CPAN author id</dt> 
 
<dt>&quot;dist_abs&quot; - a description, if available</dt> 
 
<dt>&quot;modules&quot; - specifies the modules present in the distribution:</dt> 
<dd> <pre>  for my $module (keys %{$info-&gt;{$distname}-&gt;{modules}}) {
    print &quot;Module: $module\n&quot;;
  }
    </pre> </dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;$info-&gt;{mods}&quot; <p>This contains information on modules. Keys of this hash reference are the module names, with the associated values being a hash reference with keys of</p> </dd>
</dl> <dl> 
<dt>&quot;dist_name&quot; - the distribution name containing the module</dt> 
 
<dt>&quot;mod_vers&quot; - the version</dt> 
 
<dt>&quot;mod_abs&quot; - a description, if available</dt> 

</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;$info-&gt;{auths}&quot; <p>This contains information on CPAN authors. Keys of this hash reference are the CPAN ids, with the associated value being a hash reference with keys of</p> </dd>
</dl> <dl> 
<dt>&quot;fullname&quot; - the author's full name</dt> 
 
<dt>&quot;email&quot; - the author's email address</dt> 

</dl>  <h2>SEE ALSO</h2>
<p>CPAN::SQLite::Index</p>
