---
title: "PAR(3)"
name: "par"
section: "3"
letter: "p"
url: "/docs/linux/man/3-par/"
description: "PAR – Perl Archive Toolkit"
---

<p>PAR – Perl Archive Toolkit</p> <h2>SYNOPSIS</h2>
<pre><code>(If you want to make an executable that contains all module, scripts and data files, please consult the pp utility instead. pp used to be part of the PAR distribution but is now shipped as part of the PAR::Packer distribution instead.)</code></pre><p>Following examples assume a foo.par file in Zip format.</p><p>To use Hello.pm from ./foo.par:</p><pre><code>    % perl -MPAR=./foo.par -MHello
    % perl -MPAR=./foo -MHello          # the .par part is optional</code></pre><p>Same thing, but search foo.par in @INC:</p><pre><code>    % perl -MPAR -Ifoo.par -MHello
    % perl -MPAR -Ifoo -MHello          # ditto</code></pre><p>Following paths inside the PAR file are searched:</p><pre><code>    /lib/
    /arch/
    /i386-freebsd/              # i.e. $Config{archname}
    /5.8.0/                     # i.e. $Config{version}
    /5.8.0/i386-freebsd/        # both of the above
    /</code></pre><p>PAR files may also (recursively) contain other PAR files. All files under following paths will be considered as PAR files and searched as well:</p><pre><code>    /par/i386-freebsd/          # i.e. $Config{archname}
    /par/5.8.0/                 # i.e. $Config{version}
    /par/5.8.0/i386-freebsd/    # both of the above
    /par/</code></pre><p>Run script/test.pl or test.pl from foo.par:</p><pre><code>    % perl -MPAR foo.par test.pl        # only when $0 ends in '.par'</code></pre><p>However, if the .par archive contains either script/main.pl or main.pl, then it is used instead:</p><pre><code>    % perl -MPAR foo.par test.pl        # runs main.pl; @ARGV is 'test.pl'</code></pre><p>Use in a program:</p><pre><code>    use PAR 'foo.par';
    use Hello; # reads within foo.par
    # PAR::read_file() returns a file inside any loaded PARs
    my $conf = PAR::read_file('data/MyConfig.yaml');
    # PAR::par_handle() returns an Archive::Zip handle
    my $zip = PAR::par_handle('foo.par')
    my $src = $zip-&gt;memberNamed('lib/Hello.pm')-&gt;contents;</code></pre><p>You can also use wildcard characters:</p><pre><code>    use PAR '/home/foo/*.par';  # loads all PAR files in that directory</code></pre><p>Since version 0.950, you can also use a different syntax for loading .par archives:</p><pre><code>    use PAR { file =&gt; 'foo.par' }, { file =&gt; 'otherfile.par' };</code></pre><p>Why? Because you can also do this:</p><pre><code>    use PAR { file =&gt; 'foo.par, fallback =&gt; 1 };
    use Foo::Bar;</code></pre><p>Foo::Bar will be searched in the system libs first and loaded from foo.par if it wasn't found!</p><pre><code>    use PAR { file =&gt; 'foo.par', run =&gt; 'myscript' };
This will load foo.par as usual and then execute the script/myscript file from the archive. Note that your program will not regain control. When script/myscript exits, so does your main program. To make this more useful, you can defer this to runtime: (otherwise equivalent)
    require PAR;
    PAR-&gt;import( { file =&gt; 'foo.par', run =&gt; 'myscript' } );</code></pre><p>If you have PAR::Repository::Client installed, you can do this:</p><pre><code>    use PAR { repository =&gt; 'http://foo/bar/' };
    use Module; # not locally installed!
And PAR will fetch any modules you don't have from the specified PAR repository. For details on how this works, have a look at the SEE ALSO section below. Instead of an URL or local path, you can construct an PAR::Repository::Client object manually and pass that to PAR. If you specify the "install =&gt; 1" option in the "use PAR" line above, the distribution containing "Module" will be permanently installed on your system. ("use PAR { repository =&gt; 'http://foo/bar', install =&gt; 1 };")</code></pre><p>Furthermore, there is an "upgrade =&gt; 1" option that checks for upgrades in the repository in addition to installing. Please note that an upgraded version of a module is only loaded on the next run of your application.</p><p>Adding the "dependencies =&gt; 1" option will enable PAR::Repository::Client's static dependency resolution (PAR::Repository::Client 0.23 and up).</p><pre><code>Finally, you can combine the "run" and "repository" options to run an application directly from a repository! (And you can add the "install" option, too.)
  use PAR { repository =&gt; 'http://foo/bar/', run =&gt; 'my_app' };
  # Will not reach this point as we executed my_app,</code></pre><h2>DESCRIPTION</h2>
<p>This module lets you use special zip files, called <b>P</b>erl <b>Ar</b>chives, as libraries from which Perl modules can be loaded.</p>
<p>It supports loading XS modules by overriding <b>DynaLoader</b> bootstrapping methods; it writes shared object file to a temporary file at the time it is needed.</p>
<p>A <i>.par</i> file is mostly a zip of the <i>blib/</i> directory after the build process of a CPAN distribution. To generate a <i>.par</i> file yourself, all you have to do is compress the modules under <i>arch/</i> and <i>lib/</i>, e.g.:</p>

<pre>    % perl Makefile.PL
    % make
    % cd blib
    % zip -r mymodule.par arch/ lib/
</pre>
<p>Afterward, you can just use <i>mymodule.par</i> anywhere in your @INC, use <b>PAR</b>, and it will Just Work. Support for generating <i>.par</i> files is going to be in the next (beyond 0.2805) release of Module::Build.</p>
<p>For convenience, you can set the &quot;PERL5OPT&quot; environment variable to &quot;-MPAR&quot; to enable &quot;PAR&quot; processing globally (the overhead is small if not used); setting it to &quot;-MPAR=/path/to/mylib.par&quot; will load a specific PAR file. Alternatively, consider using the <i>par.pl</i> utility bundled with the PAR::Packer distribution, or using the self-contained <i>parl</i> utility which is also distributed with PAR::Packer on machines without PAR.pm installed.</p>
<p>Note that self-containing scripts and executables created with <i>par.pl</i> and <i>pp</i> may also be used as <i>.par</i> archives:</p>

<pre>    % pp -o packed.exe source.pl        # generate packed.exe (see PAR::Packer)
    % perl -MPAR=packed.exe other.pl    # this also works
    % perl -MPAR -Ipacked.exe other.pl  # ditto
</pre>
<p>Please see &quot;SYNOPSIS&quot; for most typical use cases.</p> <h2>NOTES</h2>
<p>Settings in <i>META.yml</i> packed inside the PAR file may affect PAR's operation. For example, <i>pp</i> provides the &quot;-C&quot; (&quot;--clean&quot;) option to control the default behavior of temporary file creation.</p>
<p>Currently, <i>pp</i>-generated PAR files may attach four PAR-specific attributes in <i>META.yml</i>:</p>

<pre>    par:
      clean: 0          # default value of PAR_CLEAN
      signature: ''     # key ID of the SIGNATURE file
      verbatim: 0       # was packed prerequisite's PODs preserved?
      version: x.xx     # PAR.pm version that generated this PAR
</pre>
<p>User-defined environment variables, like <i>PAR_GLOBAL_CLEAN</i>, always overrides the ones set in <i>META.yml</i>. The algorithm for generating caching/temporary directory is as follows:</p>
<ul> <li>If <i>PAR_GLOBAL_TEMP</i> is specified, use it as the cache directory for extracted libraries, and do not clean it up after execution.</li> <li>If <i>PAR_GLOBAL_TEMP</i> is not set, but <i>PAR_GLOBAL_CLEAN</i> is specified, set <i>PAR_GLOBAL_TEMP</i> to &quot;<i>TEMP</i>/par-<i>USERHEX</i>/temp-<i>PID</i>/&quot;, cleaning it after execution.</li> <li>If both are not set, use &quot;<i>TEMP</i>/par-<i>USERHEX</i>/cache-<i>HASH</i>/&quot; as the <i>PAR_GLOBAL_TEMP</i>, reusing any existing files inside.</li>
</ul>
<p>Here is a description of the variables the previous paths.</p>
<ul> <li><i>TEMP</i> is a temporary directory, which can be set via $ENV{PAR_GLOBAL_TMPDIR}, $ENV{TMPDIR}, $ENV{TEMPDIR}, $ENV{TEMP} or $ENV{TMP}, in that order of priority. If none of those are set, <i>C:\TEMP</i>, <i>/tmp</i> are checked. If neither of them exists, <i>.</i> is used.</li> <li><i>USERHEX</i> is derived from the user name, or SYSTEM if none can be found. On Win32, this is $Win32::LoginName. On Unix, this is $ENV{USERNAME} or $ENV{USER}. Encode the raw bytes of the user name each as two hex digits to obtain <i>USERHEX</i>.</li> <li><i>PID</i> is the process ID. Forked children use the parent's PID.</li> <li><i>HASH</i> is a crypto-hash of the entire par file or executable, calculated at creation time. This value can be overloaded with &quot;pp&quot;'s --tempdir parameter.</li>
</ul>
<p>By default, PAR strips POD sections from bundled modules. In case that causes trouble, you can turn this off by setting the environment variable &quot;PAR_VERBATIM&quot; to 1.</p> <h3>import options</h3>
<p>When you &quot;use PAR {...}&quot; or call PAR-&gt;import({...}), the following options are available.</p>

<pre>  PAR-&gt;import({ file =&gt; 'foo.par' });
  # or
  PAR-&gt;import({ repository =&gt; 'http://foo/bar/' });
</pre>
<dl> 
<dt>file</dt> 
<dd>The par filename. <p>You must pass <i>one</i> option of either 'file' or 'repository'.</p> </dd> 
<dt>repository</dt> 
<dd>A par repository (exclusive of file)</dd> 
<dt>fallback</dt> 
<dd>Search the system @INC before the par. <p>Off by default for loading <i>.par</i> files via &quot;file =&quot; ...&gt;. On by default for PAR repositories.</p> <p>To prefer loading modules from a repository over the locally installed modules, you can load the repository as follows:</p>  <pre>  use PAR { repository =&gt; 'http://foo/bar/', fallback =&gt; 0 };
    </pre> </dd> 
<dt>run</dt> 
<dd>The name of a script to run in the par. Exits when done.</dd> 
<dt>no_shlib_unpack</dt> 
<dd>Skip unpacking bundled dynamic libraries from shlib/$archname. The client may have them installed, or you may wish to cache them yourself. In either case, they must end up in the standard install location (such as /usr/local/lib/) or in $ENV{PAR_TEMP} <i>before</i> you require the module which needs them. If they are not accessible before you require the dependent module, perl will die with a message such as &quot;cannot open shared object file...&quot;</dd>
</dl> <h2>SEE ALSO</h2>
<p>PAR::Tutorial</p>
<p>The PAR::Packer distribution which contains the packaging utilities: par.pl, parl, pp.</p>
<p>PAR::Dist for details on PAR distributions.</p>
<p>PAR::Repository::Client for details on accessing PAR repositories. PAR::Repository for details on how to set up such a repository.</p>
<p>Archive::Zip, &quot;require&quot; in perlfunc</p>
<p>ex::lib::zip, Acme::use::strict::with::pride</p>
<p>Steffen Mueller has detailed slides on using PAR for application deployment at &lt;http://steffen-mueller.net/talks/appdeployment/&gt;.</p>
<p>PAR supports the prefork module. It declares various run-time dependencies so you can use the prefork module to get streamlined processes in a forking environment.</p> <h2>ACKNOWLEDGMENTS</h2>
<p>Nicholas Clark for pointing out the mad source filter hook within the (also mad) coderef @INC hook, as well as (even madder) tricks one can play with PerlIO to avoid source filtering.</p>
<p>Ton Hospel for convincing me to ditch the &quot;Filter::Simple&quot; implementation.</p>
<p>Uri Guttman for suggesting &quot;read_file&quot; and &quot;par_handle&quot; interfaces.</p>
<p>Antti Lankila for making me implement the self-contained executable options via &quot;par.pl -O&quot;.</p>
<p>See the <i>AUTHORS</i> file in the distribution for a list of people who have sent helpful patches, ideas or comments.</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p>
<p>Steffen Mueller &lt;smueller@cpan.org&gt;</p>
<p>You can write to the mailing list at &lt;par@perl.org&gt;, or send an empty mail to &lt;par-subscribe@perl.org&gt; to participate in the discussion. Archives of the mailing list are available at &lt;https://www.mail-archive.com/par@perl.org/&gt; or &lt;https://groups.google.com/g/perl.par&gt;.</p>
<p>Please submit bug reports to &lt;https://github.com/rschupp/PAR/issues&gt;. If you need support, however, joining the &lt;par@perl.org&gt; mailing list is preferred.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2010 by Audrey Tang &lt;cpan@audreyt.org&gt;. Copyright 2005-2010 by Steffen Mueller &lt;smueller@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>LICENSE</i>.</p>
