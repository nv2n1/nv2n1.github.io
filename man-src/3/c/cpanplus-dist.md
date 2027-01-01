---
title: "CPANPLUS::Dist(3)"
name: "cpanplus-dist"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-dist/"
description: "CPANPLUS::Dist – base class for plugins"
---

<p>CPANPLUS::Dist – base class for plugins</p> <h2>SYNOPSIS</h2>
<pre><code>    my $dist = CPANPLUS::Dist::YOUR_DIST_TYPE_HERE-&gt;new(
                                module  =&gt; $modobj,
                            );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;CPANPLUS::Dist&quot; is a base class for &quot;CPANPLUS::Dist::MM&quot; and &quot;CPANPLUS::Dist::Build&quot;. Developers of other &quot;CPANPLUS::Dist::*&quot; plugins should look at &quot;CPANPLUS::Dist::Base&quot;.</p> <h2>ACCESSORS</h2>
<dl> 
<dt><b>parent()</b></dt> 
<dd>Returns the &quot;CPANPLUS::Module&quot; object that parented this object.</dd> 
<dt><b>status()</b></dt> 
<dd>Returns the &quot;Object::Accessor&quot; object that keeps the status for this module.</dd>
</dl> <h2>STATUS ACCESSORS</h2>
<p>All accessors can be accessed as follows: <br/> $deb-&gt;status-&gt;ACCESSOR</p>
<dl> 
<dt><b>created()</b></dt> 
<dd>Boolean indicating whether the dist was created successfully. Explicitly set to 0 when failed, so a value of &quot;undef&quot; may be interpreted as &quot;not yet attempted&quot;.</dd> 
<dt><b>installed()</b></dt> 
<dd>Boolean indicating whether the dist was installed successfully. Explicitly set to 0 when failed, so a value of &quot;undef&quot; may be interpreted as &quot;not yet attempted&quot;.</dd> 
<dt><b>uninstalled()</b></dt> 
<dd>Boolean indicating whether the dist was uninstalled successfully. Explicitly set to 0 when failed, so a value of &quot;undef&quot; may be interpreted as &quot;not yet attempted&quot;.</dd> 
<dt><b>dist()</b></dt> 
<dd>The location of the final distribution. This may be a file or directory, depending on how your distribution plug in of choice works. This will be set upon a successful create.</dd>
</dl> <h3>$dist = CPANPLUS::Dist::YOUR_DIST_TYPE_HERE-&gt;new( module =&gt; MODOBJ );</h3>
<p>Create a new &quot;CPANPLUS::Dist::YOUR_DIST_TYPE_HERE&quot; object based on the provided &quot;MODOBJ&quot;.</p>
<p>*** DEPRECATED *** The optional argument &quot;format&quot; is used to indicate what type of dist you would like to create (like &quot;CPANPLUS::Dist::MM&quot; or &quot;CPANPLUS::Dist::Build&quot; and so on ).</p>
<p>&quot;CPANPLUS::Dist-&gt;new&quot; is exclusively meant as a method to be inherited by &quot;CPANPLUS::Dist::MM|Build&quot;.</p>
<p>Returns a &quot;CPANPLUS::Dist::YOUR_DIST_TYPE_HERE&quot; object on success and false on failure.</p> <h3>@dists = CPANPLUS::Dist-&gt;dist_types;</h3>
<p>Returns a list of the CPANPLUS::Dist::* classes available</p> <h3>$bool = CPANPLUS::Dist-&gt;rescan_dist_types;</h3>
<p>Rescans @INC for available dist types. Useful if you've installed new &quot;CPANPLUS::Dist::*&quot; classes and want to make them available to the current process.</p> <h3>$bool = CPANPLUS::Dist-&gt;has_dist_type( $type )</h3>
<p>Returns true if distribution type $type is loaded/supported.</p> <h3>$bool = $dist-&gt;prereq_satisfied( modobj =&gt; $modobj, version =&gt; $version_spec )</h3>
<p>Returns true if this prereq is satisfied. Returns false if it's not. Also issues an error if it seems &quot;unsatisfiable,&quot; i.e. if it can't be found on CPAN or the latest CPAN version doesn't satisfy it.</p> <h3>$configure_requires = $dist-&gt;find_configure_requires( [file =&gt; /path/to/META.yml] )</h3>
<p>Reads the configure_requires for this distribution from the META.yml or META.json file in the root directory and returns a hashref with module names and versions required.</p> <h3>$bool = $dist-&gt;_resolve_prereqs( ... )</h3>
<p>Makes sure prerequisites are resolved</p>

<pre>    format          The dist class to use to make the prereqs
                    (ie. CPANPLUS::Dist::MM)
    prereqs         Hash of the prerequisite modules and their versions
    target          What to do with the prereqs.
                        create  =&gt; Just build them
                        install =&gt; Install them
                        ignore  =&gt; Ignore them
    prereq_build    If true, always build the prereqs even if already
                    resolved
    verbose         Be verbose
    force           Force the prereq to be built, even if already resolved
</pre>
