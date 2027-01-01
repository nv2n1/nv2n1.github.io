---
title: "CPANPLUS::Backend::RV(3)"
name: "cpanplus-backend-rv"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-backend-rv/"
description: "CPANPLUS::Backend::RV – return value objects"
---

<p>CPANPLUS::Backend::RV – return value objects</p> <h2>SYNOPSIS</h2>
<pre><code>    ### create a CPANPLUS::Backend::RV object
    $backend_rv     = CPANPLUS::Backend::RV-&gt;new(
                                ok          =&gt; $boolean,
                                args        =&gt; $args,
                                rv          =&gt; $return_value
                                function    =&gt; $calling_function );
    ### if you have a CPANPLUS::Backend::RV object
    $passed_args    = $backend_rv-&gt;args;    # args passed to function
    $ok             = $backend_rv-&gt;ok;      # boolean indication overall
                                            # result of the call
    $function       = $backend_rv-&gt;function # name of the calling
                                            # function
    $rv             = $backend_rv-&gt;rv       # the actual return value
                                            # of the calling function</code></pre><h2>DESCRIPTION</h2>
<p>This module provides return value objects for multi-module calls to CPANPLUS::Backend. In boolean context, it returns the status of the overall result (ie, the same as the &quot;ok&quot; method would).</p> <h2>METHODS</h2> <h3>new( ok =&gt; BOOL, args =&gt; DATA, rv =&gt; DATA, [function =&gt; $method_name] )</h3>
<p>Creates a new CPANPLUS::Backend::RV object from the data provided. This method should only be called by CPANPLUS::Backend functions. The accessors may be used by users inspecting an RV object.</p>
<p>All the argument names can be used as accessors later to retrieve the data.</p>
<p>Arguments:</p>
<dl> 
<dt>ok</dt> 
<dd>Boolean indicating overall success</dd> 
<dt>args</dt> 
<dd>The arguments provided to the function that returned this rv object. Useful to inspect later to see what was actually passed to the function in case of an error.</dd> 
<dt>rv</dt> 
<dd>An arbitrary data structure that has the detailed return values of each of your multi-module calls.</dd> 
<dt>function</dt> 
<dd>The name of the function that created this rv object. Can be explicitly passed. If not, new() will try to deduce the name from caller() information.</dd>
</dl> <h2>BUG REPORTS</h2>
<p>Please report bugs or other issues to &lt;bug-cpanplus@rt.cpan.org&lt;gt&gt;.</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>The CPAN++ interface (of which this module is a part of) is copyright (c) 2001 - 2007, Jos Boumans &lt;kane@cpan.org&gt;. All rights reserved.</p>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p>
