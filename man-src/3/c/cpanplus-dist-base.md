---
title: "CPANPLUS::Dist::Base(3)"
name: "cpanplus-dist-base"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-dist-base/"
description: "CPANPLUS::Dist::Base – Base class for custom distribution classes"
---

<p>CPANPLUS::Dist::Base – Base class for custom distribution classes</p> <h2>SYNOPSIS</h2>
<pre><code>    package CPANPLUS::Dist::MY_IMPLEMENTATION
    use base 'CPANPLUS::Dist::Base';
    sub prepare {
        my $dist = shift;
        ### do the 'standard' things
        $dist-&gt;SUPER::prepare( @_ ) or return;
        ### do MY_IMPLEMENTATION specific things
        ...
        ### don't forget to set the status!
        return $dist-&gt;status-&gt;prepared( $SUCCESS ? 1 : 0 );
    }</code></pre><h2>DESCRIPTION</h2>
<p>CPANPLUS::Dist::Base functions as a base class for all custom distribution implementations. It does all the mundane work CPANPLUS would have done without a custom distribution, so you can override just the parts you need to make your own implementation work.</p> <h2>FLOW</h2>
<p>Below is a brief outline when and in which order methods in this class are called:</p>

<pre>    $Class-&gt;format_available;   # can we use this class on this system?
    $dist-&gt;init;                # set up custom accessors, etc
    $dist-&gt;prepare;             # find/write meta information
    $dist-&gt;create;              # write the distribution file
    $dist-&gt;install;             # install the distribution file
    $dist-&gt;uninstall;           # remove the distribution (OPTIONAL)
</pre> <h2>METHODS</h2> <h3>@subs = $Class-&gt;methods</h3>
<p>Returns a list of methods that this class implements that you can override.</p> <h3>$bool = $Class-&gt;format_available</h3>
<p>This method is called when someone requests a module to be installed via the superclass. This gives you the opportunity to check if all the needed requirements to build and install this distribution have been met.</p>
<p>For example, you might need a command line program, or a certain perl module installed to do your job. Now is the time to check.</p>
<p>Simply return true if the request can proceed and false if it can not.</p>
<p>The &quot;CPANPLUS::Dist::Base&quot; implementation always returns true.</p> <h3>$bool = $dist-&gt;init</h3>
<p>This method is called just after the new dist object is set up and before the &quot;prepare&quot; method is called. This is the time to set up the object so it can be used with your class.</p>
<p>For example, you might want to add extra accessors to the &quot;status&quot; object, which you might do as follows:</p>

<pre>    $dist-&gt;status-&gt;mk_accessors( qw[my_implementation_accessor] );
</pre>
<p>The &quot;status&quot; object is implemented as an instance of the &quot;Object::Accessor&quot; class. Please refer to its documentation for details.</p>
<p>Return true if the initialization was successful, and false if it was not.</p>
<p>The &quot;CPANPLUS::Dist::Base&quot; implementation does not alter your object and always returns true.</p> <h3>$bool = $dist-&gt;prepare</h3>
<p>This runs the preparation step of your distribution. This step is meant to set up the environment so the &quot;create&quot; step can create the actual distribution(file). A &quot;prepare&quot; call in the standard &quot;ExtUtils::MakeMaker&quot; distribution would, for example, run &quot;perl Makefile.PL&quot; to find the dependencies for a distribution. For a &quot;debian&quot; distribution, this is where you would write all the metafiles required for the &quot;dpkg-*&quot; tools.</p>
<p>The &quot;CPANPLUS::Dist::Base&quot; implementation simply calls the underlying distribution class (Typically &quot;CPANPLUS::Dist::MM&quot; or &quot;CPANPLUS::Dist::Build&quot;).</p>
<p>Sets &quot;$dist-&gt;status-&gt;prepared&quot; to the return value of this function. If you override this method, you should make sure to set this value.</p> <h3>$bool = $dist-&gt;create</h3>
<p>This runs the creation step of your distribution. This step is meant to follow up on the &quot;prepare&quot; call, that set up your environment so the &quot;create&quot; step can create the actual distribution(file). A &quot;create&quot; call in the standard &quot;ExtUtils::MakeMaker&quot; distribution would, for example, run &quot;make&quot; and &quot;make test&quot; to build and test a distribution. For a &quot;debian&quot; distribution, this is where you would create the actual &quot;.deb&quot; file using &quot;dpkg&quot;.</p>
<p>The &quot;CPANPLUS::Dist::Base&quot; implementation simply calls the underlying distribution class (Typically &quot;CPANPLUS::Dist::MM&quot; or &quot;CPANPLUS::Dist::Build&quot;).</p>
<p>Sets &quot;$dist-&gt;status-&gt;dist&quot; to the location of the created distribution. If you override this method, you should make sure to set this value.</p>
<p>Sets &quot;$dist-&gt;status-&gt;created&quot; to the return value of this function. If you override this method, you should make sure to set this value.</p> <h3>$bool = $dist-&gt;install</h3>
<p>This runs the install step of your distribution. This step is meant to follow up on the &quot;create&quot; call, which prepared a distribution(file) to install. A &quot;create&quot; call in the standard &quot;ExtUtils::MakeMaker&quot; distribution would, for example, run &quot;make install&quot; to copy the distribution files to their final destination. For a &quot;debian&quot; distribution, this is where you would run &quot;dpkg --install&quot; on the created &quot;.deb&quot; file.</p>
<p>The &quot;CPANPLUS::Dist::Base&quot; implementation simply calls the underlying distribution class (Typically &quot;CPANPLUS::Dist::MM&quot; or &quot;CPANPLUS::Dist::Build&quot;).</p>
<p>Sets &quot;$dist-&gt;status-&gt;installed&quot; to the return value of this function. If you override this method, you should make sure to set this value.</p> <h3>$bool = $dist-&gt;uninstall</h3>
<p>This runs the uninstall step of your distribution. This step is meant to remove the distribution from the file system. A &quot;uninstall&quot; call in the standard &quot;ExtUtils::MakeMaker&quot; distribution would, for example, run &quot;make uninstall&quot; to remove the distribution files the file system. For a &quot;debian&quot; distribution, this is where you would run &quot;dpkg --uninstall PACKAGE&quot;.</p>
<p>The &quot;CPANPLUS::Dist::Base&quot; implementation simply calls the underlying distribution class (Typically &quot;CPANPLUS::Dist::MM&quot; or &quot;CPANPLUS::Dist::Build&quot;).</p>
<p>Sets &quot;$dist-&gt;status-&gt;uninstalled&quot; to the return value of this function. If you override this method, you should make sure to set this value.</p>
