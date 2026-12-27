---
title: "ExtUtils::Command::MM(3)"
name: "extutils-command-mm"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-command-mm/"
description: "ExtUtils::Command::MM – Commands for the MM's to use in Makefiles"
---

<p>ExtUtils::Command::MM – Commands for the MM's to use in Makefiles</p> <h2>SYNOPSIS</h2>
<pre><code>  perl "-MExtUtils::Command::MM" -e "function" "--" arguments...</code></pre><h2>DESCRIPTION</h2>
<p><b>FOR INTERNAL USE ONLY!</b> The interface is not stable.</p>
<p>ExtUtils::Command::MM encapsulates code which would otherwise have to be done with large &quot;one&quot; liners.</p>
<p>Any $(FOO) used in the examples are make variables, not Perl.</p>
<dl> 
<dt><b>test_harness</b></dt> 
<dd> <pre>  test_harness($verbose, @test_libs);
    </pre> <p>Runs the tests on @ARGV via Test::Harness passing through the $verbose flag. Any @test_libs will be unshifted onto the test's @INC.</p> <p>@test_libs are run in alphabetical order.</p> </dd> 
<dt><b>pod2man</b></dt> 
<dd> <pre>  pod2man( '--option=value',
           $podfile1 =&gt; $manpage1,
           $podfile2 =&gt; $manpage2,
           ...
         );
  # or args on @ARGV
    </pre> <p><b>pod2man()</b> is a function performing most of the duties of the pod2man program. Its arguments are exactly the same as pod2man as of 5.8.0 with the addition of:</p>  <pre>    --perm_rw   octal permission to set the resulting manpage to
    </pre> <p>And the removal of:</p>  <pre>    --verbose/-v
    --help/-h
    </pre> <p>If no arguments are given to pod2man it will read from @ARGV.</p> <p>If Pod::Man is unavailable, this function will warn and return undef.</p> </dd> 
<dt><b>warn_if_old_packlist</b></dt> 
<dd> <pre>  perl &quot;-MExtUtils::Command::MM&quot; -e warn_if_old_packlist &lt;somefile&gt;
    </pre> <p>Displays a warning that an old packlist file was found. Reads the filename from @ARGV.</p> </dd> 
<dt><b>perllocal_install</b></dt> 
<dd> <pre>    perl &quot;-MExtUtils::Command::MM&quot; -e perllocal_install
        &lt;type&gt; &lt;module name&gt; &lt;key&gt; &lt;value&gt; ...
    # VMS only, key|value pairs come on STDIN
    perl &quot;-MExtUtils::Command::MM&quot; -e perllocal_install
        &lt;type&gt; &lt;module name&gt; &lt; &lt;key&gt;|&lt;value&gt; ...
    </pre> <p>Prints a fragment of POD suitable for appending to perllocal.pod. Arguments are read from @ARGV.</p> <p>'type' is the type of what you're installing. Usually 'Module'.</p> <p>'module name' is simply the name of your module. (Foo::Bar)</p> <p>Key/value pairs are extra information about the module. Fields include:</p>  <pre>    installed into      which directory your module was out into
    LINKTYPE            dynamic or static linking
    VERSION             module version number
    EXE_FILES           any executables installed in a space separated
                        list
    </pre> </dd> 
<dt><b>uninstall</b></dt> 
<dd> <pre>    perl &quot;-MExtUtils::Command::MM&quot; -e uninstall &lt;packlist&gt;
    </pre> <p>A wrapper around <b>ExtUtils::Install::uninstall()</b>. Warns that uninstallation is deprecated and doesn't actually perform the uninstallation.</p> </dd> 
<dt><b>test_s</b></dt> 
<dd> <pre>   perl &quot;-MExtUtils::Command::MM&quot; -e test_s &lt;file&gt;
    </pre> <p>Tests if a file exists and is not empty (size &gt; 0). <i>Exits</i> with 0 if it does, 1 if it does not.</p> </dd> 
<dt><b>cp_nonempty</b></dt> 
<dd> <pre>  perl &quot;-MExtUtils::Command::MM&quot; -e cp_nonempty &lt;srcfile&gt; &lt;dstfile&gt; &lt;perm&gt;
    </pre> <p>Tests if the source file exists and is not empty (size &gt; 0). If it is not empty it copies it to the given destination with the given permissions.</p> </dd>
</dl>
