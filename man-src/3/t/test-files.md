---
title: "Test::Files(3)"
name: "test-files"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-files/"
description: "Test::Files – A Test::Builder <https://metacpan.org/pod/Test::Builder> based module to ease testing with files and dirs."
---

<p>Test::Files – A Test::Builder &lt;https://metacpan.org/pod/Test::Builder&gt; based module to ease testing with files and dirs.</p>
<p>In general, the following can be tested:</p>
<ul> <li>If the contents of the file being tested match the expected pattern.</li> <li>If the file being tested is identical to the expected file in regard to contents, or size, or existence. If necessary, some parts of the contents can be excluded from the comparison.</li> <li>If the directory being tested contains all expected files.</li> <li>If the files in the directory being tested are identical to the files in the reference directory in regard to contents, or size, or existence. If necessary, some files as well as some parts of contents can be excluded from the comparison.</li> <li>If all files in the directory being tested fulfill certain requirements.</li> <li>If the archive (container) being tested is logically identical to the the reference archive (container). If necessary, some members of archives, as well as some parts of their contents, as well as some metadata can be excluded from the comparison.</li>
</ul> <h2>SYNOPSIS</h2>
<p>All examples listed below can be found and executed using xt/synopsis.t located on GitHub &lt;https://github.com/jsf116/Test-Files&gt;.</p><pre><code>  use Path::Tiny qw( path );
  use Test::Files;
  my $got_file       = path( 'path' )-&gt;child( qw( got file ) );
  my $reference_file = path( 'path' )-&gt;child( qw( reference file ) );
  my $got_dir        = path( 'path' )-&gt;child( qw( got dir ) );
  my $reference_dir  = path( 'path' )-&gt;child( qw( reference dir with some stuff ) );
  my @file_list      = qw( expected file );
  my ( $content_check, $expected, $filter, $options );
  plan( 24 );
  # Simply compares file contents to a string:
  $expected = "contents\nof file";
  file_ok( $got_file, $expected, 'got file has expected contents' );
  # Two identical variants comparing file contents
  # to a string ignoring differences in time stamps:
  $expected = "filtered contents\nof file\ncreated at 00:00:00";
  $filter   = sub {
    shift =~ s{ \b (?: [01] \d | 2 [0-3] ) : (?: [0-5] \d ) : (?: [0-5] \d ) \b }
              {00:00:00}grx
  };
  $options  = { FILTER =&gt; $filter };
  file_ok       (
    $got_file, $expected, $options,
    "'$got_file' has contents expected after filtering"
  );
  file_filter_ok(
    $got_file, $expected, $filter,
    "'$got_file' has contents expected after filtering"
  );
  # Simply compares two file contents:
  compare_ok( $got_file, $reference_file, 'files are the same' );
  # Two identical variants comparing contents of two files
  # ignoring differences in time stamps:
  $filter  = sub {
    shift =~ s{ \b (?: [01] \d | 2 [0-3] ) : (?: [0-5] \d ) : (?: [0-5] \d ) \b }
              {00:00:00}grx
  };
  $options = { FILTER =&gt; $filter };
  compare_ok       (
    $got_file, $reference_file, $options, 'files are almost the same'
  );
  compare_filter_ok(
    $got_file, $reference_file, $filter,  'files are almost the same'
  );
  # Verifies if both got file and reference file exist:
  $options = { EXISTENCE_ONLY =&gt; 1 };
  compare_ok( $got_file, $reference_file, $options, 'both files exist' );
  # Verifies if got file and reference file have identical size:
  $options = { SIZE_ONLY =&gt; 1 };
  compare_ok(
    $got_file, $reference_file, $options, 'both files have identical size'
  );
  # Verifies if the directory has all expected files (not recursively!):
  $expected = [ qw( files got_dir must contain ) ];
  dir_contains_ok( $got_dir, $expected, 'directory has all files in list' );
  # Two identical variants doing the same verification as before,
  # but additionally verifying if the directory has nothing
  # but the expected files (not recursively!):
  $options = { SYMMETRIC =&gt; 1 };
  dir_contains_ok     (
    $got_dir, $expected, $options, 'directory has exactly the files in the list'
  );
  dir_only_contains_ok(
    $got_dir, $expected,           'directory has exactly the files in the list'
  );
  # The same as before, but recursive:
  $options = { RECURSIVE =&gt; 1, SYMMETRIC =&gt; 1 };
  dir_contains_ok(
    $got_dir, $expected, $options,
    'directory and its subdirectories have exactly the files in the list'
  );
  # The same as before, but ignoring files,
  # which names do not match the required pattern (file "must" will be skipped):
  $options = { NAME_PATTERN =&gt; '^[cfg]', RECURSIVE =&gt; 1, SYMMETRIC =&gt; 1 };
  dir_contains_ok(
    $got_dir, $expected, $options,
    'directory and its subdirectories ' .
    "have exactly the files in the list except of file 'must'"
  );
  # Compares two directories by comparing file contents (not recursively!):
  compare_dirs_ok(
    $got_dir, $reference_dir,
    "all files from '$got_dir' are the same in '$reference_dir' " .
    '(same names, same contents), subdirs are skipped'
  );
  # The same as before, but subdirectories are considered, too:
  $options = { RECURSIVE =&gt; 1 };
  compare_dirs_ok(
    $got_dir, $reference_dir, $options,
    "all files from '$got_dir' and its subdirs are the same in '$reference_dir'"
  );
  # The same as before, but only file sizes are compared:
  $options = { RECURSIVE =&gt; 1, SIZE_ONLY =&gt; 1 };
  compare_dirs_ok(
    $got_dir, $reference_dir, $options,
    "all files from '$got_dir' and its subdirs have same sizes in '$reference_dir'"
  );
  # The same as before, but only file existence is verified:
  $options = { EXISTENCE_ONLY =&gt; 1, RECURSIVE =&gt; 1 };
  compare_dirs_ok(
    $got_dir, $reference_dir, $options,
    "all files from '$got_dir' and its subdirs exist in '$reference_dir'"
  );
  # The same as before, but only files with base names starting with 'A' are considered:
  $options = { EXISTENCE_ONLY =&gt; 1, NAME_PATTERN =&gt; '^A', RECURSIVE =&gt; 1 };
  compare_dirs_ok(
    $got_dir, $reference_dir, $options,
    "all files from '$got_dir' and its subdirs " .
    "with base names starting with 'A' exist in '$reference_dir'"
  );
  # The same as before, but the symmetric verification is requested:
  $options = {
    EXISTENCE_ONLY =&gt; 1,
    NAME_PATTERN   =&gt; '^A',
    RECURSIVE      =&gt; 1,
    SYMMETRIC      =&gt; 1,
  };
  compare_dirs_ok(
    $got_dir, $reference_dir, $options,
    "all files from '$got_dir' and its subdirs with base names " .
    "starting with 'A' exist in '$reference_dir' and vice versa"
  );
  # Two identical variants of comparison of two directories by file contents,
  # whereas these contents are first filtered
  # so that time stamps in form of 'HH:MM:SS' are replaced by '00:00:00'
  # like in examples for file_filter_ok and compare_filter_ok:
  $filter  = sub {
    shift =~ s{ \b (?: [01] \d | 2 [0-3] ) : (?: [0-5] \d ) : (?: [0-5] \d ) \b }
              {00:00:00}grx
  };
  $options = { FILTER =&gt; $filter };
  compare_dirs_ok(
    $got_dir, $reference_dir, $options,
    "all files from '$got_dir' are the same in '$reference_dir', " .
    'subdirs are skipped, differences of time stamps ignored'
  );
  compare_dirs_filter_ok(
    $got_dir, $reference_dir, $filter,
    "all files from '$got_dir' are the same in '$reference_dir', " .
    'subdirs are skipped, differences of time stamps ignored'
  );
  # Verifies if all plain files in directory and its subdirectories
  # contain the word 'good' (take into consideration the -f test below
  # excluding special files from comparison!):
  $content_check = sub {
    my ( $file ) = @_;
    ! -f $file or path( $file )-&gt;slurp =~ / \b good \b /x;
  };
  $options       = { RECURSIVE =&gt; 1 };
  find_ok(
    $got_dir, $content_check, $options,
    "all files from '$got_dir' and subdirectories contain the word 'good'"
  );
  # Compares PKZIP archives considering both global and file comments.
  # Both archives contain the same members in different order:
  my $extract = sub {
    my ( $file ) = @_;
    my $zip = Archive::Zip-&gt;new();
    die( "Cannot read '$file'" ) if $zip-&gt;read( $file ) != AZ_OK;
    die( "Cannot extract from '$file'" ) if $zip-&gt;extractTree != AZ_OK;
  };
  my $meta_data = sub {
    my ( $file ) = @_;
    my $zip = Archive::Zip-&gt;new();
    die( "Cannot read '$file'" ) if $zip-&gt;read( $file ) != AZ_OK;
    my %meta_data = ( '' =&gt; $zip-&gt;zipfileComment );
    $meta_data{ $_-&gt;fileName } = $_-&gt;fileComment foreach $zip-&gt;members;
    return \%meta_data;
  };
  my $got_compressed_content       = path( "$got_file.zip"       )-&gt;slurp;
  my $reference_compressed_content = path( "$reference_file.zip" )-&gt;slurp;
  ok(
    $got_compressed_content ne $reference_compressed_content,
    "'$got_file.zip' and '$reference_file.zip' are physically different, but"
  );
  compare_archives_ok(
    "$got_file.zip", "$reference_file.zip", { EXTRACT =&gt; $extract, META_DATA =&gt; $meta_data },
    "'$got_file.zip' and '$reference_file.zip' are logically identical"
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module is like Test2::V0 &lt;https://metacpan.org/pod/Test2::V0&gt; or Test::Expander &lt;https://metacpan.org/pod/Test::Expander&gt;, in fact you should use that first as shown above. It supports comparison of files and directories in different ways.</p>
<p>Any file or directory passed to functions of this module can be both a string or an object of Path::Tiny &lt;https://metacpan.org/pod/Path::Tiny&gt;.</p>
<p>Though the test names i.e. the last parameter of every function is optional, you should provide a name of each test for a better maintainability.</p>
<p>You should follow the lead of the &quot;SYNOPSIS&quot; examples and use Path::Tiny &lt;https://metacpan.org/pod/Path::Tiny&gt; or, if you prefer, File::Spec &lt;https://metacpan.org/pod/File::Spec&gt;. This makes it much more likely that your tests will pass on a different operating system.</p>
<p>All of the contents comparison routines provide diff diagnostic output when they report failure. The diff output style can be changed using the option <b>STYLE</b> (see below).</p>
<p>The filter function receives each line of each file. It may perform any necessary transformations (like excising dates), then it must return the line in (possibly) transformed state. For example, the first filter of Phil Crow &lt;https://metacpan.org/author/PHILCROW&gt;, the creator of this module was</p>

<pre>  sub chop_dates {
    my $line = shift;
    $line =~ s/\d{4}(.\d\d){5}//g;
    return $line;
  }
</pre>
<p>This removes all strings like <b>2003.10.14.14.17.37</b>. Everything else is unchanged and failing tests started passing when they should. If you want to exclude the line from consideration, return empty string or <b>undef</b>.</p> <h3>FUNCTIONS</h3>
<p><i>file_ok</i></p>
<p>There are two forms of calls:</p>
<dl> 
<dt>The generic form.</dt> 
<dd><b>file_ok( </b><b>$got_file</b><b>, </b><b>$expected_string</b><b>, \%options, </b><b>$test_name</b><b> )</b></dd> 
<dt>The short form, which is also backward compatible.</dt> 
<dd><b>file_ok( </b><b>$got_file</b><b>, </b><b>$expected_string</b><b>, </b><b>$test_name</b><b> )</b></dd>
</dl>
<p>Compares the contents of a file <b>$got_file</b><b></b> to a string <b></b><b>$expected_string</b><b></b>.</p>
<p>In the generic form, if the parameter <b>\%options</b> is passed and contains the key <b>FILTER</b>, <b>file_ok</b> provides the same functionality as <b>file_filter_ok</b>.</p>
<p>Supported options:</p>
<dl> 
<dt><b>FILTER</b></dt> 
<dd>Code reference providing filtering of file contents before comparison. The only expected parameter is the current line from the file contents, the return value replaces this line. In addition, the special variable <b>$.</b> representing the number of the current line in the file can be used. If the return value is undefined, empty string is returned instead. Line breaks are neither removed nor added after the execution. <p>Defaults to <b>undef</b> i.e. no filtering is provided.</p> </dd> 
<dt>All options supported by Text::Diff &lt;https://metacpan.org/pod/Text::Diff&gt; except of <b>FILENAME_A</b> and <b>FILENAME_B</b>.</dt> 
<dd>The most useful of them seems to be <b>STYLE</b> defining the style of output for content differences. Defaults to <b>Unified</b>.</dd>
</dl>
<p><i>file_filter_ok</i></p>
<p>There is only one form of call namely <b>file_filter_ok( </b><b>$got_file</b><b>, </b><b>$expected_string</b><b>, \&amp;filter_func, </b><b>$test_name</b><b> )</b>.</p>
<p>Works like <b>file_ok</b> with the option <b>FILTER</b> i.e. compares the contents of a file to a string, but filters the file first using <b>&amp;filter_func</b> for that. The string contents must be filtered before if necessary.</p>
<p>This function is deprecated and stays for backward compatibility reasons only.</p>
<p><i>compare_ok</i></p>
<p>There are two forms of calls:</p>
<dl> 
<dt>The generic form.</dt> 
<dd><b>compare_ok( </b><b>$got_file</b><b>, </b><b>$reference_file</b><b>, \%options, </b><b>$test_name</b><b> )</b></dd> 
<dt>The short form, which is also backward compatible.</dt> 
<dd><b>compare_ok( </b><b>$got_file</b><b>, </b><b>$reference_file</b><b>, </b><b>$test_name</b><b> )</b></dd>
</dl>
<p>Compares two files.</p>
<p>In the generic form, if the parameter <b>\%options</b> is passed and contains the key <b>FILTER</b>, <b>compare_ok</b> provides the same functionality as <b>compare_filter_ok</b>.</p>
<p>Supported options:</p>
<dl> 
<dt><b>EXISTENCE_ONLY</b></dt> 
<dd>Boolean. If set to <b>true</b>, only existence of both <b>$got_file</b><b></b> and <b></b><b>$reference_file</b><b></b> is compared. <p>Defaults to <b>false</b>.</p> </dd> 
<dt><b>FILTER</b></dt> 
<dd>Code reference providing filtering of file contents before comparison and being applied to both <b>$got_file</b><b></b> and <b></b><b>$reference_file</b><b></b>. The only expected parameter is the current line from the file contents, the return value replaces this line. In addition, the special variable <b>$.</b> representing the number of the current line in the file can be used. If the return value is undefined, empty string is returned instead. Line breaks are neither removed nor added after the execution. <p>Ignored if either <b>EXISTENCE_ONLY</b> or <b>SIZE_ONLY</b> is set to <b>true</b>.</p> <p>Defaults to <b>undef</b> i.e. no filtering is provided.</p> </dd> 
<dt><b>SIZE_ONLY</b></dt> 
<dd>Boolean. If set to <b>true</b> and the options <b>EXISTENCE_ONLY</b> is not set to <b>true</b>, <b>$got_file</b><b></b> and <b></b><b>$reference_file</b><b></b> are compared by size only. <p>Defaults to <b>false</b>.</p> </dd> 
<dt>All options supported by Text::Diff &lt;https://metacpan.org/pod/Text::Diff&gt; except of <b>FILENAME_A</b> and <b>FILENAME_B</b>.</dt> 
<dd>The most useful of them seems to be <b>STYLE</b> defining the style of output for content differences. Defaults to <b>Unified</b>.</dd>
</dl>
<p><i>compare_filter_ok</i></p>
<p>There is only one form of call namely <b>compare_filter_ok( </b><b>$got_file</b><b>, </b><b>$reference_file</b><b>, \&amp;filter_func, </b><b>$test_name</b><b> )</b>.</p>
<p>Works like <b>compare_ok</b> with option <b>FILTER</b> i.e. compares the contents of two files, but sends each line through the filter <b>&amp;filter_func</b> so things that shouldn't count against success can be stripped.</p>
<p>This function is deprecated and stays for backward compatibility reasons only.</p>
<p><i>dir_contains_ok</i></p>
<p>There are two forms of calls:</p>
<dl> 
<dt>The generic form.</dt> 
<dd><b>dir_contains_ok( </b><b>$got_dir</b><b>, \@file_list, \%options, </b><b>$test_name</b><b> )</b></dd> 
<dt>The short form, which is also backward compatible.</dt> 
<dd><b>dir_contains_ok( </b><b>$got_dir</b><b>, \@file_list, </b><b>$test_name</b><b> )</b></dd>
</dl>
<p>Verifies the directory <b>$got_dir</b><b></b> for the presence of a list files in <b></b><b>@file_list</b><b></b>. If <b></b><b>$got_dir</b><b></b> is a symlink, this will be accepted, but symlinks therein are not followed. Subdirectories are not involved in the verification, but files located therein are considered if recursive appraoch is required (see the option <b>RECURSIVE</b> below). Special files like named pipes are involved in the verification only if the sole file existence is required (see the option <b>EXISTENCE_ONLY</b> below), otherwise they are skipped and reported as error.</p>
<p>In the generic form, if the parameter <b>\%options</b> is passed and contains the key <b>SYMMETRIC</b> set to <b>true</b>, <b>dirs_contains_ok</b> provides the same functionality as <b>dir_only_contains_ok</b>.</p>
<p>Supported options:</p>
<dl> 
<dt><b>NAME_PATTERN</b></dt> 
<dd>String containing RegEx. Files with base names not matching this RegEx will be skipped. <p>Defaults to the dot sign (<b>.</b>) i.e. no file will be skipped.</p> </dd> 
<dt><b>RECURSIVE</b></dt> 
<dd>Boolean. If set to <b>true</b>, subdirectories of <b>$got_dir</b><b></b> will be checked, too. <p>Defaults to <b>false</b>.</p> </dd> 
<dt><b>SYMMETRIC</b></dt> 
<dd>Boolean. If set to <b>true</b>, additionally verifies if all files from <b>$got_dir</b><b></b> are listed in <b></b><b>@file_list</b><b></b>. <p>Defaults to <b>false</b>.</p> </dd>
</dl>
<p><i>dir_only_contains_ok</i></p>
<p>There is only one form of call namely <b>dir_only_contains_ok( </b><b>$got_dir</b><b>, \@file_list, </b><b>$test_name</b><b> )</b>.</p>
<p>Works like <b>dir_contains_ok</b> with option <b>SYMMETRIC</b> set to <b>true</b> i.e. checks directory without following symlinks therein to ensure that the listed files are present and that they are the only ones present.</p>
<p>This function is deprecated and stays for backward compatibility reasons only.</p>
<p><i>compare_dirs_ok</i></p>
<p>There are two forms of calls:</p>
<dl> 
<dt>The generic form.</dt> 
<dd><b>compare_dirs_ok( </b><b>$got_dir</b><b>, </b><b>$reference_dir</b><b>, \%options, </b><b>$test_name</b><b> )</b></dd> 
<dt>The short form, which is also backward compatible.</dt> 
<dd><b>compare_dirs_ok( </b><b>$got_dir</b><b>, </b><b>$reference_dir</b><b>, </b><b>$test_name</b><b> )</b></dd>
</dl>
<p>Compares all files in the directories <b>$got_dir</b><b></b> and <b></b><b>$reference_dir</b><b></b> reporting differences. If <b></b><b>$got_dir</b><b></b> or <b></b><b>$reference_dir</b><b></b> is a symlink, this will be accepted, but symlinks therein are not followed.</p>
<p>In the generic form, if the parameter <b>\%options</b> is passed and contains the key <b>FILTER</b>, <b>compare_dirs_ok</b> provides the same functionality as <b>compare_dirs_filter_ok</b>.</p>
<p>Supported options:</p>
<dl> 
<dt><b>EXISTENCE_ONLY</b></dt> 
<dd>Boolean. If set to <b>true</b>, only checks if every file from <b>$reference_dir</b><b></b> is found in <b></b><b>$got_dir</b><b></b>. <p>Defaults to <b>false</b>.</p> </dd> 
<dt><b>FILTER</b></dt> 
<dd>Code reference providing filtering of file contents before comparison and applied to files from both <b>$got_dir</b><b></b> and <b></b><b>$reference_dir</b><b></b>. The only expected parameter is the current line from the file contents, the return value replaces this line. In addition, the special variable <b>$.</b> representing the number of the current line in the file can be used. If the return value is undefined, empty string is returned instead. Line breaks are neither removed nor added after the execution. <p>Ignored if either <b>EXISTENCE_ONLY</b> or <b>SIZE_ONLY</b> is set to <b>true</b>.</p> <p>Defaults to <b>undef</b> i.e. no filtering is provided.</p> </dd> 
<dt><b>NAME_PATTERN</b></dt> 
<dd>String containing RegEx. Files with base names not matching this RegEx will be skipped both in <b>$got_dir</b><b></b> and <b></b><b>$reference_dir</b><b></b>. <p>Defaults to the dot sign (<b>.</b>) i.e. no file will be skipped.</p> </dd> 
<dt><b>RECURSIVE</b></dt> 
<dd>Boolean. If set to <b>true</b>, subdirectories of both <b>$got_dir</b><b></b> and <b></b><b>$reference_dir</b><b></b> will be checked, too. <p>Defaults to <b>false</b>.</p> </dd> 
<dt><b>SIZE_ONLY</b></dt> 
<dd>Boolean. If set to <b>true</b> and the options <b>EXISTENCE_ONLY</b> is not set to <b>true</b>, files from <b>$got_dir</b><b></b> and <b></b><b>$reference_dir</b><b></b> are compared by size only. <p>Defaults to <b>false</b>.</p> </dd> 
<dt><b>SYMMETRIC</b></dt> 
<dd>Boolean. If set to <b>true</b>, additionally verifies if all files from <b>$got_dir</b><b></b> exist in <b></b><b>$reference_dir</b><b></b>, too. <p>Defaults to <b>false</b>.</p> </dd> 
<dt>All options supported by Text::Diff &lt;https://metacpan.org/pod/Text::Diff&gt; except of <b>FILENAME_A</b> and <b>FILENAME_B</b>.</dt> 
<dd>The most useful of them seems to be <b>STYLE</b> defining the style of output for content differences. Defaults to <b>Unified</b>.</dd>
</dl>
<p><i>compare_dirs_filter_ok</i></p>
<p>There is only one form of call namely <b>compare_dirs_filter_ok( </b><b>$got_dir</b><b>, </b><b>$reference_dir</b><b>, \&amp;filter_func, </b><b>$test_name</b><b> )</b>.</p>
<p>Works like <b>compare_dirs_ok</b> with option <b>FILTER</b> i.e. calls the filter function <b>&amp;filter_func</b> on each line of every file allowing you to exclude or alter some text to avoid spurious failures (like timestamp disagreements).</p>
<p>This function is deprecated and stays for backward compatibility reasons only.</p>
<p><i>find_ok</i></p>
<p>The signature is <b>find_ok( </b><b>$got_dir</b><b>, \&amp;content_check_func, \%options, </b><b>$test_name</b><b> )</b>.</p>
<p>Verifies if the condition <b>&amp;content_check_func</b> is true for all files in directory <b>$got_dir</b><b></b>. The code reference <b>&amp;content_check_func</b> returning boolean is called for any type of file except of directory i.e. for symlinks, devices, etc and the only parameter is the full-qualified file name. If you want to consider plain files only, you must apply the test operator <b>-f</b> to the parameter like shown in &quot;SYNOPSIS&quot;.</p>
<p>Supported options:</p>
<dl> 
<dt><b>RECURSIVE</b></dt> 
<dd>Boolean. If set to <b>true</b>, subdirectories of <b>$got_dir</b><b></b> will be checked, too. <p>Defaults to <b>false</b>.</p> </dd>
</dl>
<p><i>compare_archives_ok</i></p>
<p>The signature is <b>compare_archives_ok( </b><b>$got_archive</b><b>, </b><b>$reference_archive</b><b>, \%options, </b><b>$test_name</b><b> )</b>.</p>
<p>Verifies if the archives (containers) <b>$got_archive</b><b></b> and <b></b><b>$reference_archive</b><b></b> are logically identical. The term &quot;logically identical&quot; means that these files might be physically different e.g. because their members are stored in different order, or because some members are marked as deleted, but the metadata relevant for the current test case and the members are identical.</p>
<p>Which metadata and which members must be compared can be controlled using <b>\%options</b>.</p>
<p>The comparison itself begins with the extraction and comparison of metadata; if they are not identical, no further comparison is provided and the test fails. If the metadata comparison succeeds, members of <b>$got_archive</b><b></b> and <b></b><b>$reference_archive</b><b></b> are extracted in temporary directories and compared in the same manner like <b>compare_dirs_ok</b> this does.</p>
<p>Supported options:</p>
<dl> 
<dt>All options supported by <b>compare_dirs_ok</b>.</dt> 
 
<dt><b>EXTRACT</b></dt> 
<dd>Code reference. Extracts members from the archive in the current directory. The only expected parameter is the archive file name. The current directory at the time point of extraction is a temporary directory that is removed after the test. <p>The return value is ignored.</p> <p>Defaults to empty function <b>sub {}</b>.</p> </dd> 
<dt><b>META_DATA</b></dt> 
<dd>Code reference. Returns metadata e.g. comments from a PKZIP archive. The only expected parameter is the archive file name. <p>Defaults to empty function <b>sub {}</b>.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Consult Test::Simple &lt;https://metacpan.org/pod/Test::Simple&gt;, Test2::V0 &lt;https://metacpan.org/pod/Test2::V0&gt;, and Test::Builder &lt;https://metacpan.org/pod/Test::Builder&gt; for more testing help. This module really just adds functions to what Test2::V0 &lt;https://metacpan.org/pod/Test2::V0&gt; does. As recommended by the author of Test::More &lt;https://metacpan.org/pod/Test::More&gt; and Test2::V0 &lt;https://metacpan.org/pod/Test2::V0&gt;, the latter module should be preferred, that's why Test::More &lt;https://metacpan.org/pod/Test::More&gt; is not listed in &quot;SYNOPSIS&quot;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests through the web interface at &lt;https://github.com/jsf116/Test-Files/issues&gt;.</p> <h2>CAVEATS</h2>
<p>Although this module can cope with binary files, too, confirming their equality, but in case of differences a proper representation of comparison results is not guaranteed.</p> <h2>AUTHOR</h2>
<p>Phil Crow, &lt;philcrow2000@yahoo.com&gt;</p>
<p>Jurij Fajnberg, &lt;fajnbergj@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003-2007 by Phil Crow</p>
<p>Copyright 2020-2024 by Jurij Fajnberg</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
