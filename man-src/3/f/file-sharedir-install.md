---
title: "File::ShareDir::Install(3)"
name: "file-sharedir-install"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-sharedir-install/"
description: "File::ShareDir::Install – Install shared files"
---

<p>File::ShareDir::Install – Install shared files</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>    use ExtUtils::MakeMaker;
    use File::ShareDir::Install;
    install_share 'share';
    install_share dist =&gt; 'dist-share';
    install_share module =&gt; 'My::Module' =&gt; 'other-share';
    WriteMakefile( ... );       # As you normally would
    package MY;
    use File::ShareDir::Install qw(postamble);</code></pre><h2>DESCRIPTION</h2>
<p>File::ShareDir::Install allows you to install read-only data files from a distribution. It is a companion module to File::ShareDir, which allows you to locate these files after installation.</p>
<p>It is a port of Module::Install::Share to ExtUtils::MakeMaker with the improvement of only installing the files you want; &quot;.svn&quot;, &quot;.git&quot; and other source-control junk will be ignored.</p>
<p>Please note that this module installs read-only data files; empty directories will be ignored.</p> <h2>EXPORT</h2> <h3>install_share</h3>
<pre>    install_share $dir;
    install_share dist =&gt; $dir;
    install_share module =&gt; $module, $dir;
</pre>
<p>Causes all the files in $dir and its sub-directories to be installed into a per-dist or per-module share directory. Must be called before &quot;WriteMakefile&quot;.</p>
<p>The first 2 forms are equivalent; the files are installed in a per-distribution directory. For example &quot;/usr/lib/perl5/site_perl/auto/share/dist/My-Dist&quot;. The name of that directory can be recovered with &quot;dist_dir&quot; in File::ShareDir.</p>
<p>The last form installs files in a per-module directory. For example &quot;/usr/lib/perl5/site_perl/auto/share/module/My-Dist-Package&quot;. The name of that directory can be recovered with &quot;module_dir&quot; in File::ShareDir.</p>
<p>The parameter $dir may be an array of directories.</p>
<p>The files will be installed when you run &quot;make install&quot;. However, the list of files to install is generated when Makefile.PL is run.</p>
<p>Note that if you make multiple calls to &quot;install_share&quot; on different directories that contain the same filenames, the last of these calls takes precedence. In other words, if you do:</p>

<pre>    install_share 'share1';
    install_share 'share2';
</pre>
<p>And both &quot;share1&quot; and &quot;share2&quot; contain a file called &quot;info.txt&quot;, the file &quot;share2/info.txt&quot; will be installed into your &quot;dist_dir()&quot;.</p> <h3>delete_share</h3>
<pre>    delete_share $list;
    delete_share dist =&gt; $list;
    delete_share module =&gt; $module, $list;
</pre>
<p>Remove previously installed files or directories.</p>
<p>Unlike &quot;install_share&quot;, the last parameter is a list of files or directories that were previously installed. These files and directories will be deleted when you run &quot;make install&quot;.</p>
<p>The parameter $list may be an array of files or directories.</p>
<p>Deletion happens in-order along with installation. This means that you may delete all previously installed files by putting the following at the top of your Makefile.PL.</p>

<pre>    delete_share '.';
</pre>
<p>You can also selectively remove some files from installation.</p>

<pre>    install_share 'some-dir';
    if( ... ) {
        delete_share 'not-this-file.rc';
    }
</pre> <h3>postamble</h3>
<p>This function must be exported into the MY package. You will normally do this with the following.</p>

<pre>    package MY;
    use File::ShareDir::Install qw( postamble );
</pre>
<p>If you need to overload postamble, use the following.</p>

<pre>    package MY;
    use File::ShareDir::Install;
    sub postamble {
        my $self = shift;
        my @ret = File::ShareDir::Install::postamble( $self );
        # ... add more things to @ret;
        return join &quot;\n&quot;, @ret;
    }
</pre> <h2>CONFIGURATION</h2>
<p>Two variables control the handling of dot-files and dot-directories.</p>
<p>A dot-file has a filename that starts with a period (.). For example &quot;.htaccess&quot;. A dot-directory is a directory that starts with a period (.). For example &quot;.config/&quot;. Not all filesystems support the use of dot-files.</p> <h3>$INCLUDE_DOTFILES</h3>
<p>If set to a true value, dot-files will be copied. Default is false.</p> <h3>$INCLUDE_DOTDIRS</h3>
<p>If set to a true value, the files inside dot-directories will be copied. Known version control directories are still ignored. Default is false.</p> <h3>Note</h3>
<p>These variables only influence subsequent calls to &quot;install_share()&quot;. This allows you to control the behaviour for each directory.</p>
<p>For example:</p>

<pre>    $INCLUDE_DOTDIRS = 1;
    install_share 'share1';
    $INCLUDE_DOTFILES = 1;
    $INCLUDE_DOTDIRS = 0;
    install_share 'share2';
</pre>
<p>The directory &quot;share1&quot; will have files in its dot-directories installed, but not dot-files. The directory &quot;share2&quot; will have files in its dot-files installed, but dot-directories will be ignored.</p> <h2>SEE ALSO</h2>
<p>File::ShareDir, Module::Install.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=File-ShareDir-Install&gt; (or bug-File-ShareDir-Install@rt.cpan.org &lt;mailto:bug-File-ShareDir-Install@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Philip Gwyn &lt;gwyn@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Shoichi Kaji &lt;skaji@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Philip Gwyn.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
