---
title: "PAR::Dist(3)"
name: "par-dist"
section: "3"
letter: "p"
url: "/docs/linux/man/3-par-dist/"
description: "PAR::Dist – Create and manipulate PAR distributions"
---

<p>PAR::Dist – Create and manipulate PAR distributions</p> <h2>SYNOPSIS</h2>
<p>As a shell command:</p><pre><code>    % perl -MPAR::Dist -eblib_to_par</code></pre><p>In programs:</p><pre><code>    use PAR::Dist;
    my $dist = blib_to_par(); # make a PAR file using ./blib/
    install_par($dist);       # install it into the system
    uninstall_par($dist);     # uninstall it from the system
    sign_par($dist);          # sign it using Module::Signature
    verify_par($dist);        # verify it using Module::Signature
    install_par("http://foo.com/DBI-1.37-MSWin32-5.8.0.par"); # works too
    install_par("http://foo.com/DBI-1.37"); # auto-appends archname + perlver
    install_par("cpan://SMUELLER/PAR-Packer-0.975"); # uses CPAN author directory</code></pre><h2>DESCRIPTION</h2>
<p>This module creates and manipulates <i>PAR distributions</i>. They are architecture-specific <b>PAR</b> files, containing everything under <i>blib/</i> of CPAN distributions after their &quot;make&quot; or &quot;Build&quot; stage, a <i>META.yml</i> describing metadata of the original CPAN distribution, and a <i>MANIFEST</i> detailing all files within it. Digitally signed PAR distributions will also contain a <i>SIGNATURE</i> file.</p>
<p>The naming convention for such distributions is:</p>

<pre>    $NAME-$VERSION-$ARCH-$PERL_VERSION.par
</pre>
<p>For example, &quot;PAR-Dist-0.01-i386-freebsd-5.8.0.par&quot; corresponds to the 0.01 release of &quot;PAR-Dist&quot; on CPAN, built for perl 5.8.0 running on &quot;i386-freebsd&quot;.</p> <h2>FUNCTIONS</h2>
<p>Several functions are exported by default. Unless otherwise noted, they can take either a hash of named arguments, a single argument (taken as $path by &quot;blib_to_par&quot; and $dist by other functions), or no arguments (in which case the first PAR file in the current directory is used).</p>
<p>Therefore, under a directory containing only a single <i>test.par</i>, all invocations below are equivalent:</p>

<pre>    % perl -MPAR::Dist -e&quot;install_par( dist =&gt; 'test.par' )&quot;
    % perl -MPAR::Dist -e&quot;install_par( 'test.par' )&quot;
    % perl -MPAR::Dist -einstall_par;
</pre>
<p>If $dist resembles a URL, &quot;LWP::Simple::mirror&quot; is called to mirror it locally under $ENV{PAR_TEMP} (or &quot;$TEMP/par/&quot; if unspecified), and the function will act on the fetched local file instead. If the URL begins with &quot;cpan://AUTHOR/&quot;, it will be expanded automatically to the author's CPAN directory (e.g. &quot;http://www.cpan.org/modules/by-authors/id/A/AU/AUTHOR/&quot;).</p>
<p>If $dist does not have a file extension beginning with a letter or underscore, a dash and $suffix ($ARCH-$PERL_VERSION.par by default) will be appended to it.</p> <h3>blib_to_par</h3>
<p>Takes key/value pairs as parameters or a single parameter indicating the path that contains the <i>blib/</i> subdirectory.</p>
<p>Builds a PAR distribution from the <i>blib/</i> subdirectory under &quot;path&quot;, or under the current directory if unspecified. If <i>blib/</i> does not exist, it automatically runs <i>Build</i>, <i>make</i>, <i>Build.PL</i> or <i>Makefile.PL</i> to create it.</p>
<p>Returns the filename of the generated PAR distribution.</p>
<p>Valid parameters are:</p>
<dl> 
<dt>path</dt> 
<dd>Sets the path which contains the <i>blib/</i> subdirectory from which the PAR distribution will be generated.</dd> 
<dt>name, version, suffix</dt> 
<dd>These attributes set the name, version and platform specific suffix of the distribution. Name and version can be automatically determined from the distributions <i>META.yml</i> or <i>Makefile.PL</i> files. <p>The suffix is generated from your architecture name and your version of perl by default.</p> </dd> 
<dt>dist</dt> 
<dd>The output filename for the PAR distribution.</dd> 
<dt>quiet</dt> 
<dd>Set to true to suppress as much output as possible.</dd>
</dl> <h3>install_par</h3>
<p>Installs a PAR distribution into the system, using &quot;ExtUtils::Install::install_default&quot;.</p>
<p>If only a single parameter is given, it is treated as the value for the &quot;dist&quot; parameter.</p>
<p>Valid named parameters are:</p>
<dl> 
<dt>dist</dt> 
<dd>The .par file to install. The heuristics outlined in the <b>FUNCTIONS</b> section above apply.</dd> 
<dt>prefix</dt> 
<dd>This string will be prepended to all installation paths. If it isn't specified, the environment variable &quot;PERL_INSTALL_ROOT&quot; is used as a prefix.</dd> 
<dt>uninstall_shadows</dt> 
<dd>This corresponds to the &quot;uninstall_shadows&quot; option of ExtUtils::Install. Quoting its manual: If &quot;uninstall_shadows&quot; is set to true, any differing versions throughout @INC will be uninstalled. This is &quot;make install UNINST=1&quot;.</dd> 
<dt>verbose</dt> 
<dd>This corresponds to the &quot;verbose&quot; option of ExtUtils::Install. According to its manual: If &quot;verbose&quot; is true, will print out each file removed. This is &quot;make install VERBINST=1&quot;. &quot;verbose&quot; values going up to 5 show increasingly more diagnostics output. <p>Default verbosity for PAR::Dist is 1.</p> </dd>
</dl>
<p>If you're just going to install into the running perl like everything else, you can stop reading the rest of this section now.</p>
<p>Additionally, you can use several parameters to change the default installation destinations. You don't usually have to worry about this unless you are installing into a user-local directory. The following section outlines the parameter names and default settings:</p>

<pre>  Parameter         From          To
  inst_lib          blib/lib      $Config{installsitelib} (*)
  inst_archlib      blib/arch     $Config{installsitearch}
  inst_script       blib/script   $Config{installscript}
  inst_bin          blib/bin      $Config{installbin}
  inst_man1dir      blib/man1     $Config{installman1dir}
  inst_man3dir      blib/man3     $Config{installman3dir}
  packlist_read                   $Config{sitearchexp}/auto/$name/.packlist
  packlist_write                  $Config{installsitearch}/auto/$name/.packlist
</pre>
<p>The &quot;packlist_write&quot; parameter is used to control where the <i>.packlist</i> file is written to. (Necessary for uninstallation.) The &quot;packlist_read&quot; parameter specifies a .packlist file to merge in if it exists. By setting any of the above installation targets to &quot;undef&quot;, you can remove that target altogether. For example, passing &quot;inst_man1dir =&gt; undef, inst_man3dir =&gt; undef&quot; means that the contained manual pages won't be installed. This is not available for the packlists.</p>
<p>Again, the defaults will be the normal <i>site</i> paths from %Config.</p>
<p>(*) If the &quot;.par&quot;'s <i>inst_archlib</i> section (normally &quot;blib/arch&quot;) isn't empty, the code in <i>inst_lib</i> (normally &quot;blib/lib&quot;) is also installed into the <i>inst_archlib</i> path. This makes sense for XS modules. If, however, you override &quot;inst_lib&quot;, this automatic conversion is also overridden! You can use the named parameter &quot;auto_inst_lib_conversion =&gt; 1&quot; to re-enable the conversion for custom <i>inst_lib</i>'s.</p>
<p>Finally, you may specify a &quot;custom_targets&quot; parameter. Its value should be a reference to a hash of custom installation targets such as</p>

<pre>  custom_targets =&gt; { 'blib/my_data' =&gt; '/some/path/my_data' }
</pre>
<p>You can use this to install the <i>.par</i> archives contents to arbitrary locations.</p> <h3>uninstall_par</h3>
<p>Uninstalls all previously installed contents of a PAR distribution, using &quot;ExtUtils::Install::uninstall&quot;.</p>
<p>Takes almost the same parameters as &quot;install_par&quot;, but naturally, the installation target parameters do not apply. The only exception to this is the &quot;packlist_read&quot; parameter which specifies the <i>.packlist</i> file to read the list of installed files from. It defaults to &quot;$Config::Config{installsitearch}/auto/$name/.packlist&quot;.</p>
<p>Additionally, the &quot;uninstall_shadows&quot; parameter of &quot;install_par&quot; isn't available.</p> <h3>sign_par</h3>
<p>Digitally sign a PAR distribution using &quot;gpg&quot; or <b>Crypt::OpenPGP</b>, via <b>Module::Signature</b>.</p> <h3>verify_par</h3>
<p>Verify the digital signature of a PAR distribution using &quot;gpg&quot; or <b>Crypt::OpenPGP</b>, via <b>Module::Signature</b>.</p>
<p>Returns a boolean value indicating whether verification passed; $! is set to the return code of &quot;Module::Signature::verify&quot;.</p> <h3>merge_par</h3>
<p><i>Note:</i> Since version 0.32 of PAR::Dist, this function requires a YAML reader. The order of precedence is:</p>

<pre>  YAML:XS YAML YAML::Syck YAML::Tiny
</pre>
<p>Merges two or more PAR distributions into one. First argument must be the name of the distribution you want to merge all others into. Any following arguments will be interpreted as the file names of further PAR distributions to merge into the first one.</p>

<pre>  merge_par('foo.par', 'bar.par', 'baz.par')
</pre>
<p>This will merge the distributions &quot;foo.par&quot;, &quot;bar.par&quot; and &quot;baz.par&quot; into the distribution &quot;foo.par&quot;. &quot;foo.par&quot; will be overwritten!</p>
<p>The original META.yml of &quot;foo.par&quot; is retained, but augmented with any &quot;provides&quot;, &quot;requires&quot;, &quot;recommends&quot;, &quot;build_requires&quot;, and &quot;configure_requires&quot; sections from the other &quot;.par&quot; files.</p> <h3>remove_man</h3>
<p>Remove the man pages from a PAR distribution. Takes one named parameter: <i>dist</i> which should be the name (and path) of the PAR distribution file. The calling conventions outlined in the &quot;FUNCTIONS&quot; section above apply.</p>
<p>The PAR archive will be extracted, stripped of all &quot;man\d?&quot; and &quot;html&quot; subdirectories and then repackaged into the original file.</p> <h3>get_meta</h3>
<p>Opens a PAR archive and extracts the contained META.yml file. Returns the META.yml file as a string.</p>
<p>Takes one named parameter: <i>dist</i>. If only one parameter is passed, it is treated as the <i>dist</i> parameter. (Have a look at the description in the &quot;FUNCTIONS&quot; section above.)</p>
<p>Returns undef if no PAR archive or no META.yml within the archive were found.</p> <h3>parse_dist_name</h3>
<p>First argument must be a distribution file name. The file name is parsed into <i>distribution name</i>, <i>distribution version</i>, <i>architecture name</i>, and <i>perl version</i>.</p>
<p>Returns the results as a list in the above order. If any or all of the above cannot be determined, returns undef instead of the undetermined elements.</p>
<p>Supported formats are:</p>
<p>Math-Symbolic-0.502-x86_64-linux-gnu-thread-multi-5.8.7</p>
<p>Math-Symbolic-0.502</p>
<p>The &quot;.tar.gz&quot; or &quot;.par&quot; extensions as well as any preceding paths are stripped before parsing. Starting with &quot;PAR::Dist&quot; 0.22, versions containing a preceding &quot;v&quot; are parsed correctly.</p>
<p>This function is not exported by default.</p> <h3>generate_blib_stub</h3>
<p>Creates a <i>blib/lib</i> subdirectory in the current directory and prepares a <i>META.yml</i> with meta information for a new PAR distribution. First argument should be the name of the PAR distribution in a format understood by parse_dist_name(). Alternatively, named arguments resembling those of &quot;blib_to_par&quot; are accepted.</p>
<p>After running &quot;generate_blib_stub&quot; and injecting files into the <i>blib</i> directory, you can create a PAR distribution using &quot;blib_to_par&quot;. This function is useful for creating custom PAR distributions from scratch. (I.e. not from an unpacked CPAN distribution) Example:</p>

<pre>  use PAR::Dist;
  use File::Copy 'copy';
  generate_blib_stub(
    name =&gt; 'MyApp', version =&gt; '1.00'
  );
  copy('MyApp.pm', 'blib/lib/MyApp.pm');
  blib_to_par(); # generates the .par file!
</pre>
<p>&quot;generate_blib_stub&quot; will not overwrite existing files.</p> <h3>contains_binaries</h3>
<p>This function is not exported by default.</p>
<p>Opens a PAR archive tries to determine whether that archive contains platform-specific binary code.</p>
<p>Takes one named parameter: <i>dist</i>. If only one parameter is passed, it is treated as the <i>dist</i> parameter. (Have a look at the description in the &quot;FUNCTIONS&quot; section above.)</p>
<p>Throws a fatal error if the PAR archive could not be found.</p>
<p>Returns one if the PAR was found to contain binary code and zero otherwise.</p> <h2>SEE ALSO</h2>
<p>PAR, ExtUtils::Install, Module::Signature, LWP::Simple</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt; 2003-2007</p>
<p>Steffen Mueller &lt;smueller@cpan.org&gt; 2005-2011</p>
<p>PAR has a mailing list, &lt;par@perl.org&gt;, that you can write to; send an empty mail to &lt;par-subscribe@perl.org&gt; to join the list and participate in the discussion. Archives of the mailing list are available at &lt;https://www.mail-archive.com/par@perl.org/&gt; or &lt;https://groups.google.com/g/perl.par&gt;.</p>
<p>Please send bug reports to &lt;https://github.com/rschupp/PAR-Dist/issues&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2011 by Audrey Tang &lt;autrijus@autrijus.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
