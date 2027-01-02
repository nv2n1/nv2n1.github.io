---
title: "FindBin::libs(3)"
name: "findbin-libs"
section: "3"
letter: "f"
url: "/docs/linux/man/3-findbin-libs/"
description: "FindBin::libs – locate and a 'use lib' or export directories based on $FindBin::Bin."
---

<p>FindBin::libs – locate and a 'use lib' or export directories based on $FindBin::Bin.</p> <h2>SYNOPSIS</h2>
<pre><code>    # search up $FindBin::Bin looking for ./lib directories
    # and "use lib" them.
    use FindBin::libs;
    # same as above with explicit defaults.
    use FindBin::libs qw( base=lib use=1 noexport noprint );
    # print the lib dir's before using them.
    use FindBin::libs qw( print );
    # find and use lib "altlib" dir's
    use FindBin::libs qw( base=altlib );
    # move starting point from $FindBin::Bin to '/tmp'
    use FindBin::libs qw( Bin=/tmp base=altlib );
    # skip "use lib", export "@altlib" instead.
    use FindBin::libs qw( base=altlib export );
    # find altlib directories, use lib them and export @mylibs
    use FindBin::libs qw( base=altlib export=mylibs use );
    # "export" defaults to "nouse", these two are identical:
    use FindBin::libs qw( export nouse );
    use FindBin::libs qw( export       );
    # use and export are not exclusive:
    use FindBin::libs qw( use export            ); # do both
    use FindBin::libs qw( nouse noexport print  ); # print only
    use FindBin::libs qw( nouse noexport        ); # do nothting at all
    # print a few interesting messages about the
    # items found.
    use FindBinlibs qw( verbose );
    # turn on a breakpoint after the args are prcoessed, before
    # any search/export/use lib is handled.
    use FindBin::libs qw( debug );
    # prefix PERL5LIB with the lib's found.
    use FindBin::libs qw( perl5lib );
    # find a subdir of the lib's looked for.
    # the first example will use both ../lib and
    # ../lib/perl5; the second ../lib/perl5/frobnicate
    # (if they exist). it can also be used with export
    # and base to locate special configuration dir's.
    #
    # subonly with a base is useful for locating config
    # files. this finds any "./config/mypackage" dir's
    # without including any ./config dir's. the result
    # ends up in @config (see also "export=", above).
    use FindBin::libs qw( subdir=perl5 );
    use FindBin::libs qw( subdir=perl5/frobnicate );
    use FindBin::libs qw( base=config subdir=mypackage subonly export );
    # base and subonly are also useful if your
    # project is stored in multiple git
    # repositories.
    #
    # say you need libs under api_foo/lib from api_bar: a
    # base of the git repository directory with subdir of
    # lib and subonly will pull in those lib dirs.
    use FindBin::libs qw( base=api_foo subdir=lib subonly );
    # no harm in using this multiple times to use
    # or export multiple layers of libs.
    use FindBin::libs qw( export                                            );
    use FindBin::libs qw( export=found base=lib                             );
    use FindBin::libs qw( export=binz  base=bin            ignore=/foo,/bar );
    use FindBin::libs qw( export=junk  base=frobnicatorium                  );
    use FindBin::libs qw( export       base=foobar                          );</code></pre><h2>DESCRIPTION</h2> <h3>General Use</h3>
<p>This module will locate directories along the path to $FindBin::Bin and &quot;use lib&quot; or export an array of the directories found. The default is to locate &quot;lib&quot; directories and &quot;use lib&quot; them without printing the list.</p>
<p>Options control whether the lib's found are exported into the caller's space, exported to PERL5LIB, or printed. Exporting or setting perl5lib will turn off the default of &quot;use lib&quot; so that:</p>

<pre>    use FindBin::libs qw( export );
    use FindBin::libs qw( p5lib  );
</pre>
<p>are equivalent to</p>

<pre>    use FindBin::libs qw( export nouse );
    use FindBin::libs qw( p5lib  nouse );
</pre>
<p>Combining export with use or p5lib may be useful, p5lib and use are probably not all that useful together.</p>
<p><i>Alternate directory name: 'base'</i></p>
<p>The basename searched for can be changed via 'base=name' so that</p>

<pre>    use FindBin::libs qw( base=altlib );
</pre>
<p>will search for directories named &quot;altlib&quot; and &quot;use lib&quot; them.</p>
<p><i>Exporting a variable: &quot;export&quot;, &quot;scalar&quot;, &quot;append&quot;</i></p>
<dl> 
<dt>&quot;export&quot;</dt> 
<dd>This installs the results of locating directories into the caller's space. Without any argument, export pushes out a variable named after the located [sub]dir; an argument can be supplied to give the variable name. Without the &quot;scalar&quot; option, the exported variable will be an array in increasing order of &quot;distance&quot; (i.e., &quot;up&quot; the file tree); with the &quot;scalar&quot; option only the first (i.e., &quot;nearest&quot;) path is exported. <p>If &quot;export&quot; is given then &quot;nouse&quot; is assumed; using both leaves the variable exported and its contents handed to &quot;use lib&quot;.</p> <p>For example:</p>  <pre>    use FindBin::libs qw( export );
    </pre> <p>will find &quot;lib&quot; directories and export @lib with the list of directories found.</p>  <pre>    use FindBin::libs qw( export=mylibs );
    </pre> <p>will find &quot;lib&quot; directories and export them as &quot;@mylibs&quot; to the caller.</p> <p>If &quot;export&quot; only is given then the &quot;use&quot; option defaults to false. So:</p>  <pre>    use FindBin::libs qw( export );
    use FindBin::libs qw( export nouse );
    </pre> <p>are equivalent. This is mainly for use when looking for data directories with the &quot;base=&quot; argument.</p> <p>If base is used with export the default array name is the base directory value:</p>  <pre>    use FindBin::libs qw( export base=meta );
    </pre> <p>exports @meta while</p>  <pre>    use FindBin::libs qw( export=metadirs base=meta );
    </pre> <p>exports @metadirs as a list of paths ending in &quot;/meta&quot;.</p> <p>The use and export switches are not exclusive:</p>  <pre>    use FindBin::libs qw( use export=mylibs );
    </pre> <p>will locate &quot;lib&quot; directories, use lib them, and export @mylibs into the caller's package.</p> </dd> 
<dt>&quot;scalar&quot;</dt> 
<dd>Only searches for the first directory, which is exported (or overwritten) as a scalar rather than array. For example, if a project directory has ./bin and ./etc dir's then #! code in bin with  <pre>    use FindBin::libs qw( export scalar base=etc );
    </pre> <p>will have an $etc variable with the absolute path to ./bin/../etc. For configuration variables this is usually what you want and allows for &quot;$etc/Foo.conf&quot; rather than &quot;$etc[0]/Foo.conf&quot;.</p> </dd> 
<dt>&quot;append&quot;</dt> 
<dd>Sometimes it's simpler to accumulate multiple searches into a single array. Say for ./etc dir's in collection of standard locations. <p>In that case:</p>  <pre>    use FindBin::libs qw( export=etc base=foo subdir=etc );
    use FindBin::libs qw( export=etc base=bar subdir=etc append );
    </pre> <p>produces something like</p>  <pre>    (
        /path/to/foo/etc
        /path/to/bar/etc
    )
    </pre> <p>without append @etc will have only ./bar/etc since the array would be overwritten with each call to import.</p> </dd>
</dl>
<p><i>Subdirectories</i></p>
<p>The &quot;subdir&quot; and &quot;subonly&quot; settings will add or exclusively use subdir's. This is useful if some of your lib's are in ../lib/perl5 along with ../lib or all of the lib's are in ../lib/perl5.</p>
<p>These could be handled with:</p>

<pre>    use FindBin::libs;
    use FindBin::libs qw( subdir=perl5 subonly );
</pre>
<p>which uses the &quot;lib&quot; dir's along with any lib/perl5 dirs.</p>
<p>This can also be handy for locating subdir's used for configuring packages:</p>

<pre>    use FindBin::libs qw( export base=config subonly=mypackage );
</pre>
<p>Will leave @config containing any mypackage dir's found up the tree, nearest to closest.</p>
<p>The array format is convienent for locating configuration files shared between projects in separate, sibling directories. For example given:</p>

<pre>    ./proj/Foo/etc
    ./proj/etc
</pre>
<p>with</p>

<pre>    use FindBin::libs qw( export subdir=etc subonly )
</pre>
<p>will export @etc with qw( ../proj/Foo/etc ../proj/etc ) in lexical order by distance from the #! code. At that point</p>

<pre>    use List::Util qw( first );
    my $path = first { -e &quot;$_/Global.config&quot; } @etc;
</pre>
<p>will locate the nearest &quot;Global.confg&quot; file. Note that this is not the same as using &quot;scalar&quot; since that will export $etc with only ./Foo/etc.</p>
<p><i>Setting PERL5LIB: p5lib</i></p>
<p>For cases where the environment is more useful for setting up library paths &quot;p5lib&quot; can be used to preload this variable. This is mainly useful for automatically including directories outside of the parent tree of $FindBin::bin.</p>
<p>For example, using:</p>

<pre>    $ export PERL5LIB=&quot;/usr/local/foo:/usr/local/bar&quot;;
    $ myprog;
</pre>
<p>or simply</p>

<pre>    $ PERL5LIB=&quot;/usr/local/lib/foo:/usr/lib/bar&quot; myprog;
</pre>
<p>(depending on your shell) with #! code including:</p>

<pre>    use FindBin::libs qw( p5lib );
</pre>
<p>will not &quot;use lib&quot; any dir's found but will update PERL5LIB to something like:</p>

<pre>    /home/me/sandbox/branches/lib:/usr/local/lib/foo:/usr/lib/bar
</pre>
<p>This can make controlling the paths used simpler and avoid the use of symlinks for some testing (see examples below).</p> <h3>Skipping directories</h3>
<p>By default, lib directories under / and /usr are sliently ignored. This normally means that /lib, /usr/lib, and '/usr/local/lib' are skipped. The &quot;ignore&quot; parameter provides a comma-separated list of directories to ignore:</p>

<pre>    use FindBin::libs qw( ignore=/skip/this,/and/this/also );
</pre>
<p>will replace the standard list and thus skip &quot;/skip/this/lib&quot; and &quot;/and/this/also/lib&quot;. It will search &quot;/lib&quot; and &quot;/usr/lib&quot; since the argument ignore list replaces the original one.</p> <h3>Homegrown Library Management</h3>
<p>An all-too-common occurrence managing perly projects is being unable to install new modules becuse &quot;it might break things&quot;, and being unable to test them because you can't install them. The usual outcome of this is a collection of hard-coded</p>

<pre>    use lib qw( /usr/local/projectX ... )
</pre>
<p>code at the top of each #! file that has to be updated by hand for each new project.</p>
<p>To get away from this you'll often see relative paths for the lib's, which require running the code from one specific place. All this does is push the hard-coding into cron, shell wrappers, and begin blocks.</p>
<p>With FindBin::libs you need suffer no more.</p>
<p>Automatically finding libraries in and above the executable means you can put your modules into cvs/svn and check them out with the project, have multiple copies shared by developers, or easily move a module up the directory tree in a testbed to regression test the module with existing code. All without having to modify a single line of code.</p>
<dl> 
<dt>Code-speicfic modules.</dt> 
<dd>Say your sandbox is in ./sandbox and you are currently working in ./sandbox/projects/package/bin on a perl executable. You may have some number of modules that are specific -- or customized -- for this package, share some modules within the project, and may want to use company-wide modules that are managed out of ./sandbox in development. All of this lives under a ./qc tree on the test boxes and under ./production on production servers. <p>For simplicity, say that your sandbox lives in your home directory, /home/jowbloe, as a directory or a symlink.</p> <p>If your #! uses FindBin::libs in it then it will effectively</p>  <pre>    use lib
    qw(
        /home/jowbloe/sandbox/lib
        /home/jowbloe/sandbox/project/lib
        /home/jowbloe/sandbox/project/package/lib
    );
    </pre> <p>if you run /home/jowbloe/sandbox/project/package/bin/foobar. This will happen the same way if you use a relative or absolute path, perl -d the thing, or if any of the lib directories are symlinks outside of your sandbox.</p> <p>This means that the most specific module directories (&quot;closest&quot; to your executable) will be picked up first.</p> <p>If you have a version of Frobnicate.pm in your ./package/lib for modifications fine: you'll use it before the one in ./project or ./sandbox.</p> <p>Using the &quot;p5lib&quot; argument can help in case where some of the code lives outside of the sandbox. To test a sandbox version of some other module:</p>  <pre>    use FindBin::libs qw( p5lib );
    </pre> <p>and</p>  <pre>    $ PERL5LIB=/other/sandbox/module foobar;
    </pre> </dd> 
<dt>Regression Testing</dt> 
<dd>Everntually, however, you'll need to regression test Frobnicate.pm with other modules. <p>Fine: move, copy, or symlink it into ./project/lib and you can merrily run ./project/*/bin/* with it and see if there are any problems. In fact, so can the nice folks in QC.</p> <p>If you want to install and test a new module just prefix it into, say, ./sandbox/lib and all the code that has FindBin::libs will simply use it first.</p> </dd> 
<dt>Testing with Symlinks</dt> 
<dd>$FindBin::Bin is relative to where an executable is started from. This allows a symlink to change the location of directories used by FindBin::libs. Full regression testing of an executable can be accomplished with a symlink:  <pre>    ./sandbox
        ./lib -&gt; /homegrown/dir/lib
        ./lib/What/Ever.pm
        ./pre-change
            ./bin/foobar
        ./post-change
            ./lib/What/Ever.pm
            ./bin/foobar -&gt; ../../pre-last-change/bin/foobar
    </pre> <p>Running foobar symlinked into the post-change directory will test it with whatever collection of modules is in the post-change directory. A large regression test on some collection of changed modules can be performed with a few symlinks into a sandbox area.</p> </dd> 
<dt>Managing Configuration and Meta-data Files</dt> 
<dd>The &quot;base&quot; option alters FindBin::libs standard base directory. This allows for a hierarchical set of metadata directories:  <pre>    ./sandbox
        ./meta
        ./project/
            ./meta
        ./project/package
            ./bin
            ./meta
    </pre> <p>with</p>  <pre>    use FindBin::libs qw( base=meta export );
    sub read_meta
    {
        my $base = shift;
        for my $dir ( @meta )
        {
            # open the first one and return
            ...
        }
        # caller gets back empty list if nothing was read.
        ()
    }
    </pre> </dd> 
<dt>using &quot;prove&quot; with local modules.</dt> 
<dd>Modules that are not intended for CPAN will not usually have a Makefile.PL or Build setup. This makes it harder to check the code via &quot;make test&quot;. Instead of hacking a one-time Makefile, FindBin::libs can be used to locate modules in a &quot;lib&quot; directory adjacent to the &quot;t: directory. The setup for this module would look like:  <pre>    ./t/01.t
    ./t/02.t
    ...
    ./lib/FindBin/libs.pm
    </pre> <p>since the *.t files use FindBin::libs they can locate the most recent version of code without it having to be copied into a ./blib directory (usually via make) before being processed. If the module did not have a Makefile this would allow:</p>  <pre>    prove t/*.t;
    </pre> <p>to check the code.</p> </dd>
</dl> <h2>Notes</h2> <h3>Alternatives</h3>
<p>FindBin::libs was developed to avoid pitfalls with the items listed below. As of FindBin::libs-1.20, this is also mutli-platform, where other techniques may be limited to *NIX or at least less portable.</p>
<dl> 
<dt>PERL5LIBS</dt> 
<dd>PERL5LIB can be used to accomplish the same directory lookups as FindBin::libs. The problem is PERL5LIB often contains absolute paths and does not automatically change depending on where tests are run. This can leave you modifying a file, changing directory to see if it works with some other code and testing an unmodified version of the code via PERL5LIB. FindBin::libs avoids this by using $FindBin::bin to reference where the code is running from. <p>The same is true of trying to use almost any environmental solution, with Perl's built in mechanism or one based on $ENV{ PWD } or qx( pwd ).</p> <p>Aside: Combining an existing PERL5LIB for out-of-tree lookups with the &quot;p5lib&quot; option works well for most development situations.</p> </dd> 
<dt>use lib qw( ../../../../Lib );</dt> 
<dd>This works, but how many dots do you need to get all the working lib's into a module or #! code? Class distributed among several levels subdirectories may have qw( ../../../lib ) vs. qw( ../../../../lib ) or various combinations of them. Validating these by hand (let alone correcting them) leaves me crosseyed after only a short session.</dd> 
<dt>Anchor on a fixed lib directory.</dt> 
<dd>Given a standard directory, it is possible to use something like:  <pre>    BEGIN
    {
        my ( $libdir ) = $0 =~ m{ ^( .+? )/SOMEDIR/ }x;
        eval &quot;use lib qw( $libdir )&quot;;
    }
    </pre> <p>This looks for a standard location (e.g., /path/to/Mylib) in the executable path (or cwd) and uses that.</p> <p>The main problem here is that if the anchor ever changes (e.g., when moving code between projects or relocating directories now that SVN supports it) the path often has to change in multiple files. The regex also may have to support multiple platforms, or be broken into more complicated File::Spec code that probably looks pretty much like what</p>  <pre>    use FindBin::libs qw( base=Mylib )
    </pre> <p>does anyway.</p> </dd>
</dl> <h3>FindBin::libs-1.2+ uses File::Spec</h3>
<p>In order to accmodate a wider range of filesystems, the code has been re-written to use File::Spec for all directory and volume manglement.</p> <h2>See Also</h2>
<dl> 
<dt>File::Spec</dt> 
<dd>This is used for portability in dis- and re-assembling directory paths based on $FindBin::Bin.</dd> 
<dt>Older code.</dt> 
<dd>FindBin::libs_5_8.pm is installed if $^V indicates that the running perl is prior to v5.10. See the ./versions dir in the distro for list of Perl version increments.</dd>
</dl> <h2>BUGS</h2>
<ul> <li>In order to avoid including junk, FindBin::libs uses '-d' to test the items before including them on the library list. <p>abs_path causes too many issues where symlinks are useful, at this point I've given up trying to make it work. This may leave multiple paths to the same location in multiple points of the directory stack. So be it.</p> <p>This also means I've had to replace FindBin as the source of the execution directory. I've used a mirror of the Raku code for FindBin and FindBin::Parent here as seprate modules. These depend only on File::Spec and do not use abs_path.</p> </li> <li>File::Spec 3.16 and prior have a bug in VMS of not returning an absolute paths in splitdir for dir's without a leading '.'. Fix for this is to unshift '', @dirpath if $dirpath[0]. While not a bug, this is obviously a somewhat kludgy workaround and should be removed (with an added test for a working version) once the File::Spec is fixed.</li> <li>The hack for prior-to-5.12 versions of perl is messy, but is the only I've found that works for the moment on *NIX, VMS, and MSW. I am not sure whether any of these systems are normally configured to share perl modules between versions. If the moduels are not shared on multiple platforms then I can make this work by managing the installation rather than checking this every time at startup. <p>For the moment, at least, this seems to work.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Steven Lembark, Workhorse Computing &lt;lembark@wrkhors.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2024, Steven Lembark, Workhorse Computing.</p> <h2>LICENSE</h2>
<p>This code is released under the same terms as Perl-5.40 or any later version of Perl.</p>
