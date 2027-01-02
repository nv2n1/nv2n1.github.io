---
title: "Config::Model::Tester(3)"
name: "config-model-tester"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-tester/"
description: "Config::Model::Tester – Test framework for Config::Model"
---

<p>Config::Model::Tester – Test framework for Config::Model</p> <h2>VERSION</h2>
<p>version 4.010</p> <h2>SYNOPSIS</h2>
<p>In your test file (typically "t/model_test.t"):</p><pre><code> use warnings;
 use strict;
 use Config::Model::Tester ;
 use ExtUtils::testlib;
 run_tests() ;</code></pre><p>Run tests with:</p><pre><code> perl t/model_test.t [ --log ] [--error] [--trace] [ subtest [ test_case ] ]</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a way to test configuration models with tests files. This class was designed to tests several models and run several tests cases per model.</p>
<p>A specific layout for test files must be followed.</p> <h3>Sub test specification</h3>
<p>Each subtest is defined in a file like:</p>

<pre> t/model_tests.d/&lt;app-name&gt;-test-conf.pl
</pre>
<p>This file specifies that &quot;app-name&quot; (which is defined in &quot;lib/Config/Model/*.d&quot; directory) is used for the test cases defined in the &quot;*-test-conf.pl&quot; file. The model to test is inferred from the application name to test.</p>
<p>This file contains a list of test case (explained below) and expects a set of files used as test data. The layout of these test data files is explained in next section.</p> <h3>Simple test file layout</h3>
<p>Each test case is represented by a configuration file (not a directory) in the &quot;*-examples&quot; directory. This configuration file is used by the model to test and is copied as &quot;$confdir/$conf_file_name&quot; using the test data structure explained below.</p>
<p>In the example below, we have 1 app model to test: &quot;lcdproc&quot; and 2 tests cases. The app name matches the file specified in &quot;lib/Config/Model/*.d&quot; directory. In this case, the app name matches &quot;lib/Config/Model/system.d/lcdproc&quot;</p>

<pre> t
 |-- model_test.t
 \-- model_tests.d           # do not change directory name
     |-- lcdproc-test-conf.pl   # subtest specification for lcdproc app
     \-- lcdproc-examples
         |-- t0              # test case t0
         \-- LCDD-0.5.5      # test case for older LCDproc
</pre>
<p>Subtest specification is written in &quot;lcdproc-test-conf.pl&quot; file (i.e. this module looks for files named like &quot;&lt;app-name&gt;-test-conf.pl&gt;&quot;).</p>
<p>Subtests data is provided in files in directory &quot;lcdproc-examples&quot; ( i.e. this modules looks for test data in directory &quot;&lt;model-name&gt;-examples&gt;&quot;. &quot;lcdproc-test-conf.pl&quot; contains instructions so that each file is used as a &quot;/etc/LCDd.conf&quot; file during each test case.</p>
<p>&quot;lcdproc-test-conf.pl&quot; can contain specifications for more test cases. Each test case requires a new file in &quot;lcdproc-examples&quot; directory.</p>
<p>See &quot;Examples&quot; for a link to the actual LCDproc model tests</p> <h3>Test file layout for multi-file configuration</h3>
<p>When a configuration is spread over several files, each test case is provided in a sub-directory. This sub-directory is copied in &quot;conf_dir&quot; (a test parameter as explained below)</p>
<p>In the example below, the test specification is written in &quot;dpkg-test-conf.pl&quot;. Dpkg layout requires several files per test case. &quot;dpkg-test-conf.pl&quot; contains instructions so that each directory under &quot;dpkg-examples&quot; is used.</p>

<pre> t/model_tests.d
 \-- dpkg-test-conf.pl         # subtest specification
 \-- dpkg-examples
     \-- libversion            # example subdir, used as test case name
         \-- debian            # directory for used by test case
             |-- changelog
             |-- compat
             |-- control
             |-- copyright
             |-- rules
             |-- source
             |   \-- format
             \-- watch
</pre>
<p>See &quot;Examples&quot; for a link to the (many) Dpkg model tests</p> <h3>More complex file layout</h3>
<p>Each test case is a sub-directory on the &quot;*-examples&quot; directory and contains several files. The destination of the test files may depend on the system (e.g. the OS). For instance, system wide &quot;ssh_config&quot; is stored in &quot;/etc/ssh&quot; on Linux, and directly in &quot;/etc&quot; on MacOS.</p>
<p>These files are copied in a test directory using a &quot;setup&quot; parameter in test case specification.</p>
<p>Let's consider this example of 2 tests cases for ssh:</p>

<pre> t/model_tests.d/
 |-- ssh-test-conf.pl
 |-- ssh-examples
     \-- basic
         |-- system_ssh_config
         \-- user_ssh_config
</pre>
<p>Unfortunately, &quot;user_ssh_config&quot; is a user file, so you need to specify where is located the home directory of the test with another global parameter:</p>

<pre>  home_for_test =&gt; '/home/joe' ;
</pre>
<p>For Linux only, the &quot;setup&quot; parameter is:</p>

<pre> setup =&gt; {
   system_ssh_config =&gt; '/etc/ssh/ssh_config',
   user_ssh_config   =&gt; &quot;~/.ssh/config&quot;
 }
</pre>
<p>On the other hand, system wide config file is different on MacOS and the test file must be copied in the correct location. When the value of the &quot;setup&quot; hash is another hash, the key of this other hash is used as to specify the target location for other OS (as returned by Perl $^O variable:</p>

<pre>      setup =&gt; {
        'system_ssh_config' =&gt; {
            'darwin' =&gt; '/etc/ssh_config',
            'default' =&gt; '/etc/ssh/ssh_config',
        },
        'user_ssh_config' =&gt; &quot;~/.ssh/config&quot;
      }
</pre>
<p>&quot;systemd&quot; is another beast where configuration files can be symlinks to &quot;/dev/null&quot; or other files. To emulate this situation, use an array as setup target:</p>

<pre>  setup =&gt; {
      # test data file =&gt; [ link (may be repeated), ..       link(s) target contains test data ]
      'ssh.service' =&gt; [ '/etc/systemd/system/sshd.service', '/lib/systemd/system/ssh.service' ]
  }
</pre>
<p>This will result in a symlink like:</p>

<pre>   wr_root/model_tests/test-sshd-service/etc/systemd/system/sshd.service
   -&gt; /absolute_path_to/wr_root/model_tests/test-sshd-service/lib/systemd/system/ssh.service
</pre>
<p>See the actual Ssh and Sshd model tests &lt;https://github.com/dod38fr/config-model-openssh/tree/master/t/model_tests.d&gt;</p> <h3>Basic test specification</h3>
<p>Each model subtest is specified in &quot;&lt;app&gt;-test-conf.pl&quot;. This file must return a data structure containing the test specifications. Each test data structure contains global parameters (Applied to all tests cases) and test cases parameters (parameters are applied to the test case)</p>

<pre> use strict;
 use warnings;
 {
   # global parameters
   # config file name (used to copy test case into test wr_root/model_tests directory)
   conf_file_name =&gt; &quot;fstab&quot;,
   # config dir where to copy the file (optional)
   conf_dir =&gt; &quot;etc&quot;,
   # home directory for this test
   home_for_test =&gt; '/home/joe'
   tests =&gt;  [
     {
       # test case 1
       name =&gt; 'my_first_test',
       # other test case parameters
     },
     {
       # test case 2
       name =&gt; 'my_second_test',
       # other test case parameters
     },
     # ...
   ],
 };
 # do not add 1; at the end of the file
</pre>
<p>In the example below, &quot;t0&quot; file is copied in &quot;wr_root/model_tests/test-t0/etc/fstab&quot;.</p>

<pre> use strict;
 use warnings;
 {
   # list of tests.
   tests =&gt; [
     {
       # test name
       name =&gt; 't0',
       # add optional specification here for t0 test
     },
     {
       name =&gt; 't1',
       # add optional specification here for t1 test
     },
   ]
 };
</pre>
<p>You can suppress warnings by specifying &quot;no_warnings =&gt; 1&quot; in each test case. On the other hand, you may also want to check for warnings specified to your model. In this case, you should avoid specifying &quot;no_warnings&quot; here and specify warning tests or warning filters as mentioned below.</p>
<p>See actual fstab test &lt;https://github.com/dod38fr/config-model/blob/master/t/model_tests.d/fstab-test-conf.pl&gt;.</p> <h3>Skip a test</h3>
<p>A test file can be skipped using &quot;skip&quot; global test parameter.</p>
<p>In this example, test is skipped when not running on a Debian system:</p>

<pre> eval { require AptPkg::Config; };
 my $skip = ( $@ or not -r '/etc/debian_version' ) ? 1 : 0;
 {
   skip =&gt; $skip,
   tests =&gt; [ ] ,
 };
</pre> <h3>Internal tests or backend tests</h3>
<p>Some tests require the creation of a configuration class dedicated for test (typically to test corner cases on a backend).</p>
<p>This test class can be created directly in the test specification by specifying tests classes in &quot;config_classes&quot; global test parameter in an array ref. Each array element is a data structure that use create_config_class parameters. See for instance the layer test &lt;https://github.com/dod38fr/config-model/blob/master/t/model_tests.d/layer-test-conf.pl&gt; or the test for shellvar backend &lt;https://github.com/dod38fr/config-model/blob/master/t/model_tests.d/backend-shellvar-test-conf.pl&gt;.</p>
<p>In this case, no application exist for such classes so the model to test must be specified in a global test parameter:</p>

<pre>  return {
    config_classes =&gt; [ { name =&gt; &quot;Foo&quot;, element =&gt; ... } , ... ],
    model_to_test =&gt; &quot;Foo&quot;,
    tests =&gt; [ ... ]
  };
</pre> <h3>Test specification with arbitrary file names</h3>
<p>In some models, like late &quot;Multistrap&quot;, the config file is chosen by the user. In this case, the file name must be specified for each tests case:</p>

<pre> {
   tests =&gt; [ {
       name        =&gt; 'arm',
       config_file =&gt; '/home/foo/my_arm.conf',
       check       =&gt; {},
    }]
 };
</pre> <h3>Backend argument</h3>
<p>Some application like systemd requires a backend argument specified by user (e.g. a service name for systemd). The parameter &quot;backend_arg&quot; can be specified to emulate this behavior.</p> <h3>Re-use test data</h3>
<p>When the input data for test is quite complex (several files), it may be interesting to re-use these data for other test cases. Knowing that test names must be unique, you can re-use test data with &quot;data_from&quot; parameter. For instance:</p>

<pre>  tests =&gt; [
    {
        name  =&gt; 'some-test',
        # ...
    },
    {
        name  =&gt; 'some-other-test',
        data_from  =&gt; 'some-test',    # re-use data from test above
        # ...
    },
  ]
</pre>
<p>See plainfile backend test &lt;https://github.com/dod38fr/config-model/blob/master/t/model_tests.d/backend-plainfile-test-conf.pl&gt; for a real life example.</p>
<p>Likewise, it may be useful to re-use test data from another group of test. Lets see this example from &quot;systemd-service-test-conf.pl&quot;:</p>

<pre>    {
        name =&gt; 'transmission',
        data_from_group =&gt; 'systemd', # i.e from ../systemd-examples
    }
</pre>
<p>&quot;data_from&quot; and &quot;data_from_group&quot; can be together.</p> <h3>Test scenario</h3>
<p>Each subtest follow a sequence explained below. Each step of this sequence may be altered by adding test case parameters in &quot;&lt;model-to-test&gt;-test-conf.pl&quot;:</p>
<ul> <li>Setup test in &quot;wr_root/model_tests/&lt;subtest name&gt;/&quot;. If your configuration file layout depend on the target system, you will have to specify the path using &quot;setup&quot; parameter. See &quot;More complex file layout&quot;.</li> <li>Create configuration instance, load config data and check its validity. Use &quot;load_check =&gt; 'no'&quot; if your file is not valid.</li> <li>Check for config data warnings. You should pass the list of expected warnings that are emitted through Log::Log4perl. The array ref is passed as is to the &quot;expect&quot; function of &quot;expect&quot; in Test::Log::Lo4Perl. E.g:  <pre>    log4perl_load_warnings =&gt; [
         [ 'Tree.Node', (warn =&gt; qr/deprecated/) x 2 ]  ,
         [ 'Tree.Element.Value' , ( warn =&gt; qr/skipping/) x 2 ]
    ]
    </pre> <p>The Log classes are specified in &quot;cme/Logging&quot;.</p> <p>Log levels below &quot;warn&quot; are ignored.</p> <p>Note that log tests are disabled when &quot;--log&quot; option is used, hence all warnings triggered by the tests are shown.</p> <p>Config::Model is currently transitioning from traditional &quot;warn&quot; to warn logs. To avoid breaking all tests based on this module, the warnings are emitted through Log::Log4perl only when $::_use_log4perl_to_warn is set. This hack will be removed once all warnings checks in tests are ported to log4perl checks.</p> </li> <li>DEPRECATED. Check for config data warning. You should pass the list of expected warnings. E.g.  <pre>    load_warnings =&gt; [ qr/Missing/, (qr/deprecated/) x 3 , ],
    </pre> <p>Use an empty array_ref to mask load warnings.</p> </li> <li>Optionally run update command:  <pre> update =&gt; {
    returns =&gt; 'foo' , # optional
    no_warnings =&gt; [ 0 | 1 ], # default 0
    quiet =&gt; [ 0 | 1], # default 0, passed to update method
    load4perl_update_warnings =&gt; [ ... ] # Test::Log::Log4perl::expect arguments
 }
    </pre> <p>Where:</p> </li>
</ul> <ul> <li>&quot;returns&quot; is the expected return value (optional).</li> <li>&quot;no_warnings&quot; can be used to suppress the warnings coming from Config::Model::Value. Note that &quot;no_warnings =&gt; 1&quot; may be useful for less verbose test.</li> <li>&quot;quiet&quot; to suppress progress messages during update.</li> <li>&quot;log4perl_update_warnings&quot; is used to check the warnings produced during update. The argument is passed to &quot;expect&quot; function of Test::Log::Log4perl. See &quot;load_warnings&quot; parameter above for more details.</li> <li>DEPRECATED. &quot;update_warnings&quot; is an array ref of quoted regexp (See qr operator) to check the warnings produced during update. Please use &quot;log4perl_update_warnings&quot; instead.</li>
</ul> <p>All other arguments are passed to &quot;update&quot; method.</p> <ul> <li>Optionally load configuration data. You should design this config data to suppress any error or warning mentioned above. E.g:  <pre>    load =&gt; 'binary:seaview Synopsis=&quot;multiplatform interface for sequence alignment&quot;',
    </pre> <p>See Config::Model::Loader for the syntax of the string accepted by &quot;load&quot; parameter.</p> </li> <li>Optionally, run a check before running apply_fix (if any). This step is useful to check warning messages:  <pre>   check_before_fix =&gt; {
      dump_errors   =&gt; [ ... ] # optional, see below
      log4perl_dump_warnings =&gt; [ ... ] # optional, see below
   }
    </pre> <p>Use &quot;dump_errors&quot; if you expect issues:</p>  <pre>  check_before_fix =&gt; {
    dump_errors =&gt;  [
        # the issues  and a way to fix the issue using Config::Model::Node::load
        qr/mandatory/ =&gt; 'Files:&quot;*&quot; Copyright:0=&quot;(c) foobar&quot;',
        qr/mandatory/ =&gt; ' License:FOO text=&quot;foo bar&quot; ! Files:&quot;*&quot; License short_name=&quot;FOO&quot; '
    ],
  }
    </pre> <p>Likewise, specify any expected warnings:</p>  <pre>  check_before_fix =&gt; {
        log4perl_dump_warnings =&gt; [ ... ],
  }
    </pre> <p>&quot;log4perl_dump_warnings&quot; passes the array ref content to &quot;expect&quot; function of Test::Log::Log4perl.</p> <p>Both &quot;log4perl_dump_warnings&quot; and &quot;dump_errors&quot; can be specified in &quot;check_before_fix&quot; hash.</p> </li> <li>Optionally, call apply_fixes:  <pre>    apply_fix =&gt; 1,
    </pre> </li> <li>Call dump_tree to check the validity of the data after optional &quot;apply_fix&quot;. This step is not optional. <p>As with &quot;check_before_fix&quot;, both &quot;dump_errors&quot; or &quot;log4perl_dump_warnings&quot; can be specified in &quot;full_dump&quot; parameter:</p>  <pre> full_dump =&gt; {
     log4perl_dump_warnings =&gt; [ ... ], # optional
     dump_errors            =&gt; [ ... ], # optional
 }
    </pre> </li> <li>Run specific content check to verify that configuration data was retrieved correctly:  <pre>    check =&gt; {
        'fs:/proc fs_spec' =&gt; &quot;proc&quot;,
        'fs:/proc fs_file' =&gt; &quot;/proc&quot;,
        'fs:/home fs_file' =&gt; &quot;/home&quot;,
    },
    </pre> <p>The keys of the hash points to the value to be checked using the syntax described in &quot;grab&quot; in Config::Model::Role::Grab.</p> <p>Multiple check on the same item can be applied with a array ref:</p>  <pre>    check =&gt; [
        Synopsis =&gt; 'fix undefined path_max for st_size zero',
        Description =&gt; [ qr/^The downstream/,  qr/yada yada/ ]
    ]
    </pre> <p>You can run check using different check modes (See &quot;fetch&quot; in Config::Model::Value) by passing a hash ref instead of a scalar :</p>  <pre>    check  =&gt; {
        'sections:debian packages:0' =&gt; { mode =&gt; 'layered', value =&gt; 'dpkg-dev' },
        'sections:base packages:0'   =&gt; { mode =&gt; 'layered', value =&gt; &quot;gcc-4.2-base' },
    },
    </pre> <p>The whole hash content (except &quot;value&quot;) is passed to grab and fetch</p> <p>A regexp can also be used to check value:</p>  <pre>   check =&gt; {
      &quot;License text&quot; =&gt; qr/gnu/i,
   }
    </pre> <p>And specification can nest hash or array style:</p>  <pre>   check =&gt; {
      &quot;License:0 text&quot; =&gt; qr/gnu/i,
      &quot;License:1 text&quot; =&gt; [ qr/gnu/i, qr/Stallman/ ],
      &quot;License:2 text&quot; =&gt; { mode =&gt; 'custom', value =&gt; [ qr/gnu/i , qr/Stallman/ ] },
      &quot;License:3 text&quot; =&gt; [ qr/General/], { mode =&gt; 'custom', value =&gt; [ qr/gnu/i , qr/Stallman/ ] },
   }
    </pre> </li> <li>Verify if a hash contains one or more keys (or keys matching a regexp):  <pre> has_key =&gt; [
    'sections' =&gt; 'debian', # sections must point to a hash element
    'control' =&gt; [qw/source binary/],
    'copyright Files' =&gt; qr/.c$/,
    'copyright Files' =&gt; [qr/\.h$/], qr/\.c$/],
 ],
    </pre> </li> <li>Verify that a hash does <b>not</b> have a key (or a key matching a regexp):  <pre> has_not_key =&gt; [
    'copyright Files' =&gt; qr/.virus$/ # silly, isn't ?
 ],
    </pre> </li> <li>Verify annotation extracted from the configuration file comments:  <pre>    verify_annotation =&gt; {
            'source Build-Depends' =&gt; &quot;do NOT add libgtk2-perl to build-deps (see bug #554704)&quot;,
            'source Maintainer' =&gt; &quot;what a fine\nteam this one is&quot;,
        },
    </pre> </li> <li>Write back the config data in &quot;wr_root/model_tests/&lt;subtest name&gt;/&quot;. Note that write back is forced, so the tested configuration files are written back even if the configuration values were not changed during the test. <p>You can skip warning when writing back with the global :</p>  <pre>    no_warnings =&gt; 1,
    </pre> </li> <li>Check the content of the written files(s) with Test::File::Contents. Tests can be grouped in an array ref:  <pre>   file_contents =&gt; {
            &quot;/home/foo/my_arm.conf&quot; =&gt; &quot;really big string&quot; ,
            &quot;/home/bar/my_arm.conf&quot; =&gt; [ &quot;really big string&quot; , &quot;another&quot;], ,
        }
   file_contents_like =&gt; {
            &quot;/home/foo/my_arm.conf&quot; =&gt; [ qr/should be there/, qr/as well/ ] ,
   }
   file_contents_unlike =&gt; {
            &quot;/home/foo/my_arm.conf&quot; =&gt; qr/should NOT be there/ ,
   }
    </pre> </li> <li>Check the mode of the written files:  <pre>  file_mode =&gt; {
     &quot;~/.ssh/ssh_config&quot;     =&gt; oct(600), # better than 0600
     &quot;debian/stuff.postinst&quot; =&gt; oct(755),
  }
    </pre> <p>Only the last four octets of the mode are tested. I.e. the test is done with &quot; $file_mode &amp; oct(7777) &quot;</p> <p>Note: this test is skipped on Windows</p> </li> <li>Check added or removed configuration files. If you expect changes, specify a subref to alter the file list:  <pre>    file_check_sub =&gt; sub {
        my $list_ref = shift ;
        # file added during tests
        push @$list_ref, &quot;/debian/source/format&quot; ;
    },
    </pre> <p>Note that actual and expected file lists are sorted before check, adding a file can be done with &quot;push&quot;.</p> </li> <li>Copy all config data from &quot;wr_root/model_tests/&lt;subtest name&gt;/&quot; to &quot;wr_root/model_tests/&lt;subtest name&gt;-w/&quot;. This steps is necessary to check that configuration written back has the same content as the original configuration.</li> <li>Create a second configuration instance to read the conf file that was just copied (configuration data is checked.)</li> <li>You can skip the load check if the written file still contain errors (e.g. some errors were ignored and cannot be fixed) with &quot;load_check2 =&gt; 'no'&quot;</li> <li>Optionally load configuration data in the second instance. You should design this config data to suppress any error or warning that occur in the step below. E.g:  <pre>    load2 =&gt; 'binary:seaview',
    </pre> <p>See Config::Model::Loader for the syntax of the string accepted by &quot;load2&quot; parameter.</p> </li> <li>Compare data read from original data.</li> <li>Run specific content check on the <b>written</b> config file to verify that configuration data was written and retrieved correctly:  <pre>    wr_check =&gt; {
        'fs:/proc fs_spec' =&gt;          &quot;proc&quot; ,
        'fs:/proc fs_file' =&gt;          &quot;/proc&quot;,
        'fs:/home fs_file' =&gt;          &quot;/home&quot;,
    },
    </pre> <p>Like the &quot;check&quot; item explained above, you can run &quot;wr_check&quot; using different check modes.</p> </li>
</ul> <h3>Running the test</h3>
<p>Run all tests with one of these commands:</p>

<pre> prove -l t/model_test.t :: [ --trace ] [ --log ] [ --error ] [ &lt;model_name&gt; [ &lt;regexp&gt; ]]
 perl -Ilib t/model_test.t  [ --trace ] [ --log ] [ --error ] [ &lt;model_name&gt; [ &lt;regexp&gt; ]]
</pre>
<p>By default, all tests are run on all models.</p>
<p>You can pass arguments to &quot;t/model_test.t&quot;:</p>
<ul> <li>Optional parameters: &quot;--trace&quot; to get test traces. &quot;--error&quot; to get stack trace in case of errors, &quot;--log&quot; to have logs. E.g.  <pre>  # run with log and error traces
  prove -lv t/model_test.t :: --error --logl
    </pre> </li> <li>The model name to tests. E.g.:  <pre>  # run only fstab tests
  prove -lv t/model_test.t :: fstab
    </pre> </li> <li>A regexp to filter subtest E.g.:  <pre>  # run only fstab tests foobar subtest
  prove -lv t/model_test.t :: fstab foobar
  # run only fstab tests foo subtest
  prove -lv t/model_test.t :: fstab '^foo$'
    </pre> </li>
</ul> <h2>Examples</h2>
<p>Some of these examples may still use global variables (which is deprecated). Such files may be considered as buggy after Aug 2019. Please warn the author if you find one.</p>
<ul> <li>LCDproc &lt;http://lcdproc.org&gt; has a single configuration file: &quot;/etc/LCDd.conf&quot;. Here's LCDproc test layout &lt;https://github.com/dod38fr/config-model-lcdproc/tree/master/t/model_tests.d&gt; and the test specification &lt;https://github.com/dod38fr/config-model-lcdproc/blob/master/t/model_tests.d/lcdd-test-conf.pl&gt;</li> <li>Dpkg packages are constructed from several files. These files are handled like configuration files by Config::Model::Dpkg &lt;https://salsa.debian.org/perl-team/modules/packages/libconfig-model-dpkg-perl&gt;. The test layout &lt;https://salsa.debian.org/perl-team/modules/packages/libconfig-model-dpkg-perl/-/tree/master/t/model_tests.d&gt; features test with multiple file in dpkg-examples &lt;https://deb.li/F8cx&gt;. The test is specified in &lt;https://deb.li/3fx4E&gt;.</li> <li>backend-shellvar-test-conf.pl &lt;https://github.com/dod38fr/config-model/blob/master/t/model_tests.d/backend-shellvar-test-conf.pl&gt; is a more complex example showing how to test a backend. The test is done creating a dummy model within the test specification.</li>
</ul> <h2>CREDITS</h2>
<p>In alphabetical order:</p>
<dl> 
<dt>•</dt> 
<dd>Cyrille Bollu</dd>
</dl>
<p>Many thanks for your help.</p> <h2>SEE ALSO</h2>
<ul> <li>Config::Model</li> <li>Test::More</li>
</ul> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013-2020, 2026 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre> <h2>SUPPORT</h2> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/Config-Model-Tester&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/C/Config-Model-Tester&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=Config-Model-Tester&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=Config::Model::Tester&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;ddumont at cpan.org&quot;, or through the web interface at &lt;https://github.com/dod38fr/config-model-tester/issues&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;http://github.com/dod38fr/config-model-tester.git&gt;</p>

<pre>  git clone git://github.com/dod38fr/config-model-tester.git
</pre>
