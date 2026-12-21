---

title: "perlivp(1)"
name: "perlivp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlivp/"
description: "perlivp – Perl Installation Verification Procedure"
---

<p>perlivp – Perl Installation Verification Procedure</p> <h2>SYNOPSIS</h2>
<pre><code>perlivp [-p] [-v] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>perlivp</b> program is set up at Perl source code build time to test the Perl version it was built under. It can be used after running:</p>

<pre>    make install
</pre>
<p>(or your platform's equivalent procedure) to verify that <b>perl</b> and its libraries have been installed correctly. A correct installation is verified by output that looks like:</p>

<pre>    ok 1
    ok 2
</pre>
<p>etc.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> help</dt> 
<dd>Prints out a brief help message.</dd> 
<dt><b>-p</b> print preface</dt> 
<dd>Gives a description of each test prior to performing it.</dd> 
<dt><b>-v</b> verbose</dt> 
<dd>Gives more detailed information about each test, after it has been performed. Note that any failed tests ought to print out some extra information whether or not -v is thrown.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<ul> <li>print &quot;# Perl binary '$perlpath' does not appear executable.\n&quot;; <p>Likely to occur for a perl binary that was not properly installed. Correct by conducting a proper installation.</p> </li> <li>print &quot;# Perl version '$]' installed, expected $ivp_VERSION.\n&quot;; <p>Likely to occur for a perl that was not properly installed. Correct by conducting a proper installation.</p> </li> <li>print &quot;# Perl \@INC directory '$_' does not appear to exist.\n&quot;; <p>Likely to occur for a perl library tree that was not properly installed. Correct by conducting a proper installation.</p> </li> <li>print &quot;# Needed module '$_' does not appear to be properly installed.\n&quot;; <p>One of the two modules that is used by perlivp was not present in the installation. This is a serious error since it adversely affects perlivp's ability to function. You may be able to correct this by performing a proper perl installation.</p> </li> <li>print &quot;# Required module '$_' does not appear to be properly installed.\n&quot;; <p>An attempt to &quot;eval &quot;require $module&quot;&quot; failed, even though the list of extensions indicated that it should succeed. Correct by conducting a proper installation.</p> </li> <li>print &quot;# Unnecessary module 'bLuRfle' appears to be installed.\n&quot;; <p>This test not coming out ok could indicate that you have in fact installed a bLuRfle.pm module or that the &quot;eval &quot; require \&quot;$module_name.pm\&quot;; &quot;&quot; test may give misleading results with your installation of perl. If yours is the latter case then please let the author know.</p> </li> <li>print &quot;# file&quot;,+($#missing == 0) ? '' : 's',&quot; missing from installation:\n&quot;; <p>One or more files turned up missing according to a run of &quot;ExtUtils::Installed -&gt; validate()&quot; over your installation. Correct by conducting a proper installation.</p> </li>
</ul>
<p>For further information on how to conduct a proper installation consult the INSTALL file that comes with the perl source and the README file for your platform.</p> <h2>AUTHOR</h2>
<p>Peter Prymmer</p>
