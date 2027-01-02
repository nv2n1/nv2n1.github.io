---
title: "File::ShareDir::Dist(3)"
name: "file-sharedir-dist"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-sharedir-dist/"
description: "File::ShareDir::Dist – Locate per-dist shared files"
---

<p>File::ShareDir::Dist – Locate per-dist shared files</p> <h2>VERSION</h2>
<p>version 0.07</p> <h2>SYNOPSIS</h2>
<pre><code> use File::ShareDir::Dist qw( dist_share );
 
 my $dir = dist_share 'Foo-Bar-Baz';</code></pre><h2>DESCRIPTION</h2>
<p>File::ShareDir::Dist finds share directories for distributions. It is similar to File::ShareDir with a few differences:</p>
<dl> 
<dt>Only supports distribution directories.</dt> 
<dd>It doesn't support perl modules or perl class directories. I have never really needed anything other than a per-dist share directory.</dd> 
<dt>Doesn't compute filenames.</dt> 
<dd>Doesn't compute files in the share directory for you. This is what File::Spec or Path::Tiny are for.</dd> 
<dt>Doesn't support old style shares.</dt> 
<dd>For some reason there are two types. I have never seen or needed the older type.</dd> 
<dt>Hopefully doesn't find the wrong directory.</dt> 
<dd>It doesn't blindly go finding the first share directory in @INC that matches the dist name. It actually checks to see that it matches the .pm file that goes along with it. <p>That does mean that you need to have a .pm that corresponds to your dist name. This is not always the case for some older historical distributions, but it has been the recommended convention for quite some time.</p> </dd> 
<dt>No non-core dependencies.</dt> 
<dd>File::ShareDir only has Class::Inspector, but since we are only doing per-dist share directories we don't even need that. <p>The goal of this project is to have no non-core dependencies for the two most recent production versions of Perl. As of this writing that means Perl 5.26 and 5.24. In the future, we &quot;may&quot; add dependencies on modules that are not part of the Perl core on older Perls.</p> </dd> 
<dt>Works in your development tree.</dt> 
<dd>Uses the heuristic, for determining if you are in a development tree, and if so, uses the common convention to find the directory named &quot;share&quot;. If you are using a relative path in @INC, if the directory &quot;share&quot; is a sibling of that relative entry in @INC and if the last element in that relative path is &quot;lib&quot;. <p>Example, if you have the directory structure:</p>  <pre> lib/Foo/Bar/Baz.pm
 share/data
    </pre> <p>and you invoke perl with</p>  <pre> % perl -Ilib -MFoo::Bar::Baz -MFile::ShareDir::Dist=dist_share -E 'say dist_share(&quot;Foo-Bar-Baz&quot;)'
    </pre> <p>&quot;dist_share&quot; will return the (absolute) path to ./share/data. If you invoked it with:</p>  <pre> % export PERL5LIB `pwd`/lib
 perl -MFoo::Bar::Baz -MFile::ShareDir::Dist=dist_share -E 'say dist_share(&quot;Foo-Bar-Baz&quot;)'
    </pre> <p>it would not. For me this covers most of my needs when developing a Perl module with a share directory.</p> <p>prove foils this heuristic by making @INC absolute paths. To get around that you can use App::Prove::Plugin::ShareDirDist.</p> </dd> 
<dt>Built in override.</dt> 
<dd>The hash %File::ShareDir::Dist::over can be used to override what &quot;dist_share&quot; returns. You can also override behavior on the command line using a dash followed by a key value pair joined by the equal sign. In other words:  <pre> % perl -MFile::ShareDir::Dist=-Foo-Bar-Baz=./share -E 'say File::ShareDir::Dist::dist_share(&quot;Foo-Bar-Baz&quot;)'
 /.../share
    </pre> <p>If neither of those work then you can set PERL_FILE_SHAREDIR_DIST to a dist name, directory pair</p>  <pre> % env PERL_FILE_SHAREDIR_DIST=Foo-Bar-Baz=`pwd`/share perl -MFile::ShareDir::Dist -E 'say File::ShareDir::Dist::dist_share(&quot;Foo-Bar-Baz&quot;)'
    </pre> <p>For File::ShareDir you have to either mock the &quot;dist_dir&quot; function or install File::ShareDir::Override. For testing you can use Test::File::ShareDir. I have never understood why such a simple concept needs three modules to do all of this.</p> </dd>
</dl> <h2>FUNCTIONS</h2>
<p>Functions must be explicitly exported. They are not exported by default.</p> <h3>dist_share</h3>
<pre> my $dir = dist_share $dist_name;
 my $dir = dist_share $module_name;
</pre>
<p>Returns the absolute path to the share directory of the given distribution.</p>
<p>As a convenience you can also use the &quot;main&quot; module name associated with the distribution. That means if you want the share directory for the dist &quot;Foo-Bar-Baz&quot; you may use either &quot;Foo-Bar-Baz&quot; or &quot;Foo::Bar::Baz&quot; to find it.</p>
<p>Returns nothing if no share directory could be found.</p> <h3>dist_config</h3>
<p>[version 0.07]</p>

<pre> my $config = dist_config $dist_name;
</pre>
<p>Returns the config at runtime as created by File::ShareDir::Dist::Install and install time.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>PERL_FILE_SHAREDIR_DIST</dt> 
<dd>Can be used to set a single dist directory override.</dd>
</dl> <h2>CAVEATS</h2>
<p>All the stuff that is in File::ShareDir but not in this module could be considered either caveats or features depending on your perspective I suppose.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>File::ShareDir::Dist::Install</dt> 
 
<dt>App::Prove::Plugin::ShareDirDist</dt> 
 
<dt>App::Yath::Plugin::ShareDirDist</dt> 

</dl> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Yanick Champoux (yanick)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017,2018 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
