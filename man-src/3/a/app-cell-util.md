---
title: "App::CELL::Util(3)"
name: "app-cell-util"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cell-util/"
description: "App::CELL::Util – generalized, reuseable functions"
---

<p>App::CELL::Util – generalized, reuseable functions</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::CELL::Util qw( utc_timestamp is_directory_viable );
    # utc_timestamp
    print "UTC time is " . utc_timestamp() . "\n";
    # is_directory_viable
    my $status = is_directory_viable( $dir_foo );
    print "$dir_foo is a viable directory" if $status-&gt;ok;
    if ( $status-&gt;not_ok ) {
        my $problem = $status-&gt;payload;
        print "$dir_foo is not viable because $problem\n";
    }</code></pre><h2>EXPORTS</h2>
<p>This module provides the following public functions:</p>
<dl> 
<dt>&quot;is_directory_viable&quot;</dt> 
 
<dt>&quot;stringify_args&quot;</dt> 
 
<dt>&quot;utc_timestamp&quot;</dt> 

</dl>  <h2>FUNCTIONS</h2> <h3>is_directory_viable</h3>
<p>Run viability checks on a directory. Takes: full path to directory. Returns true (directory viable) or false (directory not viable). If the directory is not viable, it sets the package variable $App::CELL::Util::not_viable_reason.</p> <h3>stringify_args</h3>
<p>Convert args (or any data structure) into a string -- useful for error reporting.</p> <h3>utc_timestamp</h3>
