---
title: "Carton(3)"
name: "carton"
section: "3"
letter: "c"
url: "/docs/linux/man/3-carton/"
description: "Carton – Perl module dependency manager (aka Bundler for Perl)"
---

<p>Carton – Perl module dependency manager (aka Bundler for Perl)</p> <h2>SYNOPSIS</h2>
<pre><code>  # On your development environment
  &gt; cat cpanfile
  requires 'Plack', '0.9980';
  requires 'Starman', '0.2000';
  &gt; carton install
  &gt; git add cpanfile cpanfile.snapshot
  &gt; git commit -m "add Plack and Starman"
  # Other developer's machine, or on a deployment box
  &gt; carton install
  &gt; carton exec starman -p 8080 myapp.psgi
  # carton exec is optional
  &gt; perl -Ilocal/lib/perl5 local/bin/starman -p 8080 myapp.psgi
  &gt; PERL5LIB=/path/to/local/lib/perl5 /path/to/local/bin/starman -p 8080 myapp.psgi</code></pre><h2>AVAILABILITY</h2>
<p>Carton only works with perl installation with the complete set of core modules. If you use perl installed by a vendor package with modules stripped from core, Carton is not expected to work correctly.</p>
<p>Also, Carton requires you to run your command/application with &quot;carton exec&quot; command or to include the <i>local/lib/perl5</i> directory in your Perl library search path (using &quot;PERL5LIB&quot;, &quot;-I&quot;, or lib).</p> <h2>DESCRIPTION</h2>
<p>carton is a command line tool to track the Perl module dependencies for your Perl application. Dependencies are declared using cpanfile format, and the managed dependencies are tracked in a <i>cpanfile.snapshot</i> file, which is meant to be version controlled, and the snapshot file allows other developers of your application will have the exact same versions of the modules.</p>
<p>For &quot;cpanfile&quot; syntax, see cpanfile documentation.</p> <h2>TUTORIAL</h2> <h3>Initializing the environment</h3>
<p>carton will use the <i>local</i> directory to install modules into. You're recommended to exclude these directories from the version control system.</p>

<pre>  &gt; echo local/ &gt;&gt; .gitignore
  &gt; git add cpanfile cpanfile.snapshot
  &gt; git commit -m &quot;Start using carton&quot;
</pre> <h3>Tracking the dependencies</h3>
<p>You can manage the dependencies of your application via &quot;cpanfile&quot;.</p>

<pre>  # cpanfile
  requires 'Plack', '0.9980';
  requires 'Starman', '0.2000';
</pre>
<p>And then you can install these dependencies via:</p>

<pre>  &gt; carton install
</pre>
<p>The modules are installed into your <i>local</i> directory, and the dependencies tree and version information are analyzed and saved into <i>cpanfile.snapshot</i> in your directory.</p>
<p>Make sure you add <i>cpanfile</i> and <i>cpanfile.snapshot</i> to your version controlled repository and commit changes as you update dependencies. This will ensure that other developers on your app, as well as your deployment environment, use exactly the same versions of the modules you just installed.</p>

<pre>  &gt; git add cpanfile cpanfile.snapshot
  &gt; git commit -m &quot;Added Plack and Starman&quot;
</pre> <h3>Specifying a CPAN distribution</h3>
<p>You can pin a module resolution to a specific distribution using a combination of &quot;dist&quot;, &quot;mirror&quot; and &quot;url&quot; options in &quot;cpanfile&quot;.</p>

<pre>  # specific distribution on PAUSE
  requires 'Plack', '== 0.9980',
    dist =&gt; 'MIYAGAWA/Plack-0.9980.tar.gz';
  # local mirror (darkpan)
  requires 'Plack', '== 0.9981',
    dist =&gt; 'MYCOMPANY/Plack-0.9981-p1.tar.gz',
    mirror =&gt; 'https://pause.local/';
  # URL
  requires 'Plack', '== 1.1000',
    url =&gt; 'https://pause.local/authors/id/M/MY/MYCOMPANY/Plack-1.1000.tar.gz';
</pre> <h3>Deploying your application</h3>
<p>Once you've done installing all the dependencies, you can push your application directory to a remote machine (excluding <i>local</i> and <i>.carton</i>) and run the following command:</p>

<pre>  &gt; carton install --deployment
</pre>
<p>This will look at the <i>cpanfile.snapshot</i> and install the exact same versions of the dependencies into <i>local</i>, and now your application is ready to run.</p>
<p>The &quot;--deployment&quot; flag makes sure that carton will only install modules and versions available in your snapshot, and won't fallback to query for CPAN Meta DB for missing modules.</p> <h3>Bundling modules</h3>
<p>carton can bundle all the tarballs for your dependencies into a directory so that you can even install dependencies that are not available on CPAN, such as internal distribution aka DarkPAN.</p>

<pre>  &gt; carton bundle
</pre>
<p>will bundle these tarballs into <i>vendor/cache</i> directory, and</p>

<pre>  &gt; carton install --cached
</pre>
<p>will install modules using this local cache. Combined with &quot;--deployment&quot; option, you can avoid querying for a database like CPAN Meta DB or downloading files from CPAN mirrors upon deployment time.</p>
<p>As of Carton v1.0.32, the bundle also includes a package index allowing you to simply use cpanm (which has a standalone version) instead of installing Carton on a remote machine.</p>

<pre>  &gt; cpanm -L local --from &quot;$PWD/vendor/cache&quot; --installdeps --notest --quiet .
</pre> <h2>PERL VERSIONS</h2>
<p>When you take a snapshot in one perl version and deploy on another (different) version, you might have troubles with core modules.</p>
<p>The simplest solution, which might not work for everybody, is to use the same version of perl in the development and deployment.</p>
<p>To enforce that, you're recommended to use plenv and &quot;.perl-version&quot; to lock perl versions in development.</p>
<p>You can also specify the minimum perl required in &quot;cpanfile&quot;:</p>

<pre>  requires 'perl', '5.16.3';
</pre>
<p>and carton (and cpanm) will give you errors when deployed on hosts with perl lower than the specified version.</p> <h2>COMMUNITY</h2>
<dl> 
<dt>&lt;https://github.com/perl-carton/carton&gt;</dt> 
<dd>Code repository, Wiki and Issue Tracker</dd>
</dl> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>COPYRIGHT</h2>
<p>Tatsuhiko Miyagawa 2011-</p> <h2>LICENSE</h2>
<p>This software is licensed under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Carmel</p>
<p>cpanm</p>
<p>cpanfile</p>
<p>Bundler &lt;http://gembundler.com/&gt;</p>
<p>pip &lt;http://pypi.python.org/pypi/pip&gt;</p>
<p>npm &lt;http://npmjs.org/&gt;</p>
<p>perlrocks &lt;https://github.com/gugod/perlrocks&gt;</p>
<p>only</p>
