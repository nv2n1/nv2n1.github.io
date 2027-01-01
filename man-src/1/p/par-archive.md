---
title: "par-archive(1)"
name: "par-archive"
section: "1"
letter: "p"
url: "/docs/linux/man/1-par-archive/"
description: "par.pl – Make and run Perl Archives"
---

<p>par.pl – Make and run Perl Archives</p> <h2>SYNOPSIS</h2>
<pre><code>(Please see pp for convenient ways to make self-contained executables, scripts or PAR archives from perl programs.)</code></pre><p>To make a PAR distribution from a CPAN module distribution:</p><pre><code>    % par.pl -p                 # make a PAR dist under the current path
    % par.pl -p Foo-0.01        # assume unpacked CPAN dist in Foo-0.01/</code></pre><p>To manipulate a PAR distribution:</p><pre><code>    % par.pl -i Foo-0.01-i386-freebsd-5.8.0.par # install
    % par.pl -i http://foo.com/Foo-0.01         # auto-appends archname + perlver
    % par.pl -i cpan://AUTRIJUS/PAR-0.74        # uses CPAN author directory
    % par.pl -u Foo-0.01-i386-freebsd-5.8.0.par # uninstall
    % par.pl -s Foo-0.01-i386-freebsd-5.8.0.par # sign
    % par.pl -v Foo-0.01-i386-freebsd-5.8.0.par # verify</code></pre><p>To use Hello.pm from ./foo.par:</p><pre><code>    % par.pl -A./foo.par -MHello
    % par.pl -A./foo -MHello    # the .par part is optional
Same thing, but search foo.par in the @INC;
    % par.pl -Ifoo.par -MHello
    % par.pl -Ifoo -MHello      # ditto</code></pre><p>Run test.pl or script/test.pl from foo.par:</p><pre><code>    % par.pl foo.par test.pl    # looks for 'main.pl' by default,
                                # otherwise run 'test.pl'</code></pre><p>To make a self-containing script containing a PAR file :</p><pre><code>    % par.pl -O./foo.pl foo.par
    % ./foo.pl test.pl          # same as above</code></pre><p>To embed the necessary non-core modules and shared objects for PAR's execution (like "Zlib", "IO", "Cwd", etc), use the -b flag:</p><pre><code>    % par.pl -b -O./foo.pl foo.par
    % ./foo.pl test.pl          # runs anywhere with core modules installed</code></pre><p>If you also wish to embed core modules along, use the -B flag instead:</p><pre><code>    % par.pl -B -O./foo.pl foo.par
    % ./foo.pl test.pl          # runs anywhere with the perl interpreter</code></pre><p>This is particularly useful when making stand-alone binary executables; see pp for details.</p><h2>DESCRIPTION</h2>
<p>This stand-alone command offers roughly the same feature as &quot;perl -MPAR&quot;, except that it takes the pre-loaded <i>.par</i> files via &quot;-Afoo.par&quot; instead of &quot;-MPAR=foo.par&quot;.</p>
<p>Additionally, it lets you convert a CPAN distribution to a PAR distribution, as well as manipulate such distributions. For more information about PAR distributions, see PAR::Dist.</p> <h3>Binary PAR loader (parl)</h3>
<p>If you have a C compiler, or a pre-built binary package of <b>PAR</b> is available for your platform, a binary version of <b>par.pl</b> will also be automatically installed as <b>parl</b>. You can use it to run <i>.par</i> files:</p>

<pre>    # runs script/run.pl in archive, uses its lib/* as libraries
    % parl myapp.par run.pl     # runs run.pl or script/run.pl in myapp.par
    % parl otherapp.pl          # also runs normal perl scripts
</pre>
<p>However, if the <i>.par</i> archive contains either <i>main.pl</i> or <i>script/main.pl</i>, it is used instead:</p>

<pre>    % parl myapp.par run.pl     # runs main.pl, with 'run.pl' as @ARGV
</pre>
<p>Finally, the &quot;-O&quot; option makes a stand-alone binary executable from a PAR file:</p>

<pre>    % parl -B -Omyapp myapp.par
    % ./myapp                   # run it anywhere without perl binaries
</pre>
<p>With the &quot;--par-options&quot; flag, generated binaries can act as &quot;parl&quot; to pack new binaries:</p>

<pre>    % ./myapp --par-options -Omyap2 myapp.par   # identical to ./myapp
    % ./myapp --par-options -Omyap3 myap3.par   # now with different PAR
</pre> <h3>Stand-alone executable format</h3>
<p>The format for the stand-alone executable is simply concatenating the following elements:</p>
<ul> <li>The executable itself <p>Either in plain-text (<i>par.pl</i>) or native executable format (<i>parl</i> or <i>parl.exe</i>).</p> </li> <li>Any number of embedded files <p>These are typically used for bootstrapping PAR's various XS dependencies. Each section contains:</p> </li>
</ul> <dl> 
<dt>The magic string &quot;&quot;FILE&quot;&quot;</dt> 
 
<dt>Length of file name in pack('N') format plus 9</dt> 
 
<dt>8 bytes of hex-encoded CRC32 of file content</dt> 
 
<dt>A single slash (&quot;&quot;/&quot;&quot;)</dt> 
 
<dt>The file name (without path)</dt> 
 
<dt>File length in pack('N') format</dt> 
 
<dt>The file's content (not compressed)</dt> 

</dl> 
<ul> <li>One PAR file <p>This is just a zip file beginning with the magic string &quot;&quot;PK\003\004&quot;&quot;.</p> </li> <li>Ending section <p>The pre-computed cache name. A pack('Z40') string of the value of -T (--tempcache) or the hash of the file, followed by &quot;\0CACHE&quot;. The hash of the file is calculated with Digest::SHA.</p> <p>A pack('N') number of the total length of FILE and PAR sections, followed by a 8-bytes magic string: &quot;&quot;\012PAR.pm\012&quot;&quot;.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>PAR, PAR::Dist, parl, pp</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;, Steffen Mueller &lt;smueller@cpan.org&gt;</p>
<p>You can write to the mailing list at &lt;par@perl.org&gt;, or send an empty mail to &lt;par-subscribe@perl.org&gt; to participate in the discussion. Archives of the mailing list are available at &lt;https://www.mail-archive.com/par@perl.org/&gt; or &lt;https://groups.google.com/g/perl.par&gt;.</p>
<p>Please submit bug reports to &lt;https://github.com/rschupp/PAR-Packer/issues&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2009 by Audrey Tang &lt;cpan@audreyt.org&gt;.</p>
<p>Neither this program nor the associated parl program impose any licensing restrictions on files generated by their execution, in accordance with the 8th article of the Artistic License:</p>

<pre>    &quot;Aggregation of this Package with a commercial distribution is
    always permitted provided that the use of this Package is embedded;
    that is, when no overt attempt is made to make this Package's
    interfaces visible to the end user of the commercial distribution.
    Such use shall not be construed as a distribution of this Package.&quot;
</pre>
<p>Therefore, you are absolutely free to place any license on the resulting executable, as long as the packed 3rd-party libraries are also available under the Artistic License.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>LICENSE</i>.</p>
