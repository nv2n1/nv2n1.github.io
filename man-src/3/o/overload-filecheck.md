---
title: "Overload::FileCheck(3)"
name: "overload-filecheck"
section: "3"
letter: "o"
url: "/docs/linux/man/3-overload-filecheck/"
description: "Overload::FileCheck – override/mock perl file check -X: -e, -f, -d, ..."
---

<p>Overload::FileCheck – override/mock perl file check -X: -e, -f, -d, ...</p> <h2>VERSION</h2>
<p>version 0.015</p> <h2>SYNOPSIS</h2>
<p>Overload::FileCheck provides a way to mock one or more file checks. It is also possible to mock stat/lstat functions using "mock_all_from_stat" and let Overload::FileCheck mock for you for any other -X checks.</p><p>By using mock_all_file_checks you can set a hook function to reply any -X check.</p><pre><code> #!perl
 
 use strict;
 use warnings;
 
 use Test::More;
 use Overload::FileCheck q{:all};
 
 my @exist     = qw{cherry banana apple};
 my @not_there = qw{not-there missing-file};
 
 mock_all_file_checks( \&amp;my_custom_check );
 
 sub my_custom_check {
     my ( $check, $f ) = @_;
 
     if ( $check eq 'e' || $check eq 'f' ) {
         return CHECK_IS_TRUE  if grep { $_ eq $f } @exist;
         return CHECK_IS_FALSE if grep { $_ eq $f } @not_there;
     }
 
     return CHECK_IS_FALSE if $check eq 'd' &amp;&amp; grep { $_ eq $f } @exist;
 
     # fallback to the original Perl OP
     return FALLBACK_TO_REAL_OP;
 }
 
 foreach my $f (@exist) {
     ok( -e $f,  "-e $f is true" );
     ok( -f $f,  "-f $f is true" );
     ok( !-d $f, "-d $f is false" );
 }
 
 foreach my $f (@not_there) {
     ok( !-e $f, "-e $f is false" );
     ok( !-f $f, "-f $f is false" );
 }
 
 unmock_all_file_checks();
 
 done_testing;</code></pre><h2>DESCRIPTION</h2>
<p>Overload::FileCheck provides a hook system to mock Perl filechecks OPs</p>
<p>With this module you can provide your own pure perl code when performing file checks using one of the -X ops: -e, -f, -z, ...</p>
<p>&lt;https://perldoc.perl.org/functions/-X.html&gt;</p>

<pre>    -r  File is readable by effective uid/gid.
    -w  File is writable by effective uid/gid.
    -x  File is executable by effective uid/gid.
    -o  File is owned by effective uid.
    -R  File is readable by real uid/gid.
    -W  File is writable by real uid/gid.
    -X  File is executable by real uid/gid.
    -O  File is owned by real uid.
    -e  File exists.
    -z  File has zero size (is empty).
    -s  File has nonzero size (returns size in bytes).
    -f  File is a plain file.
    -d  File is a directory.
    -l  File is a symbolic link (false if symlinks aren't
        supported by the file system).
    -p  File is a named pipe (FIFO), or Filehandle is a pipe.
    -S  File is a socket.
    -b  File is a block special file.
    -c  File is a character special file.
    -t  Filehandle is opened to a tty.
    -u  File has setuid bit set.
    -g  File has setgid bit set.
    -k  File has sticky bit set.
    -T  File is an ASCII or UTF-8 text file (heuristic guess).
    -B  File is a &quot;binary&quot; file (opposite of -T).
    -M  Script start time minus file modification time, in days.
    -A  Same for access time.
    -C  Same for inode change time (Unix, may differ for other
  platforms)
</pre>
<p>Also view pp_sys.c from the Perl source code, where are defined the original OPs.</p>
<p>In addition it's also possible to mock the Perl OP &quot;stat&quot; and &quot;lstat&quot;, read &quot;Mocking stat and lstat&quot; section for more details.</p> <h2>Usage and Examples</h2>
<p>When using this module, you can decide to mock filecheck OPs on import or later at run time.</p> <h3>Mocking filecheck at import time</h3>
<p>You can mock multiple filecheck at import time. Note that the ':check' will import constants like: CHECK_IS_TRUE, CHECK_IS_FALSE, FALLBACK_TO_REAL_OP which are recommended return values to use in your hook functions.</p>

<pre> #!perl
 
 use strict;
 use warnings;
 
 use Overload::FileCheck '-e' =&gt; \&amp;my_dash_e, -f =&gt; sub { 1 }, ':check';
 
 # example of your own callback function to mock -e
 # when returning
 #  0: the test is false
 #  1: the test is true
 # -1: you want to use the answer from Perl itself :-)
 
 sub dash_e {
     my ($file_or_handle) = @_;
 
     # return true on -e for this specific file
     return CHECK_IS_TRUE if $file_or_handle eq '/this/file/is/not/there/but/act/like/if/it/was';
 
     # claim that /tmp is not available even if it exists
     return CHECK_IS_FALSE if $file_or_handle eq '/tmp';
 
     # delegate the answer to the Perl CORE -e OP
     #   as we do not want to control these files
     return FALLBACK_TO_REAL_OP;
 }
</pre> <h3>Mocking filecheck at run time</h3>
<p>You can also get a similar behavior by declaring the overload later at run time.</p>

<pre> #!perl
 
 use strict;
 use warnings;
 
 use Overload::FileCheck q(:all);
 
 mock_file_check( '-e' =&gt; \&amp;my_dash_e );
 mock_file_check( '-f' =&gt; sub { CHECK_IS_TRUE } );
 
 sub dash_e {
     my ($file_or_fh) = @_;
 
     # return true on -e for this specific file
     return CHECK_IS_TRUE if $file_or_fh eq '/this/file/is/not/there/but/act/like/if/it/was';
 
     # claim that /tmp is not available even if it exists
     return CHECK_IS_FALSE if $file_or_fh eq '/tmp';
 
     # delegate the answer to the Perl CORE -e OP
     #   as we do not want to control these files
     return FALLBACK_TO_REAL_OP;
 }
</pre> <h3>Check helpers to use in your callback function</h3>
<p>In your callback function you should use the following helpers to return.</p>
<dl> 
<dt><b>CHECK_IS_FALSE</b>: use this constant when the test is false</dt> 
 
<dt><b>CHECK_IS_TRUE</b>: use this when you the test is true</dt> 
 
<dt><b>FALLBACK_TO_REAL_OP</b>: you want to delegate the answer to Perl itself :-)</dt> 

</dl>
<p>It's also possible to return one integer. Checks like &quot;-s&quot;, &quot;-M&quot;, &quot;-C&quot;, &quot;-A&quot; can return any integers.</p>
<p>Example:</p>

<pre>    use Overload::FileCheck q(:all);
    mock_file_check( '-s' =&gt; \&amp;my_dash_s );
    sub my_dash_s {
        my ( $file_or_handle ) = @_;
        if ( $file_or_handle eq '/a/b/c' ) {
            return 42;
        }
        return FALLBACK_TO_REAL_OP;
    }
</pre> <h3>Tracing all file checks usage</h3>
<p>You can trace all file checks in your codebase without altering it.</p>

<pre> #!perl
 
 use strict;
 use warnings;
 
 use Carp;
 use Overload::FileCheck q{:all};
 
 mock_all_file_checks( \&amp;my_custom_check );
 
 sub my_custom_check {
     my ( $check, $f ) = @_;
 
     local $Carp::CarpLevel = 2;    # do not display Overload::FileCheck stack
     printf( &quot;# %-10s called from %s&quot;, &quot;-$check '$f'&quot;, Carp::longmess() );
 
     # fallback to the original Perl OP
     return FALLBACK_TO_REAL_OP;
 }
 
 -d '/root';
 -l '/root';
 -e '/';
 -d '/';
 
 unmock_all_file_checks();
 
 __END__
 
 # The output looks similar to
 
 -d '/root' called from  at t/perldoc_mock-all-file-check-trace.t line 26.
 -l '/root' called from  at t/perldoc_mock-all-file-check-trace.t line 27.
 -e '/'     called from  at t/perldoc_mock-all-file-check-trace.t line 28.
 -d '/'     called from  at t/perldoc_mock-all-file-check-trace.t line 29.
</pre> <h3>Mock one or more file checks: -e, -f</h3>
<p>You can mock a single file check type like '-e', '-f', ...</p>

<pre> #!perl
 
 use strict;
 use warnings;
 
 use Overload::FileCheck qw{mock_file_check unmock_file_check unmock_all_file_checks :check};
 use Errno ();
 
 # all -f checks will be true from now
 mock_file_check( '-f' =&gt; sub { 1 } );
 
 # mock all calls to -e and delegate to the function dash_e
 mock_file_check( '-e' =&gt; \&amp;dash_e );
 
 # example of your own callback function to mock -e
 # when returning
 #  0: the test is false
 #  1: the test is true
 # -1: you want to use the answer from Perl itself :-)
 
 sub dash_e {
     my ($file_or_fh) = @_;
 
     # return true on -e for this specific file
     return CHECK_IS_TRUE
       if $file_or_fh eq '/this/file/is/not/there/but/act/like/if/it/was';
 
     # claim that /tmp is not available even if it exists
     if ( $file_or_fh eq '/tmp' ) {
 
         # you can set Errno to any custom value
         #   or it would be set to Errno::ENOENT() by default
         $! = Errno::ENOENT();    # set errno to &quot;No such file or directory&quot;
         return CHECK_IS_FALSE;
     }
 
     # delegate the answer to the Perl CORE -e OP
     #   as we do not want to control these files
     return FALLBACK_TO_REAL_OP;
 }
 
 # unmock -e and -f
 unmock_file_check('-e');
 unmock_file_check('-f');
 unmock_file_check(qw{-e -f});
 
 # or unmock all existing filecheck
 unmock_all_file_checks();
</pre> <h3>Mock check calls at import time</h3>
<p>You can also mock the check functions at import time by providing a check test and a custom function</p>

<pre> #!perl
 
 use strict;
 use warnings;
 
 use Test::More;
 use Overload::FileCheck '-e' =&gt; \&amp;my_dash_e, q{:check};
 
 # Mock one or more check
 #use Overload::FileCheck '-e' =&gt; \&amp;my_dash_e, '-f' =&gt; sub { 1 }, 'x' =&gt; sub { 0 }, ':check';
 
 my @exist     = qw{cherry banana apple};
 my @not_there = qw{chocolate and peanuts};
 
 sub my_dash_e {
     my $f = shift;
 
     note &quot;mocked -e called for&quot;, $f;
 
     return CHECK_IS_TRUE  if grep { $_ eq $f } @exist;
     return CHECK_IS_FALSE if grep { $_ eq $f } @not_there;
 
     # we have no idea about these files
     return FALLBACK_TO_REAL_OP;
 }
 
 foreach my $f (@exist) {
     ok( -e $f, &quot;file '$f' exists&quot; );
 }
 
 foreach my $f (@not_there) {
     ok( !-e $f, &quot;file '$f' exists&quot; );
 }
 
 # this is using the fallback logic '-1'
 ok -e $0,  q[$0 is there];
 ok -e $^X, q[$^X is there];
 
 done_testing;
</pre> <h2>Mocking stat and lstat</h2> <h3>How to mock stat?</h3>
<p>Here is a short sample how you can mock stat and lstat. This is an extract from the testsuite, Test2::* modules are just there to illustrate the behavior. You should not necessary use them in your code.</p>
<p>For more advanced samples, browse to the source code and check the test files in t or examples directories.</p>

<pre> #!perl
 
 use strict;
 use warnings;
 
 use Test2::Bundle::Extended;
 use Test2::Tools::Explain;
 use Test2::Plugin::NoWarnings;
 
 use Overload::FileCheck q(:all);
 
 # our helper would be called for every stat &amp; lstat calls
 mock_stat( \&amp;my_stat );
 
 sub my_stat {
     my ( $opname, $file_or_handle ) = @_;
 
     # $opname can be 'stat' or 'lstat'
     # in this sample only mock stat, leave lstat alone
     return FALLBACK_TO_REAL_OP() if $opname eq 'lstat';
 
     my $f = $file_or_handle;    # alias for readability
 
     # return an array ref with 13 elements containing the stat output
     return [ 1 .. 13 ] if $f eq $0;
 
     my $fake_stat = [ (0) x 13 ];
 
     # you also have access to some constants
     # to set the stat values in the correct slot
     # this is using some fake values, without any specific meaning...
     $fake_stat-&gt;[ST_DEV]     = 1;
     $fake_stat-&gt;[ST_INO]     = 2;
     $fake_stat-&gt;[ST_MODE]    = 4;
     $fake_stat-&gt;[ST_NLINK]   = 8;
     $fake_stat-&gt;[ST_UID]     = 16;
     $fake_stat-&gt;[ST_GID]     = 32;
     $fake_stat-&gt;[ST_RDEV]    = 64;
     $fake_stat-&gt;[ST_SIZE]    = 128;
     $fake_stat-&gt;[ST_ATIME]   = 256;
     $fake_stat-&gt;[ST_MTIME]   = 512;
     $fake_stat-&gt;[ST_CTIME]   = 1024;
     $fake_stat-&gt;[ST_BLKSIZE] = 2048;
     $fake_stat-&gt;[ST_BLOCKS]  = 4096;
 
     return $fake_stat if $f eq 'fake.stat';
 
     # can also return stats as a hash ref
     return { st_dev =&gt; 1, st_atime =&gt; 987654321 } if $f eq 'hash.stat';
 
     return {
         st_dev     =&gt; 1,
         st_ino     =&gt; 2,
         st_mode    =&gt; 3,
         st_nlink   =&gt; 4,
         st_uid     =&gt; 5,
         st_gid     =&gt; 6,
         st_rdev    =&gt; 7,
         st_size    =&gt; 8,
         st_atime   =&gt; 9,
         st_mtime   =&gt; 10,
         st_ctime   =&gt; 11,
         st_blksize =&gt; 12,
         st_blocks  =&gt; 13,
     } if $f eq 'hash.stat.full';
 
     # return an empty array if you want to mark the file as not available
     return [] if $f eq 'file.is.not.there';
 
     # fallback to the regular OP
     return FALLBACK_TO_REAL_OP();
 }
 
 is [ stat($0) ], [ 1 .. 13 ], 'stat is mocked for $0';
 is [ stat(_) ], [ 1 .. 13 ],
   '_ also works: your mocked function is not called';
 
 is [ stat('fake.stat') ],
   [ 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096 ], 'fake.stat';
 
 is [ stat('hash.stat.full') ], [ 1 .. 13 ], 'hash.stat.full';
 
 unmock_stat();
 
 done_testing;
</pre> <h3>Convenient constants available when mocking stat</h3>
<p>When mocking stat or lstat function your callback function should return one of the following</p>
<dl> 
<dt>either one ARRAY Ref containing 13 entries as described by the stat function (in the same order)</dt> 
 
<dt>or an empty ARRAY Ref, if the file does not exist</dt> 
 
<dt>or one HASH ref using one or more of the following keys: st_dev, st_ino, st_mode, st_nlink, st_uid, st_gid, st_rdev, st_size, st_atime, st_mtime, st_ctime, st_blksize, st_blocks</dt> 
 
<dt>or return FALLBACK_TO_REAL_OP when you want to let Perl take back the control for that file</dt> 

</dl>
<p>In order to manipulate the ARRAY ref and insert/update one specific entry, some constant are available to access to the correct index via a 'name':</p>
<dl> 
<dt>ST_DEV</dt> 
 
<dt>ST_INO</dt> 
 
<dt>ST_MODE</dt> 
 
<dt>ST_NLINK</dt> 
 
<dt>ST_UID</dt> 
 
<dt>ST_GID</dt> 
 
<dt>ST_RDEV</dt> 
 
<dt>ST_SIZE</dt> 
 
<dt>ST_ATIME</dt> 
 
<dt>ST_MTIME</dt> 
 
<dt>ST_CTIME</dt> 
 
<dt>ST_BLKSIZE</dt> 
 
<dt>ST_BLOCKS</dt> 

</dl> <h3>Mocking all file checks from a single 'stat' function</h3>
<p>A recommended option is to only mock the 'stat' and 'lstat' function and let Overload::FileCheck mock for you all file checks: -e, -f, -s, -z, ...</p>
<p>By doing so, using '_' or '*_' (a.k.a. PL_defgv) in your filecheck would work without any extra effort.</p>

<pre>    -d &quot;/my/file&quot; &amp;&amp; -s _
</pre>
<p>Netherway some limitations exist. Indeed the checks '-B' and '-T' are using some heuristics to determine if the file is a binary or a text. This would require more than just a simple stat output. In these cases you can mock the -B and -T to your own functions.</p>

<pre>    mock_file_check( '-B' =&gt; sub { ... } );
    mock_file_check( '-T' =&gt; sub { ... } );
</pre>
<p><i>mock_all_from_stat</i></p>
<p>By using 'mock_all_from_stat' function, you will only provide a 'fake' stat / lstat function and let Overload::FileCheck provide the hooks for all common checks</p>

<pre> #!perl
 
 use strict;
 use warnings;
 
 # setup at import time
 use Overload::FileCheck '-from-stat' =&gt; \&amp;mock_stat_from_sys, qw{:check :stat};
 
 # or set it later at run time
 # mock_all_from_stat( \&amp;my_stat );
 
 sub mock_stat_from_sys {
 
     my ( $stat_or_lstat, $f ) = @_;
 
     # $stat_or_lstat would be set to 'stat' or 'lstat' depending
     #   if it's a 'stat' or 'lstat' call
 
     if ( defined $f &amp;&amp; $f eq 'mocked.file' ) {    # &quot;&lt;&lt;$f is mocked&gt;&gt;&quot;
         return [                                  # return a fake stat output (regular file)
             64769,      69887159,   33188, 1, 0, 0, 0, 13,
             1539928982, 1539716940, 1539716940,
             4096,       8
         ];
 
         return stat_as_file();
 
         return [];                                # if the file is missing
     }
 
     # let Perl answer the stat question for us
     return FALLBACK_TO_REAL_OP;
 }
 
 # ...
 
 # later in your code
 if ( -e 'mocked.file' &amp;&amp; -f _ &amp;&amp; !-d _ ) {
     print &quot;# This file looks real...\n&quot;;
 }
 
 # ...
 
 # you can unmock the OPs at anytime
 Overload::FileCheck::unmock_all_file_checks();
</pre> <h3>Using stat_as_* helpers</h3>
<p>When mocking the stat functions you might consider using one of the 'stat_as_*' helper. Available functions are:</p>
<dl> 
<dt>stat_as_directory</dt> 
 
<dt>stat_as_file</dt> 
 
<dt>stat_as_symlink</dt> 
 
<dt>stat_as_socket</dt> 
 
<dt>stat_as_chr</dt> 
 
<dt>stat_as_block</dt> 
 
<dt>stat_as_fifo</dt> 

</dl>
<p>All of these functions take some optional arguments to set: uid, gid, perms, dev, ino, nlink, rdev, size, atime, mtime, ctime, blksize, blocks. Example:</p>

<pre>    use Overload::FileCheck -from-stat =&gt; \&amp;my_stat, q{:check};
    sub my_stat {
        my ( $stat_or_lstat, $f_or_fh ) = @_;
        return stat_as_file() if $f_or_fh eq 'fake.file';
        return stat_as_directory( uid =&gt; 0, gid =&gt; 'root' ) if $f_or_fh eq 'fake.dir';
        return stat_as_file( mtime =&gt; time() ) if $f_or_fh eq 'touch.file';
        return stat_as_file( perms =&gt; 0755 ) if $f_or_fh eq 'touch.file.0755';
        return FALLBACK_TO_REAL_OP;
    }
</pre> <h2>Available functions</h2> <h3>mock_file_check( $check, CODE )</h3>
<p>mock_file_check function is used to mock one of the filecheck op.</p>
<p>The first argument is one of the file check: '-f', '-e', ... where the dash is optional. It also accepts 'e', 'f', ...</p>
<p>When trying to mock a filecheck already mocked, the function will die with an error like</p>

<pre>  -f is already mocked by Overload::FileCheck
</pre>
<p>This would guarantee that you are not mocking multiple times the same filecheck in your codebase.</p>
<p>Otherwise returns 1 on success.</p>

<pre>  # this is probably a very bad idea to do this in your codebase
  # but can be useful for some testing
  # in that sample all '-e' checks will always return true...
  mock_file_check( '-e' =&gt; sub { 1 } )
</pre> <h3>mock_file_check_guard( $check, CODE )</h3>
<p>Like &quot;mock_file_check&quot;, but returns a guard object instead of 1. When the guard goes out of scope (or is otherwise destroyed), the mock is automatically removed via &quot;unmock_file_check&quot;. This improves test isolation by guaranteeing cleanup even if the test dies.</p>

<pre>  {
      my $guard = mock_file_check_guard( '-e' =&gt; sub { CHECK_IS_TRUE } );
      ok( -e &quot;/fake/file&quot;, &quot;mocked&quot; );
  }
  # -e is automatically unmocked here
</pre>
<p>Call &quot;$guard-&gt;cancel&quot; to prevent the automatic unmock.</p> <h3>unmock_file_check( $check, [@extra_checks] )</h3>
<p>Disable the effect of one or more specific mock. The argument to unmock_file_check can be a list or a single scalar value. The leading dash is optional.</p>

<pre>  unmock_file_check( '-e' );
  unmock_file_check( 'e' );            # also work without the dash
  unmock_file_check( qw{-e -f -z} );
  unmock_file_check( qw{e f} );        # also work without the dashes
</pre> <h3><b>unmock_all_file_checks()</b></h3>
<p>By a simple call to unmock_all_file_checks, you would disable the effect of overriding the filecheck OPs. (not that the XS code is still plugged in, but fallback as soon as possible to the original OP)</p> <h3>mock_stat( CODE )</h3>
<p>mock_stat provides one interface to setup a hook for all &quot;stat&quot; and &quot;lstat&quot; calls. It's slighly different than the other mock functions. As the first argument passed to the hook function would be a string 'stat' or 'lstat'.</p>
<p>You can get a more advanced hook sample from &quot;Mocking stat&quot;.</p>

<pre>    use Overload::FileCheck q(:all);
    # our helper would be called for every stat &amp; lstat calls
    mock_stat( \&amp;my_stat );
    sub my_stat {
        my ( $opname, $file_or_handle ) = @_;
        ...
        return FALLBACK_TO_REAL_OP;
    }
</pre> <h3><b>unmock_stat()</b></h3>
<p>By calling unmock_stat, you would disable any previous hook set using mock_stat</p> <h3>mock_all_from_stat( CODE )</h3>
<p>By providing a single hook for 'stat' and 'lstat' you let OverLoad::FileCheck take care of mocking all other -X checks.</p>
<p>read &quot; Mocking all file checks from a single 'stat' function&quot; for sample usage.</p> <h3>stat_as_directory( %OPTS )</h3>
<p>Create a stat array ref for a directory. %OPTS is optional and can set one or more using arguments among: uid, gid, perms, dev, ino, nlink, rdev, size, atime, mtime, ctime, blksize, blocks. read the section &quot;Using stat_as_* helpers&quot; for some sample usages.</p> <h3>stat_as_file( %OPTS )</h3>
<p>Create a stat array ref for a regular file view stat_as_directory and &quot;Using stat_as_* helpers&quot; for some sample usages</p> <h3>stat_as_symlink( %OPTS )</h3>
<p>Create a stat array ref for a symlink view stat_as_directory and &quot;Using stat_as_* helpers&quot; for some sample usages</p> <h3>stat_as_socket( %OPTS )</h3>
<p>Create a stat array ref for a socket view stat_as_directory and &quot;Using stat_as_* helpers&quot; for some sample usages</p> <h3>stat_as_chr( %OPTS )</h3>
<p>Create a stat array ref for an empty character device view stat_as_directory and &quot;Using stat_as_* helpers&quot; for some sample usages</p> <h3>stat_as_block( %OPTS )</h3>
<p>Create a stat array ref for an empty block device view stat_as_directory and &quot;Using stat_as_* helpers&quot; for some sample usages</p> <h3>stat_as_fifo( %OPTS )</h3>
<p>Create a stat array ref for a named pipe (FIFO) view stat_as_directory and &quot;Using stat_as_* helpers&quot; for some sample usages</p> <h2>Notice</h2>
<p>This is a very early development stage and some behavior might change before the release of a more stable build.</p> <h2>Known Limitations</h2> <h3>This is design for Unit Test purpose</h3>
<p>This code was mainly designed to be used during unit tests. It's far from being optimized at this time.</p> <h3>Mock as soon as possible</h3>
<p>Code loaded/interpreted before mocking a file check, would not take benefit of Overload::FileCheck. You probably want to load and call the mock function of Overload::FileCheck as early as possible.</p> <h3>-B and -T are using heuristics</h3>
<p>File check operators like -B and -T are using heuristics to guess if the file content is binary or text. By using mock_all_from_stat or ('-from-stat' at import time), we cannot provide an accurate -B or -T checks. You would need to provide a custom hooks for them</p> <h2>LICENSE</h2>
<p>This software is copyright (c) 2018 by cPanel, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p> <h2>AUTHOR</h2>
<p>Nicolas R &lt;atoomic@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by cPanel, L.L.C.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
