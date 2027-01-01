---
title: "Bio::DB::GFF::Util::Rearrange(3)"
name: "bio-db-gff-util-rearrange"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-util-rearrange/"
description: "Bio::DB::GFF::Util::Rearrange – rearrange utility"
---

<p>Bio::DB::GFF::Util::Rearrange – rearrange utility</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::DB::GFF::Util::Rearrange 'rearrange';
 my ($arg1,$arg2,$arg3,$others) = rearrange(['ARG1','ARG2','ARG3'],@args);</code></pre><h2>DESCRIPTION</h2>
<p>This is a different version of the <b>_rearrange()</b> method from Bio::Root::Root. It runs as a function call, rather than as a method call, and it handles unidentified parameters slightly differently.</p>
<p>It exports a single function call:</p>
<dl> 
<dt>@rearranged_args = rearrange(\@parameter_names,@parameters);</dt> 
<dd>The first argument is an array reference containing list of parameter names in the desired order. The second and subsequent arguments are a list of parameters in the format:  <pre>  (-arg1=&gt;$arg1,-arg2=&gt;$arg2,-arg3=&gt;$arg3...)
    </pre> <p>The function calls returns the parameter values in the order in which they were specified in @parameter_names. Any parameters that were not found in @parameter_names are returned in the form of a hash reference in which the keys are the uppercased forms of the parameter names, and the values are the parameter values.</p> </dd>
</dl> <h2>BUGS</h2>
<p>None known yet.</p> <h2>SEE ALSO</h2>
<p>Bio::DB::GFF,</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
