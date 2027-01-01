---
title: "CPANPLUS::Hacking(3)"
name: "cpanplus-hacking"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-hacking/"
description: "CPANPLUS::Hacking – developing CPANPLUS"
---

<p>CPANPLUS::Hacking – developing CPANPLUS</p> <h2>DESCRIPTION</h2>
<p>This document attempts to describe how to develop with the CPANPLUS environment most easily, how certain things work and why.</p>
<p>This is basically a quick-start guide to people who want to add features or patches to CPANPLUS.</p> <h2>OBTAINING CPANPLUS</h2>
<p>Checkout CPANPLUS from its GIT repository at &lt;https://github.com/jib/cpanplus-devel&gt; .</p> <h2>INSTALLING CPANPLUS</h2>
<p>CPANPLUS follows the standard perl module installation process:</p>

<pre>    perl Makefile.PL
    make
    make test
    make install
</pre> <h2>CONFIGURING CPANPLUS</h2>
<p>When running &quot;perl Makefile.PL&quot; you will be prompted to configure. If you have already done so, and merely wish to update the &quot;Makefile&quot;, simply run:</p>

<pre>    perl Makefile.PL JFDI=1
</pre>
<p>This will keep your configuration intact. Note however, if there are changes to the default configuration file &quot;Config.pm-orig&quot;, you should either delete your current config file and reconfigure, or patch your config file from the new entries in &quot;Config.pm-orig&quot;.</p> <h2>RUNNING CPANPLUS FROM DEVELOPMENT ENVIRONMENT</h2>
<p>If you'd rather not install the development version to your &quot;site_perl&quot; directory, that's no problem. You can set your &quot;PERL5LIB&quot; environment variable to CPANPLUS' &quot;lib&quot; directory, and you can run it from there.</p> <h2>RUNNING CPANPLUS TESTS</h2>
<p>Tests are what tells us if CPANPLUS is working. If a test is not working, try to run it explicitly like this:</p>

<pre>    perl -I/path/to/cpanplus/lib t/XX_name_of_test.t 1
</pre>
<p>The extra '1' makes sure that all the messages and errors (they might be errors we're testing for!) are being printed rather than kept quiet. This is a great way to find out the context of any failures that may occur.</p>
<p>If you believe this test failure proves a bug in CPANPLUS, the long output of the test file is something we'd like to see alongside your bug report.</p> <h2>FINDING BUGS</h2>
<p>Sometimes you might find bugs in CPANPLUS' behaviour. If you encounter these in a development snapshot, we'd appreciate a complete patch (as described below in the &quot;SENDING PATCHES&quot; section.</p>
<p>If it's way over your head, then of course reporting the bug is always better than not reporting it at all. Before you do so though, make sure you have the <b>latest</b> development snapshot, and the bug still persists there. If so, report the bug to this address:</p>

<pre>    bug-cpanplus@rt.cpan.org
</pre>
<p>A good &quot;patch&quot; would have the following characteristics:</p>
<dl> 
<dt>Problem description</dt> 
<dd>Describe clearly what the bug is you found, and what it should have done instead.</dd> 
<dt>Program demonstrating the bug</dt> 
<dd>Show us how to reproduce the bug, in a simple of a program as possible</dd> 
<dt>[OPTIONAL] A patch to the test suite to test for the bug</dt> 
<dd>Amend our test suite by making sure this bug will be found in this, and future versions of CPANPLUS (see &quot;SUPPLYING PATCHES&quot;)</dd> 
<dt>[OPTIONAL] A patch to the code + tests + documentation</dt> 
<dd>Fix the bug, update the docs &amp; tests. That way your bug will be gone forever :)</dd>
</dl> <h2>SUPPLYING PATCHES</h2>
<p>Patches are a good thing, and they are welcome. Especially if they fix bugs you've found along the way, or that others have reported.</p>
<p>We prefer patches in the following format:</p>
<ul> <li>In &quot;diff -u&quot; or &quot;diff -c&quot; format</li> <li>From the root of the snapshot</li> <li>Including patches for code + tests + docs</li> <li>Sent per mail to bug-cpanplus@rt.cpan.org</li> <li>With subject containing &quot;[PATCH]&quot; + description of the patch</li>
</ul>
<p>You will always be informed if a patch is applied or rejected, and in case of rejection why that is (perhaps you can tweak the patch to have it accepted after all).</p>
